#!/usr/bin/env python3
"""Preview or apply one preset with a private, scope-specific undo receipt."""

import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import tomllib
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
TIERS = ("balance", "quality", "extra-quality")
MARKER_TIERS = (*TIERS, "economy")
ROLES = tuple(
    "cqp_" + role
    for role in (
        "analyst", "bounded_analyst", "bounded_worker", "critical",
        "implementer", "operator", "reviewer", "scout",
    )
)
START = "<!-- codex-delegation-presets:start -->"
END = "<!-- codex-delegation-presets:end -->"
VERSION = (
    r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
MARKER = re.compile(rf"<!-- Codex delegation preset: ({'|'.join(MARKER_TIERS)}); version: ({VERSION}) -->")
LIMIT = "max_concurrent_threads_per_session"
DEFAULT_LIMIT = 16
PUBLIC_LIMIT = ("agents", LIMIT)
LEGACY_LIMIT = ("agents", "max_threads")
V2_LIMIT = ("features", "multi_agent_v2", LIMIT)
MODEL_LINE = re.compile(
    r"""(?m)^[ \t]*(?:model|"model"|'model')[ \t]*=[ \t]*"""
    r"""("{3}[^"\r\n]*"{3}|'{3}[^'\r\n]*'{3}|"(?:\\[^\r\n]|[^"\\\r\n])*"|'[^'\r\n]*')(?=[ \t]*(?:#[^\r\n]*)?\r?$)"""
)
AGENTS_TABLE = re.compile(r"""(?m)^[ \t]*\[(?:agents|"agents"|'agents')\][ \t]*(?:#[^\r\n]*)?(\r?\n|\Z)""")


class PresetError(Exception):
    pass


def digest(blob):
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def metadata(path):
    for parent in path.parents:
        try:
            info = parent.lstat()
        except FileNotFoundError:
            continue
        if not stat.S_ISDIR(info.st_mode):
            raise PresetError(f"Expected an ordinary directory at {parent}")
    try:
        return path.lstat()
    except FileNotFoundError:
        return None


def is_directory(path):
    info = metadata(path)
    if info is not None and not stat.S_ISDIR(info.st_mode):
        raise PresetError(f"Expected an ordinary directory at {path}")
    return info is not None


def read(path):
    info = metadata(path)
    if info is None:
        return None, None
    if not stat.S_ISREG(info.st_mode):
        raise PresetError(f"Expected a regular file at {path}")
    try:
        return path.read_bytes().decode("utf-8"), stat.S_IMODE(info.st_mode)
    except UnicodeError:
        raise PresetError(f"Expected UTF-8 at {path}") from None


def parse(text, path):
    try:
        return tomllib.loads(text or "")
    except (ValueError, RecursionError):
        raise PresetError(f"Invalid or unsupported TOML at {path}") from None


def marked_block(text, path):
    starts = tuple(re.finditer(rf"(?m)^{re.escape(START)}\r?\n", text))
    ends = tuple(re.finditer(rf"(?m)^{re.escape(END)}(?:\r?\n|\Z)", text))
    if not starts and not ends and START not in text and END not in text:
        return None
    if len(starts) == len(ends) == text.count(START) == text.count(END) == 1:
        first, last = starts[0], ends[0]
        if first.end() < last.start():
            block = text[first.start():last.end()]
            marker = MARKER.fullmatch(block.splitlines()[1])
            if marker and len(block.splitlines()) > 3:
                return first.start(), last.end(), marker.groups()
    raise PresetError(f"Malformed or duplicate preset markers at {path}")


def packaged_role(text, path, name):
    data = parse(text, path)
    if data.get("name") != name or not all(
        isinstance(data.get(key), str) and data[key].strip()
        for key in ("description", "developer_instructions")
    ):
        raise PresetError(f"Invalid preset role at {path}")
    return text


def payload(tier):
    if tier not in TIERS:
        raise PresetError("Choose Balance, Quality or Extra Quality")
    path = PLUGIN / "profiles" / f"{tier}.md"
    content = read(path)[0] or ""
    marked = marked_block(content, path)
    manifest_path = PLUGIN / "plugin.json"
    try:
        version = json.loads(read(manifest_path)[0] or "").get("version")
    except (ValueError, AttributeError):
        raise PresetError(f"Invalid plugin manifest at {manifest_path}") from None
    model = re.findall(r"(?m)^Default primary model: `(gpt-[0-9]+(?:\.[0-9]+)?-[a-z]+)`\.", content)
    if marked != (0, len(content), (tier, version)) or len(model) != 1:
        raise PresetError(f"Invalid or mismatched profile at {path}")
    roles = {}
    for name in ROLES:
        role = PLUGIN / "agents" / f"{name}.toml"
        roles[name] = packaged_role(read(role)[0], role, name)
    return content, version, model[0], roles


def new_line(text):
    return "\r\n" if "\r\n" in text else "\n"


def choose_patch(text, expected, candidates, path, optional_empty_agents=False):
    """Check that a textual edit changes precisely the intended TOML values."""
    def normalized(parsed):
        if optional_empty_agents and parsed.get("agents") == {}:
            return {key: value for key, value in parsed.items() if key != "agents"}
        return parsed

    matches = []
    for start, end, replacement in candidates:
        result = text[:start] + replacement + text[end:]
        try:
            if normalized(tomllib.loads(result)) == normalized(expected):
                matches.append((start, end, result))
        except (ValueError, RecursionError):
            pass
    if len(matches) != 1:
        raise PresetError(f"Cannot safely edit the managed TOML setting at {path}")
    return matches[0]


def replace_fragment(text, old, new, expected, path, optional_empty_agents=False):
    candidates = ((hit.start(), hit.end(), new) for hit in re.finditer(re.escape(old), text))
    return choose_patch(text, expected, candidates, path, optional_empty_agents)[2]


def edit_model(text, path, model, state, undo=False):
    settings = parse(text, path)
    current = settings.get("model")
    if "model" in settings:
        if not isinstance(current, str):
            raise PresetError(f"Expected a root model string at {path}")
        probe = current + "_codex_agent_presets_probe"
        matches = ((*hit.span(1), json.dumps(probe)) for hit in MODEL_LINE.finditer(text))
        start, end, _ = choose_patch(text, {**settings, "model": probe}, matches, path)
        token = text[start:end]
    else:
        token = None
    if state and token != state["model_after"]:
        raise PresetError(f"Preset model has changed at {path}")
    original = state["model_before"] if state else token
    added = state["model_added"] if state else None
    if undo:
        if original is None:
            settings.pop("model")
            return replace_fragment(text, added, "", settings, path), {}
        restored = parse("model = " + original, path)
        if set(restored) != {"model"} or not isinstance(restored["model"], str):
            raise PresetError(f"Invalid original model in the preset receipt for {path}")
        result = choose_patch(text, {**settings, **restored}, [(start, end, original)], path)
        return result[2], {}
    replacement = token if current == model else json.dumps(model)
    if token is None:
        added = f"model = {replacement}{new_line(text)}"
        result = added + text
    else:
        result = choose_patch(text, {**settings, "model": model}, [(start, end, replacement)], path)[2]
        if added:
            added = added.replace(token, replacement, 1)
    return result, {"model_before": original, "model_after": replacement, "model_added": added}


def agents_table(settings, path):
    agents = settings.get("agents", {})
    if not isinstance(agents, dict):
        raise PresetError(f"Expected an agents table at {path}")
    return agents


def add_setting(text, path, key, value):
    settings = parse(text, path)
    expected = {**settings, "agents": {**agents_table(settings, path), key: value}}
    token = str(value).lower() if isinstance(value, bool) else str(value)
    assignment = f"{key} = {token}"
    newline = new_line(text)
    options = [(0, 0, "agents." + assignment + newline)]
    for match in re.finditer(r"""(?m)^[ \t]*(?:agents|"agents"|'agents')[ \t]*=[ \t]*\{""", text):
        separator = ", " if agents_table(settings, path) else ""
        options.append((match.end(), match.end(), assignment + separator))
    options.extend(
        (hit.end(), hit.end(), assignment + newline if hit.group(1) else newline + assignment)
        for hit in AGENTS_TABLE.finditer(text)
    )
    start, _, result = choose_patch(text, expected, options, path)
    line = result[start:start + len(result) - len(text)]
    return result, {"before": None, "after": token, "added": line}


def setting_token(text, path, key):
    settings = parse(text, path)
    agents = agents_table(settings, path)
    if key not in agents:
        return None, None, settings
    value = agents[key]
    if key == "enabled" and type(value) is not bool or key == LIMIT and (type(value) is not int or value < 1):
        raise PresetError(f"Invalid agents.{key} at {path}")
    probe = not value if key == "enabled" else (2 if value == 1 else 1)
    token = str(probe).lower() if isinstance(probe, bool) else str(probe)
    pattern = rf"(?<![A-Za-z0-9_-])(?:{re.escape(key)}|\"{re.escape(key)}\"|'{re.escape(key)}')[ \t]*=[ \t]*(true|false|[+-]?(?:0x[0-9a-fA-F_]+|0o[0-7_]+|0b[01_]+|[0-9][0-9_]*))(?![A-Za-z0-9_])"
    candidates = ((*hit.span(1), token) for hit in re.finditer(pattern, text))
    start, end, _ = choose_patch(text, {**settings, "agents": {**agents, key: probe}}, candidates, path)
    return (start, end), text[start:end], settings


def set_setting(text, path, key, value):
    span, before, settings = setting_token(text, path, key)
    if span is None:
        return add_setting(text, path, key, value)
    token = str(value).lower() if isinstance(value, bool) else str(value)
    if settings["agents"][key] == value:
        return text, None
    start, end = span
    result = choose_patch(text, {**settings, "agents": {**settings["agents"], key: value}}, [(start, end, token)], path)[2]
    return result, {"before": before, "after": token, "added": None}


def restore_setting(text, path, key, owned):
    if owned is None:
        return text
    span, current, settings = setting_token(text, path, key)
    if span is None or current != owned["after"]:
        raise PresetError(f"Preset {'concurrency default' if key == LIMIT else 'enabled setting'} has changed at {path}")
    if owned["added"] is not None:
        line = owned["added"]
        agents = dict(settings["agents"])
        agents.pop(key)
        candidates = []
        for fragment in (line, ", " + line, "," + line):
            candidates.extend((hit.start(), hit.end(), "") for hit in re.finditer(re.escape(fragment), text))
        # An initially empty inline table may now have a user field after ours.
        for hit in re.finditer(r"\{[ \t]*(" + re.escape(line) + r",[ \t]*)", text):
            candidates.append((*hit.span(1), ""))
        return choose_patch(text, {**settings, "agents": agents}, candidates, path, True)[2]
    original = tomllib.loads("value = " + owned["before"])["value"]
    start, end = span
    return choose_patch(text, {**settings, "agents": {**settings["agents"], key: original}}, [(start, end, owned["before"])], path)[2]


def explicit_limits(settings, trail=()):
    for name, value in settings.items():
        if not trail and name not in {"agents", "agent_backends"}:
            continue
        if isinstance(value, dict):
            yield from explicit_limits(value, (*trail, name))
        elif name in (LIMIT, "max_threads") and trail:
            yield (*trail, name), value


def configured_concurrency(layers, managed_path=None):
    limits = {}
    ordinary_key = None
    for directory, settings in layers:
        path = directory / "config.toml"
        agents = agents_table(settings, path)
        found = dict(explicit_limits(settings))
        for key in (PUBLIC_LIMIT, LEGACY_LIMIT):
            if key[-1] in agents:
                found[key] = agents[key[-1]]
        features = settings.get("features")
        v2 = features.get("multi_agent_v2") if isinstance(features, dict) else None
        if isinstance(v2, dict) and LIMIT in v2:
            found[V2_LIMIT] = v2[LIMIT]
        if PUBLIC_LIMIT in found:
            ordinary_key = PUBLIC_LIMIT
        elif LEGACY_LIMIT in found:
            ordinary_key = LEGACY_LIMIT
        for key, value in found.items():
            if type(value) is not int or value < 1:
                raise PresetError(f"Invalid explicit concurrency limit at {path}")
            limits[key] = value, path

    effective = V2_LIMIT if V2_LIMIT in limits else ordinary_key
    value, path = limits.get(effective, (None, None))
    if effective == V2_LIMIT:
        value -= 1  # This setting counts the primary thread.
    managed = effective == PUBLIC_LIMIT and path == managed_path
    descriptions = []
    for key in sorted(limits, key=lambda key: key != effective):
        number, source_path = limits[key]
        label = ".".join(part if re.fullmatch(r"[A-Za-z0-9_-]+", part) else json.dumps(part)
                         for part in key)
        if key == V2_LIMIT:
            descriptions.append(f"{value} child threads via {label} = {number} (includes primary) in {source_path}")
        else:
            descriptions.append(f"{number} via {label} in {source_path}")
    inherited = path is not None and path.parent != layers[-1][0]
    return value, " | ".join(descriptions) or None, managed, inherited


def layer_configs(scope, load):
    home_config = scope["home"] / "config.toml"
    global_settings = parse(load(home_config), home_config)
    layers = [(scope["home"], global_settings)]
    if scope["project"]:
        roots = [scope["root"], *scope["root"].parents]
        markers = global_settings.get("project_root_markers", [".git"])
        if not isinstance(markers, list) or not all(
            isinstance(marker, str) and Path(marker).name == marker and marker not in ("", ".", "..")
            for marker in markers
        ):
            raise PresetError(f"Unsupported project_root_markers at {home_config}")
        boundary = next(
            (i for i, root in enumerate(roots) if any((root / marker).exists() for marker in markers)),
            0,
        )
        for root in reversed(roots[:boundary + 1]):
            directory = root / ".codex"
            path = directory / "config.toml"
            if directory != scope["home"]:
                layers.append((directory, parse(load(path), path)))
    return layers


def check_apply(scope, layers, load, roles, current_roles, state):
    root = scope["root"]
    if (load(root / "AGENTS.override.md") or "").strip():
        raise PresetError(f"{root / 'AGENTS.override.md'} takes precedence")
    fallback = []
    for directory, settings in layers:
        agents = agents_table(settings, directory / "config.toml")
        fallback = settings.get("project_doc_fallback_filenames", fallback)
        if set(ROLES) & agents.keys():
            raise PresetError(f"Conflicting preset role declaration at {directory / 'config.toml'}")
        agent_dir = directory / "agents"
        if is_directory(agent_dir):
            for path in sorted(agent_dir.glob("*.toml")):
                if directory == scope["config_dir"] and path.name in {f"{role}.toml" for role in ROLES}:
                    continue
                name = parse(load(path), path).get("name")
                if (name in ROLES or path.stem in ROLES) and (
                    path.stem != name or load(path).replace("\r\n", "\n") != roles[name].replace("\r\n", "\n")
                ):
                    raise PresetError(f"Conflicting preset role at {path}")
    if scope["project"] and not (load(root / "AGENTS.md") or "").strip():
        validate_fallback(fallback)
        for name in fallback:
            if (load(root / name) or "").strip():
                raise PresetError(f"Creating AGENTS.md would shadow {root / name}")
    if not state:
        for name, existing in current_roles.items():
            if existing is not None and existing.replace("\r\n", "\n") != roles[name].replace("\r\n", "\n"):
                raise PresetError(f"Conflicting preset role at {scope['config_dir'] / 'agents' / (name + '.toml')}")


def validate_fallback(fallback):
    if not isinstance(fallback, list) or any(not isinstance(n, str) or n in ("", ".", "..")
                                             or Path(n).name != n for n in fallback):
        raise PresetError("Unsupported project_doc_fallback_filenames")


def check_project_size(layers, load, updated):
    """The project chain shares a byte budget. Global instructions are separate."""
    budget = 32 * 1024
    fallback = []
    for _, settings in layers:
        budget = settings.get("project_doc_max_bytes", budget)
        fallback = settings.get("project_doc_fallback_filenames", fallback)
    if type(budget) is not int or budget < 0:
        raise PresetError("Invalid project_doc_max_bytes")
    validate_fallback(fallback)
    total = len(updated.encode("utf-8"))
    for directory, _ in layers[1:-1]:
        for name in ["AGENTS.override.md", "AGENTS.md", *fallback]:
            text = load(directory.parent / name)
            if text and text.strip():
                total += len(text.encode("utf-8"))
                break
    if total > budget:
        raise PresetError(f"Project instructions need {total} bytes, above project_doc_max_bytes ({budget}).")


def scoped_directory(raw, must_exist):
    path = Path(raw).expanduser().absolute()
    if path.is_symlink():
        raise PresetError(f"Expected an ordinary directory at {path}")
    path = path.resolve()
    if not is_directory(path) and must_exist:
        raise PresetError(f"Project directory does not exist at {path}")
    return path


def location(args):
    home = scoped_directory(getattr(args, "home", None) or os.environ.get("CODEX_HOME") or "~/.codex", False)
    root = scoped_directory(args.project, True) if args.project is not None else home
    store = home / ".codex-agent-presets"
    config_dir = root / ".codex" if args.project is not None else home
    if args.project is not None and (config_dir == home or root in (home, store) or store in root.parents):
        raise PresetError("Project scope overlaps the global preset scope")
    identity = f"project-{digest(str(root))}" if args.project is not None else "global"
    return {"home": home, "root": root, "config_dir": config_dir, "store": store,
            "receipt": store / f"{identity}.json", "project": args.project is not None}


def receipt(blob, path, root):
    if blob is None:
        return None
    try:
        state = json.loads(blob)
        def check(condition):
            if not condition:
                raise ValueError

        check(type(state["schema"]) is int and state["schema"] == 1 and state["root"] == str(root))
        check(state["tier"] in MARKER_TIERS and re.fullmatch(VERSION, state["version"]))
        for key in ("profile_before", "model_before", "model_added"):
            check(state[key] is None or isinstance(state[key], str) and state[key])
        for token in (state["model_before"], state["model_after"]):
            if token is not None:
                match = MODEL_LINE.fullmatch(f"model = {token}")
                check(match and match.group(1) == token)
        original_block = state["profile_before"]
        if original_block:
            mark = marked_block(original_block, path)
            check(mark and mark[:2] == (0, len(original_block)))
        check((state["model_before"] is None) == (state["model_added"] is not None))
        check(isinstance(state["model_after"], str))
        if state["model_added"]:
            assignment = f"model = {state['model_after']}"
            check(state["model_added"] in (assignment + "\n", assignment + "\r\n"))
        check(type(state["agents_existed"]) is bool and type(state["config_existed"]) is bool)
        check(isinstance(state["created_dirs"], list) and set(state["created_dirs"]) <= {"home", "store", "config_dir", "roles"})
        for key in ("roles_before", "roles_after"):
            check(set(state[key]) == set(ROLES))
        for previous in state["roles_before"].values():
            check(previous is None or isinstance(previous, str) and previous)
        for fingerprint in (state["profile_after"], *state["roles_after"].values()):
            check(re.fullmatch(r"[0-9a-f]{64}", fingerprint))
        # The first local builds recorded only the inserted concurrency line.
        legacy = state.get("limit")
        if legacy is not None:
            check(not state.get("limit_setting") and type(legacy["value"]) is int and legacy["value"]>0)
            state["limit_setting"] = {"before":None, "after":str(legacy["value"]), "added":legacy["line"]}
        check(type(state.get("replace_limit", False)) is bool)
        for key in ("enabled_setting", "limit_setting"):
            item = state.get(key)
            if item is not None:
                check(set(item) == {"before", "after", "added"})
                check(isinstance(item["after"], str))
                check(item["before"] is None or isinstance(item["before"], str))
                check(item["added"] is None or isinstance(item["added"], str))
                check((item["before"] is None) == (item["added"] is not None))
                field = "enabled" if key == "enabled_setting" else LIMIT
                for token in (item["before"], item["after"]):
                    if token is not None:
                        check(re.fullmatch(r"true|false" if field=="enabled" else r"[+]?(?:0x[0-9a-fA-F_]+|0o[0-7_]+|0b[01_]+|[0-9][0-9_]*)", token))
                        parsed = tomllib.loads("value = " + token)["value"]
                        check(type(parsed) is bool if field == "enabled" else type(parsed) is int and parsed >= 1)
                if item["added"] is not None:
                    assignment = re.escape(field + " = " + item["after"])
                    check(re.fullmatch(rf"(?:agents\.)?{assignment}\r?\n|\r?\n{assignment}|{assignment}(?:, )?",item["added"]))
        return state
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        raise PresetError(f"Invalid undo receipt at {path}") from None


def mkdir(path, created):
    if not is_directory(path):
        mkdir(path.parent, created)
        path.mkdir(mode=0o700)
        created.append(path)


def write_one(path, content, mode):
    if content is None:
        path.unlink()
        return
    descriptor, temporary = tempfile.mkstemp(prefix=".preset-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(content.encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        if mode is not None:
            os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def prune(paths):
    for path in sorted(set(paths), key=lambda item: -len(item.parts)):
        try:
            path.rmdir()
        except OSError:
            pass  # Keep nonempty directories, including directories used by other scopes.


def commit(scope, before, changes):
    created, written = [], []
    lock = scope["store"] / ".lock"
    acquired = False
    try:
        mkdir(scope["store"], created)
        lock.mkdir(mode=0o700)
        acquired = True
        for path, original in before.items():
            if read(path) != original:
                raise PresetError(f"{path} changed during planning. Preview again.")
        # Persist the original managed fragments before the first install/switch.
        # On undo, remove the receipt only after the last restored file.
        for path, updated in sorted(changes.items(), key=lambda pair: 0 if pair[0] == scope["receipt"] and pair[1] else 1):
            mkdir(path.parent, created)
            if read(path) != before[path]:
                raise PresetError(f"{path} changed during writing")
            written.append(path)
            write_one(path, updated, before[path][1])
        for path, updated in changes.items():
            if read(path)[0] != updated:
                raise PresetError(f"Readback failed at {path}")
    except BaseException:
        failed = []
        for path in reversed(written):
            try:
                current = read(path)
                if current == before[path]:
                    continue
                if current[0] != changes[path]:
                    failed.append(path)
                else:
                    write_one(path, *before[path])
            except (OSError, PresetError):
                failed.append(path)
        if failed:
            raise PresetError("Rollback needs inspection at " + ", ".join(map(str, failed))) from None
        raise
    finally:
        if acquired:
            lock.rmdir()
        prune(created)


def action(args, emit=print):
    scope = location(args)
    root, config_dir, state_path = (scope[key] for key in ("root", "config_dir", "receipt"))
    agents_path, config_path = root / "AGENTS.md", config_dir / "config.toml"
    dirs = {key: scope[key] for key in ("home", "store", "config_dir")}
    dirs["roles"] = config_dir / "agents"
    before = {}

    def load(path):
        if path not in before:
            before[path] = read(path)
        return before[path][0]

    state = receipt(load(state_path), state_path, root)
    if state and os.name == "posix" and before[state_path][1] & 0o077:
        raise PresetError(f"Undo receipt permissions must be private at {state_path}")
    instructions = load(agents_path) or ""
    marked = marked_block(instructions, agents_path)
    start, end, selection = marked or (0, 0, None)
    block = instructions[start:end]
    role_paths = {name: dirs["roles"] / (name + ".toml") for name in ROLES}
    current_roles = {name: load(path) for name, path in role_paths.items()}
    config = load(config_path) or ""
    limit_owned = state.get("limit_setting") if state else None
    limit_drift = False
    if state:
        if selection != (state["tier"], state["version"]) or digest(block) != state["profile_after"]:
            raise PresetError(f"Preset block has changed at {agents_path}")
        for name, role in current_roles.items():
            if role is None or digest(role) != state["roles_after"][name]:
                raise PresetError(f"Preset role has changed at {role_paths[name]}")
        if limit_owned:
            _, current, local = setting_token(config, config_path, LIMIT)
            if current is None:
                # A local alias or V2 value replacing our key is user-owned.
                replacement, *_ = configured_concurrency([(config_dir, local)])
                limit_drift = replacement is not None
            elif args.command == "apply":
                limit_drift = current != limit_owned["after"]
        if not limit_drift:
            config = restore_setting(config, config_path, LIMIT, limit_owned)
        # A deliberate reapply also enables agents after a manual switch-off.
        # Preserve that manual choice as the new value for a later undo.
        switch = state.get("enabled_setting")
        if switch and args.command == "apply" and parse(config,config_path).get("agents",{}).get("enabled") is False:
            switch = None
        config = restore_setting(config, config_path, "enabled", switch)
        # Validate the owned model and undo fragment even on a read-only status check.
        restored_config, _ = edit_model(config, config_path, None, state, undo=True)
    if args.command == "status":
        emit(f"{'Project' if scope['project'] else 'Global'} scope {root}")
        title = " ".join(selection) if selection else "No preset block"
        emit(f"{title} ({'managed' if state else 'no undo receipt'})")
        layers = layer_configs(scope, load)
        for directory, settings in reversed(layers):
            if "model" in settings:
                name = settings["model"]
                if not isinstance(name, str):
                    raise PresetError(f"Expected a root model string at {directory / 'config.toml'}")
                display = name if re.fullmatch(r"(?:gpt-|o[0-9]+)[A-Za-z0-9.-]*", name) else "(custom identifier)"
                emit(f"Configured model {display} in {directory / 'config.toml'}")
                break
        if limit_owned and not limit_drift:
            value = limit_owned["after"]
            emit(f"Managed concurrency default {value}")
        for directory, settings in reversed(layers):
            if "enabled" in agents_table(settings, directory / "config.toml"):
                emit(f"Configured agents.enabled {settings['agents']['enabled']} in {directory / 'config.toml'}")
                break
        _, configured, _, _ = configured_concurrency(layers)
        if configured:
            emit(f"Configured concurrency {configured}")
        else:
            emit("Concurrency follows runtime defaults or overrides")
        return

    if args.command == "undo":
        if not state:
            raise PresetError(f"No preset installed by this plugin at {root}")
        replacement = state["profile_before"] or ""
        roles = state["roles_before"]
        updated_config = restored_config
        summary = f"Undo {state['tier']} {state['version']}"
        new_receipt = None
    else:
        profile, version, model, roles = payload(args.tier)
        layers = layer_configs(scope, load)
        check_apply(scope, layers, load, roles, current_roles, state)
        if scope["project"] and getattr(args,"trusted_only",False):
            auth = layers[0][1].get("projects", {}).get(str(root), {})
            if auth.get("trust_level") != "trusted":
                raise PresetError("Project trust changed. Select the project again.")
        settings = parse(config, config_path)
        target_layers = layers[:-1] + [(config_dir, settings)]
        unmanaged_value, *_ = configured_concurrency(target_layers)
        before_value, before_source, before_managed, before_inherited = configured_concurrency(
            layers, config_path if limit_owned and not limit_drift else None
        )
        enabled_before = None
        for directory, layer in layers:
            value = agents_table(layer, directory / "config.toml").get("enabled")
            if value is not None:
                if type(value) is not bool:
                    raise PresetError(f"Invalid agents.enabled at {directory / 'config.toml'}")
                enabled_before = value
        updated_config, model_state = edit_model(config, config_path, model, state)
        updated_config, enabled_owned = set_setting(updated_config, config_path, "enabled", True)
        owned = None
        # An older release could take ownership of an existing local limit.
        # Keep its original token in the receipt when upgrading that managed value.
        upgrade_owned = before_managed and limit_owned["before"] is not None
        if not args.keep_limit and (unmanaged_value is None or upgrade_owned):
            updated_config, owned = set_setting(updated_config, config_path, LIMIT, DEFAULT_LIMIT)
        newline = new_line(instructions)
        replacement = profile.replace("\r\n", "\n").rstrip("\n").replace("\n", newline)
        if not marked or block.endswith("\n"):
            replacement += newline
        new_state = {
            "schema": 1, "root": str(root), "tier": args.tier, "version": version,
            "agents_existed": load(agents_path) is not None, "config_existed": load(config_path) is not None,
            "profile_before": block or None, "roles_before": current_roles,
            "created_dirs": [key for key, path in dirs.items() if not is_directory(path)],
            **({key: state[key] for key in ("agents_existed", "config_existed", "profile_before",
                                           "roles_before", "created_dirs")} if state else {}),
            **model_state, "limit_setting": owned, "enabled_setting": enabled_owned, "profile_after": digest(replacement),
            "roles_after": {name: digest(role) for name, role in roles.items()},
        }
        new_receipt = json.dumps(new_state, indent=2, sort_keys=True) + "\n"
        limit_value, limit_source, limit_managed, limit_inherited = configured_concurrency(
            layers[:-1] + [(config_dir, parse(updated_config, config_path))], config_path if owned else None
        )
        limit_note = f"preset default {limit_source}" if limit_managed else limit_source or "runtime configuration"
        summary = (f"Apply {args.tier} {version} with {model}\nEnable agents (previous: {enabled_before})"
                   f"\nUsual concurrency guidance: 9 children\nConfigured concurrency: {limit_note}")
        if limit_drift:
            summary += "\nPreserved manually changed concurrency limit"

    updated_agents = instructions[:start] + replacement + instructions[end:]
    if args.command == "apply" and scope["project"]:
        check_project_size(layers, load, updated_agents)
    if args.command == "undo":
        updated_agents = updated_agents or ("" if state["agents_existed"] else None)
        updated_config = updated_config or ("" if state["config_existed"] else None)
    changes = {
        agents_path: updated_agents,
        config_path: updated_config,
        **{path: roles[name] for name, path in role_paths.items()},
        state_path: new_receipt,
    }
    changes = {path: value for path, value in changes.items() if value != load(path)}
    result = None
    if args.command == "apply":
        result = dict(version=version, tier=args.tier, model=model, enabled=True, enabledBefore=enabled_before, limit=limit_source,
                      limitValue=limit_value, limitManaged=limit_managed, limitInherited=limit_inherited,
                      limitBefore=before_source, limitBeforeValue=before_value,
                      limitBeforeManaged=before_managed, limitBeforeInherited=before_inherited,
                      files=[str(path) for path in changes], written=args.write)
        if hasattr(args, "preview"):
            # Only pin a plan when the user applies it from a preview.
            plan = [[str(path), original, changes.get(path)] for path, original in before.items()]
            result["preview"] = digest(json.dumps([args.tier, plan]))
            if args.preview and args.preview != result["preview"]:
                raise PresetError("Files changed after preview. Preview again.")
    emit(summary)
    if not changes:
        emit("No changes needed")
        return result
    if args.write:
        commit(scope, before, changes)
        if args.command == "undo":
            prune(dirs[key] for key in state["created_dirs"])
    emit("Verified files" if args.write else "Preview only")
    for path, content in changes.items():
        emit(f"  {'remove' if content is None else 'write'} {path}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("status", "apply", "undo"):
        command = commands.add_parser(name)
        scope = command.add_mutually_exclusive_group(required=True)
        scope.add_argument("--global", action="store_true")
        scope.add_argument("--project", metavar="DIR")
        if name != "status":
            command.add_argument("--write", action="store_true", help="apply the previewed file changes")
        if name == "apply":
            command.add_argument("tier", choices=TIERS)
            command.add_argument("--keep-limit", action="store_true",
                                 help="preserve an explicit limit supplied by runtime configuration")
    args = parser.parse_args()
    try:
        action(args)
    except (PresetError, OSError, RuntimeError) as error:
        parser.exit(1, f"Preset operation stopped. {error}\n")


if __name__ == "__main__":
    main()
