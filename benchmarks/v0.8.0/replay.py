"""Replay v0.8.0's formula and check its published tables using the standard library."""

import csv
import json
import math
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
WEIGHTS = {"balance": 1, "economy": 2, "quality": 0.5, "extra-quality": 0.25}
CODEX_COMPONENTS = {"FC", "QA", "Terminal"}
EFFORTS = {"M": "medium", "H": "high", "X": "xhigh", "Max": "max"}
EPSILON = 1e-10


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def coordinates(observations):
    priced = {pair: (q, c) for pair, (q, c) in observations.items() if c is not None}
    if not priced:
        return {}, ()
    low = min(priced, key=lambda pair: (priced[pair][1], -priced[pair][0], pair))
    high = min(priced, key=lambda pair: (-priced[pair][0], priced[pair][1], pair))
    q_low, c_low = priced[low]
    q_high, c_high = priced[high]
    if low == high:
        # A single end point dominates. Compare its quality and cost directly.
        points = {pair: (float(q < q_high), float(c > c_low)) for pair, (q, c) in priced.items()}
        return points, (low,)
    points = {
        pair: ((q_high - q) / (q_high - q_low), math.log2(c / c_low) / math.log2(c_high / c_low))
        for pair, (q, c) in priced.items()
    }
    return points, (low, high)


def compare(panels, losses):
    pool = sorted(set().union(*(losses[panel] for panel in panels)))
    defeated, incomparable = set(), set()
    gaps = defaultdict(list)
    for left, right in combinations(pool, 2):
        shared = [panel for panel in panels if left in losses[panel] and right in losses[panel]]
        if not shared:
            incomparable.update((left, right))
            continue
        difference = mean(losses[panel][left] - losses[panel][right] for panel in shared)
        gaps[left].append(-difference)
        gaps[right].append(difference)
        if abs(difference) > EPSILON:
            defeated.add(left if difference > 0 else right)
    winners = sorted(set(pool) - defeated - incomparable) if len(pool) > 1 else []
    if not panels:
        status = "no fit"
    elif len(pool) < 2:
        status = "insufficient"
    elif len(winners) > 1:
        status = "tie"
    elif winners:
        status = "conditional"
    else:
        status = "incomparable" if incomparable else "cycle"
    return " / ".join(winners) or "—", status, len(pool), min(gaps[winners[0]]) if winners else None


def score(row):
    return float(row["q"]) * (100 if row["unit"] == "fraction" else 1)


def check_initial(observations):
    panels = defaultdict(dict)
    for row in observations:
        values = panels[row["id"] + row["cache"]]
        assert row["pair"] not in values
        values[row["pair"]] = (score(row), float(row["usd"]) if row["usd"] else None)
        if row["basis"] == "floor":
            assert not row["usd"] and not row["seconds"] and row["model"] != row["source_model"]
        else:
            assert row["basis"] == "measured" and row["model"] == row["source_model"]
    scaled = {key: coordinates(panel) for key, panel in panels.items()}
    tasks = read("selection-tasks.csv")
    expected = {
        (r["tier"], r["id"], r["primary"], r["by_panel"]): r for r in read("initial.csv")
    }
    sensitivity = {(r["tier"], r["panel"]): r for r in read("sensitivity.csv")}
    sensitivity_count = len(sensitivity)

    def expand(keys, cache):
        return [key + cache if key in CODEX_COMPONENTS else key for key in keys.split()]

    rows_checked = 0
    for tier, weight in WEIGHTS.items():
        def squared_loss(points):
            return {pair: q**2 + weight * c**2 for pair, (q, c) in points.items()}

        squared = {key: squared_loss(points) for key, (points, _) in scaled.items()}
        linear = {key: {pair: q + weight * c for pair, (q, c) in points.items()}
                  for key, (points, _) in scaled.items()}
        for panel, (points, endpoints) in scaled.items():
            row = sensitivity.pop((tier, panel))
            winner = compare([panel], squared)[0]
            assert row["pick"] == winner and int(row["n"]) == len(points), row
            assert row["linear"] == compare([panel], linear)[0], row
            omitted = []
            for endpoint in endpoints:
                if endpoint in winner.split(" / "):
                    continue
                remaining = {pair: value for pair, value in panels[panel].items() if pair != endpoint}
                alternative = compare([panel], {panel: squared_loss(coordinates(remaining)[0])})[0]
                omitted.append(f"{endpoint}→{alternative}")
            assert row["skip_anchor"] == " / ".join(omitted), row
        for task in tasks:
            checked = set()
            for cache in ("0", "1"):
                main = expand(task["main"], cache)
                supporting = expand(task["checks"], cache)
                views = tuple(main + supporting)
                if views in checked:
                    continue
                checked.add(views)
                # When only a supporting Codex panel has two costs, the primary
                # panel is identical but both views are present in the initial table.
                by_panel = " | ".join(f"{panel}={compare([panel], squared)[0]}" for panel in views)
                row = expected.pop((tier, task["id"], " ".join(main), by_panel))
                winner, status, count, gap = compare(main, squared)
                assert (row["initial"], row["status"], int(row["n"])) == (winner, status, count), row
                assert row["linear"] == compare(main, linear)[0], row
                if gap is None:
                    assert not row["margin"], row
                else:
                    assert math.isclose(gap, float(row["margin"]), rel_tol=1e-12, abs_tol=EPSILON), row
                rows_checked += 1
    assert not expected and not sensitivity
    return rows_checked, sensitivity_count


def check_codex_scenarios(observations):
    costs = {}
    for row in read("codex-costs.csv"):
        key = row["panel_id"], row["model"], row["effort"]
        assert key not in costs
        result = []
        for rate, column in (("regular_input", "usd_all_regular_input"),
                             ("cached_input", "usd_all_cached_reads")):
            input_cost = float(row["mean_input_tokens"]) * float(row[f"{rate}_usd_per_mtok"])
            output_cost = float(row["mean_output_tokens"]) * float(row["output_usd_per_mtok"])
            estimate = (input_cost + output_cost) / 1_000_000
            assert math.isclose(estimate, float(row[column]), rel_tol=1e-12), row
            result.append(estimate)
        costs[key] = float(row["score_fraction"]) * 100, *result
    for row in observations:
        if row["id"] not in CODEX_COMPONENTS or row["basis"] != "measured":
            continue
        effort = EFFORTS[row["pair"].split("/")[1]]
        benchmark_score, regular, cached = costs[row["id"], row["model"], effort]
        assert math.isclose(score(row), benchmark_score, rel_tol=1e-12), row
        expected = (regular, cached)[int(row["cache"])]
        assert math.isclose(float(row["usd"]), expected, rel_tol=1e-7), row
    for row in read("changes.csv"):
        if row["panel"][:-1] not in CODEX_COMPONENTS:
            continue
        for label in ("old", "new"):
            model, effort = row[label].split("/")
            q, *scenarios = costs[row["panel"][:-1], model, EFFORTS[effort]]
            assert math.isclose(q, float(row[f"{label}_score"]), rel_tol=1e-12), row
            assert math.isclose(scenarios[int(row["panel"][-1])], float(row[f"{label}_usd"]),
                                rel_tol=1e-7), row
    return len(costs)


def check_charts(observations):
    by_panel = defaultdict(list)
    for row in observations:
        if row["basis"] == "measured":
            by_panel[row["id"]].append(row)
    charts = json.loads((HERE / "charts.json").read_text(encoding="utf-8"))
    for chart in charts["charts"]:
        expected = {}
        for row in by_panel[chart["key"]]:
            value = expected.setdefault(row["pair"], {"pair": row["pair"], "score": score(row)})
            value["cost" + row["cache"]] = float(row["usd"]) if row["usd"] else None
            if row["seconds"] and row["time_basis"] in {
                "codex_index_agent_wall_time_only", "vals_seconds_per_test"
            }:
                value["minutes"] = float(row["seconds"]) / 60
            if row["risk_metric"] == "violation_events":
                value["events"] = int(row["risk"])
        assert expected == {v["pair"]: v for v in chart["values"]}, chart["key"]
    return len(charts["charts"])


def check_routing():
    models = {"Terra": "gpt-6.1-terra", "Sol": "gpt-6.2-sol",
              "Astra": "gpt-6.3-astra", "Luna": "gpt-6-luna"}
    reviewed = {(r["id"], r["tier"]): r["reviewed"] for r in read("reviewed.csv")}
    inherited = {r["id"]: r for r in read("../routing-0.7.2.csv") if r["id"] in {"56", "73"}}
    routes = read("routing.csv")
    seen = set()
    for route in routes:
        assert route["id"] not in seen and (not route["parent"] or route["parent"] in seen), route
        seen.add(route["id"])
        for tier in WEIGHTS:
            model, effort = route[tier].split("/")
            key = route["id"], tier
            if key in reviewed:
                assert f"{models[model]}/{effort}" == reviewed[key], route
            else:
                legacy = {"56o": "56", "73": "73"}[route["id"]]
                assert route[tier] == inherited[legacy][tier], route
    return len(routes)


if __name__ == "__main__":
    observations = read("observations.csv")
    selection_count, sensitivity_count = check_initial(observations)
    print(f"Checked {selection_count} initial selection rows, {sensitivity_count} sensitivity rows, "
          f"{check_codex_scenarios(observations)} Codex cost rows, "
          f"{check_charts(observations)} charts, and {check_routing()} routes.")
