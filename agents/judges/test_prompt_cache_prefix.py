"""Hermes souls keep static shared text first and ratchet run-specific literals."""

from collections import Counter
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[2]
SHARED_FRAGMENTS = (
    "agents/prompts/shared/agent-hierarchy.md",
    "agents/prompts/shared/trackers.md",
    "agents/prompts/shared/clerk-envelope.md",
)
ALLOWLIST = ROOT / "agents/judges/cache_prefix_allowlist.yaml"

ISO_DATETIME = re.compile(
    r"\b\d{4}-\d{2}-\d{2}[Tt](?:[01]\d|2[0-3]):[0-5]\d"
    r"(?::[0-5]\d(?:\.\d+)?)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):?[0-5]\d)?\b"
)
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
ISO_TIME = re.compile(
    r"(?<![A-Za-z0-9_:])(?:[01]\d|2[0-3]):[0-5]\d"
    r"(?::[0-5]\d(?:\.\d+)?)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):?[0-5]\d)?\b"
)
UUID = re.compile(r"\b[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}\b")
PLACEHOLDER = re.compile(r"\{\{|\$\{")
# Fully qualified DNS names and IPv4 literals are the unambiguous host-like forms in prompt text.
HOSTNAME = re.compile(
    r"(?<![A-Za-z0-9_-])(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"[A-Za-z](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])(?![A-Za-z0-9_-])"
)
IPV4 = re.compile(
    r"(?<![0-9.])(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    r"(?:\.(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])){3}(?![0-9.])"
)


def _status_sentence() -> bytes:
    # The status-line marker is replaced by the sentence in the rendered Slack fragment; check-hermes proves it matches.
    rendered = (ROOT / "agents/hermes/slack-output.md").read_bytes().decode("utf-8")
    return next(line[2:] for line in rendered.splitlines() if line.startswith("- Status lines:")).encode("utf-8")


def _prompt_body(path: str) -> bytes:
    body = (ROOT / path).read_bytes().split(b"\n---\n", 1)[1].strip()
    if b"<!-- output-format -->" in body:
        body = body.replace(b"<!-- output-format -->", _prompt_body("agents/prompts/shared/output-format.md"))
    return body.replace(b"<!-- status-scale -->", _status_sentence())


def _findings(path: Path) -> Counter[tuple[str, str, str]]:
    text = path.read_text(encoding="utf-8")
    findings: Counter[tuple[str, str, str]] = Counter()
    relative_path = path.relative_to(ROOT).as_posix()

    def add(kind: str, value: str) -> None:
        findings[(relative_path, kind, value)] += 1

    for match in ISO_DATETIME.finditer(text):
        add("iso-datetime", match.group())
    without_datetimes = ISO_DATETIME.sub("", text)
    for match in ISO_DATE.finditer(without_datetimes):
        add("iso-date", match.group())
    for match in ISO_TIME.finditer(without_datetimes):
        add("iso-time", match.group())
    for match in UUID.finditer(text):
        add("uuid", match.group())
    for match in PLACEHOLDER.finditer(text):
        add("placeholder", match.group())
    for match in HOSTNAME.finditer(text):
        add("host", match.group())
    for match in IPV4.finditer(text):
        add("ip-address", match.group())
    return findings


def test_shared_fragments_are_the_byte_exact_prefix_of_each_soul():
    shared = b"\n\n".join(_prompt_body(path) for path in SHARED_FRAGMENTS)
    for soul_path in sorted((ROOT / "agents/hermes").glob("*.soul.md")):
        name = soul_path.name.removesuffix(".soul.md")
        prompt = _prompt_body(f"agents/prompts/hermes/{name}.md")
        source = yaml.safe_load((ROOT / f"agents/{name}.yaml").read_text())
        extends = source.get("extends")
        profile = yaml.safe_load((ROOT / f"agents/profiles/{extends}.yaml").read_text()) if extends else {}
        fragment_paths = profile.get("soul_fragments", []) + source.get("soul_fragments", [])
        fragments = b"".join(_prompt_body(path) + b"\n\n" for path in fragment_paths)
        expected = shared + b"\n\n" + fragments + prompt + b"\n"
        assert soul_path.read_bytes() == expected, soul_path.name


def test_souls_have_no_new_run_specific_literals():
    allowlist = yaml.safe_load(ALLOWLIST.read_text(encoding="utf-8"))
    entries = allowlist["violations"]
    expected: Counter[tuple[str, str, str]] = Counter()
    valid_kinds = {"iso-datetime", "iso-date", "iso-time", "uuid", "placeholder", "host", "ip-address"}
    for entry in entries:
        assert set(entry) == {"path", "kind", "match", "reason", "ticket"}
        assert re.fullmatch(r"zammad#\d+", str(entry["ticket"])), entry
        assert entry["kind"] in valid_kinds
        assert isinstance(entry["reason"], str) and entry["reason"].strip()
        expected[(entry["path"], entry["kind"], entry["match"])] += 1

    actual: Counter[tuple[str, str, str]] = Counter()
    for soul_path in sorted((ROOT / "agents/hermes").glob("*.soul.md")):
        actual.update(_findings(soul_path))

    new = actual - expected
    now_clean = expected - actual
    assert not new and not now_clean, (
        f"New violations: {new}; allowlisted violations now clean: {now_clean}"
    )
