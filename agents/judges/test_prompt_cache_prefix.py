"""Hermes souls keep static shared text first and run-specific values out."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SOULS = tuple(sorted((ROOT / "agents/hermes").glob("*.soul.md")))
SHARED_FRAGMENTS = (
    "agents/prompts/shared/trackers.md",
    "agents/prompts/shared/clerk-envelope.md",
)
ALLOWLIST = ROOT / "agents/judges/cache_prefix_allowlist.yaml"
RUN_SPECIFIC_PATTERNS = {
    "iso-date-time": re.compile(
        r"\b(?:\d{4}-\d{2}-\d{2}(?:[T ](?:[01]\d|2[0-3]):[0-5]\d"
        r"(?::[0-5]\d(?:\.\d+)?)?(?:Z|[+-]\d{2}:?\d{2})?)?|"
        r"(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d(?:\.\d+)?)?"
        r"(?:Z|[+-]\d{2}:?\d{2})?)\b"
    ),
    "uuid": re.compile(r"\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b", re.I),
    "unrendered-placeholder": re.compile(r"\{\{|\$\{"),
    "host-like-name": re.compile(
        r"\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}\b"
        r"|\b[a-z][a-z0-9-]*\d[a-z0-9-]*\b",
        re.I,
    ),
}


def _rendered_body(path: str) -> bytes:
    source = (ROOT / path).read_bytes()
    assert source.startswith(b"---\n"), f"{path} has no prompt frontmatter"
    _, separator, body = source[4:].partition(b"\n---\n")
    assert separator, f"{path} has unterminated prompt frontmatter"
    # Match the renderer's prompt helper: strip frontmatter, then trim body whitespace.
    return body.strip()


def _violations():
    violations = set()
    for soul in SOULS:
        text = soul.read_text(encoding="utf-8")
        path = soul.relative_to(ROOT).as_posix()
        for kind, pattern in RUN_SPECIFIC_PATTERNS.items():
            violations.update((path, kind, match.group()) for match in pattern.finditer(text))
    return violations


def test_each_rendered_soul_starts_with_the_shared_fragments_byte_for_byte():
    assert SOULS, "no rendered Hermes soul files found"
    shared_prefix = b"\n\n".join(_rendered_body(path) for path in SHARED_FRAGMENTS)
    for soul in SOULS:
        assert soul.read_bytes().startswith(shared_prefix), (
            f"{soul.relative_to(ROOT)} does not start with the rendered shared fragment sequence"
        )


def test_run_specific_values_match_only_the_reasoned_allowlist():
    entries = yaml.safe_load(ALLOWLIST.read_text(encoding="utf-8"))
    assert isinstance(entries, list), "allowlist must be a YAML list"

    allowed = {}
    for entry in entries:
        assert isinstance(entry, dict), f"invalid allowlist entry: {entry!r}"
        key = (entry.get("path"), entry.get("kind"), entry.get("match"))
        reason = entry.get("reason")
        assert all(isinstance(part, str) and part for part in key), f"invalid allowlist key: {entry!r}"
        assert isinstance(reason, str) and reason.strip(), f"allowlist entry needs a reason: {entry!r}"
        assert key not in allowed, f"duplicate allowlist entry: {key!r}"
        allowed[key] = reason

    found = _violations()
    new_violations = sorted(found - allowed.keys())
    newly_clean = sorted(allowed.keys() - found)
    assert not new_violations, f"new run-specific values found: {new_violations}"
    assert not newly_clean, f"allowlisted values are now clean; remove them: {newly_clean}"
