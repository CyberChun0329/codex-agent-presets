"""Reproduce the benchmark comparisons offline. No Codex installation required."""
import argparse
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEIGHTS = {"balance": 0.05, "quality": 0.025, "extra-quality": 0.0125}
SCENARIOS = {
    "Industry": ("Fin", "Strategy", "Engineering", "Legal", "Economics", "Medical"),
    **{key: (key + "-cold", key + "-hot") for key in ("FC", "QA", "Terminal")},
}


def read(path):
    with (HERE / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def observations():
    panels = defaultdict(dict)
    for row in read("observations.csv"):
        key, pair = row["panel"], row["pair"]
        q, cost, scale = (float(row[k]) for k in ("q", "cost", "scale"))
        if (pair in panels[key] or cost <= 0 or scale <= 0
                or not all(map(math.isfinite, (q, cost, scale)))):
            raise ValueError(f"Invalid or duplicate observation: {key} {pair}")
        panels[key][pair] = q, cost, scale
    return dict(panels)


def compare(panels, panel, weight, per_pass, elo_scale=1000):
    """Minimize worst observed regret. Partial coverage can leave the result open."""
    groups = SCENARIOS.get(panel, (panel,))
    losses = defaultdict(list)
    for group in groups:
        utility = {}
        for pair, (q, cost, scale) in panels[group].items():
            score = q / (elo_scale if scale == 1000 else scale)
            if per_pass:
                if not 0 <= score <= 1:
                    raise ValueError(f"Expected a pass rate: {group} {pair}")
                if score == 0:
                    continue
                cost /= score
            utility[pair] = score - weight * math.log2(cost)
        best = max(utility.values())
        for pair, value in utility.items():
            losses[pair].append(best - value)

    complete = {p: max(v) for p, v in losses.items() if len(v) == len(groups)}
    if not complete:
        return "unresolved"
    winner = min(complete, key=complete.get)
    # For an incomplete challenger the observed maximum is a lower bound.
    if any(p != winner and max(v) <= complete[winner] for p, v in losses.items()):
        return "unresolved"
    return winner


def results():
    panels = observations()
    tasks = read("tasks.csv")
    routes = read("../routing.csv")
    defaults = {r["id"]: r for r in routes}
    if len(defaults) != len(routes) or sorted(defaults) != sorted(t["id"] for t in tasks):
        raise ValueError("Each route needs exactly one comparison")
    for tier, k in WEIGHTS.items():
        for task in tasks:
            key, panel = task["id"], task["panel"]
            if task["cost"] not in ("single", "pass") or task["fit"] not in (
                    "direct", "related", "review", "context"):
                raise ValueError(f"Unknown comparison method for {key}")
            per_pass = task["cost"] == "pass"
            initial = compare(panels, panel, k, per_pass)
            alternatives = {
                compare(panels, panel, k * factor, unit, scale)
                for factor in (0.75, 1, 1.25)
                for unit in ((False, True) if per_pass else (False,))
                for scale in (700, 1000, 1250)
            }
            chosen = defaults[key][tier]
            if task["fit"] == "context":
                decision = "retain"
            else:
                decision = "adopt" if initial == chosen else "override"
            yield dict(tier=tier, id=key, panel=panel, fit=task["fit"], signal=initial,
                       single=compare(panels, panel, k, False),
                       alternatives=" | ".join(sorted(alternatives)),
                       decision=decision, default=chosen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the saved table")
    args = parser.parse_args()
    rows = list(results())
    if args.check:
        if rows != read("selection.csv"):
            raise SystemExit("The saved comparisons differ from the replay")
        print(f"Verified {len(rows)} comparisons.")
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
