"""Structurally validate examples/policy.yaml.

This repository ships no runtime, so nothing here enforces a policy while an agent runs.
What can be checked, and is checked in CI, is that the example is a usable contract
rather than prose that looks like one: every namespace states all three permissions, no
permission is left implied, every rule is from the documented vocabulary, and the policy
declares itself deny-by-default. A gap in the contract is the failure mode this catches.

Run: python3 scripts/check_policy.py [path]
Requires PyYAML: pip install 'pyyaml>=6,<7'
"""
import pathlib
import sys

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - environment, not logic
    sys.exit("PyYAML is required to check the policy example: pip install 'pyyaml>=6,<7'")

DEFAULT_PATH = pathlib.Path(__file__).resolve().parent.parent / "examples" / "policy.yaml"
SYNTHETIC = "# Synthetic example only"
READ = {"true", "false", "explicit-task-only", "current-task"}
WRITE = {"true", "false", "review", "deny"}
RETENTION = {"long-lived", "operator-defined", "session"}
RULES = {"deny", "require_provenance", "require_human_review_for_inference_writeback"}
DENY_TARGETS = {"credentials", "private-keys", "raw-transcripts", "infrastructure-identifiers"}
NAMESPACE_KEYS = {"name", "allow_read", "allow_write", "retention"}


def errors(text):
    """Every reason the example is not a contract, as a list of strings."""
    errs = []
    if not text.startswith(SYNTHETIC):
        errs.append(f"missing the synthetic-data banner: the file must start with {SYNTHETIC!r}")
    try:
        doc = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        return errs + [f"not valid YAML: {exc}"]
    if not isinstance(doc, dict):
        return errs + ["the document is not a mapping"]
    if doc.get("version") != 1:
        errs.append("'version' must be the integer 1")
    if doc.get("default") != "deny":
        errs.append("'default' must be 'deny': a data class that is not listed has to be "
                    "refused, not assumed harmless")
    for unknown in set(doc) - {"version", "default", "namespaces", "rules"}:
        errs.append(f"unknown top-level key: {unknown!r}")

    namespaces = doc.get("namespaces")
    if not isinstance(namespaces, list) or not namespaces:
        errs.append("'namespaces' must be a non-empty list")
    for i, ns in enumerate(namespaces if isinstance(namespaces, list) else []):
        where = f"namespaces[{i}]"
        if not isinstance(ns, dict) or not str(ns.get("name", "")).strip():
            errs.append(f"{where}: every namespace needs a name")
            continue
        where = f"namespace {ns['name']!r}"
        for missing in NAMESPACE_KEYS - set(ns):
            errs.append(f"{where}: '{missing}' is not stated, so it would be implied")
        for unknown in set(ns) - NAMESPACE_KEYS:
            errs.append(f"{where}: unknown key {unknown!r}")
        for key, allowed in (("allow_read", READ), ("allow_write", WRITE), ("retention", RETENTION)):
            if key in ns and str(ns[key]).lower() not in allowed:
                errs.append(f"{where}: {key}={ns[key]!r} is not one of {sorted(allowed)}")

    rules = doc.get("rules")
    if not isinstance(rules, list) or not rules:
        errs.append("'rules' must be a non-empty list")
    for i, rule in enumerate(rules if isinstance(rules, list) else []):
        if not isinstance(rule, dict) or len(rule) != 1:
            errs.append(f"rules[{i}]: each rule is exactly one key and one value")
            continue
        (key, value), = rule.items()
        if key not in RULES:
            errs.append(f"rules[{i}]: unknown rule {key!r}")
        elif key == "deny" and value not in DENY_TARGETS:
            errs.append(f"rules[{i}]: deny={value!r} is not one of {sorted(DENY_TARGETS)}")
        elif key != "deny" and value is not True:
            errs.append(f"rules[{i}]: {key} must be true (it is a requirement, not a preference)")

    denied = {r["deny"] for r in (rules if isinstance(rules, list) else [])
              if isinstance(r, dict) and "deny" in r}
    for target in ("credentials", "private-keys"):
        if target not in denied:
            errs.append(f"the policy does not deny {target!r}: it is not a boundary without it")
    return errs


def policy_errors(path=DEFAULT_PATH):
    return errors(pathlib.Path(path).read_text(encoding="utf-8"))


def main(argv):
    path = pathlib.Path(argv[1]) if len(argv) > 1 else DEFAULT_PATH
    found = policy_errors(path)
    for err in found:
        print(f"  - {err}")
    if found:
        print(f"FAILED: {path} is not a complete policy contract ({len(found)} problem(s))")
        return 1
    print(f"OK: {path} is a complete contract: deny by default, every namespace explicit.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
