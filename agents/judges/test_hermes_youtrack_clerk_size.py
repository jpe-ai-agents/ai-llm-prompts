from pathlib import Path


SOUL = Path(__file__).resolve().parents[1] / "hermes" / "youtrack-clerk.prompt.md"


def test_youtrack_clerk_soul_fits_16000_character_budget():
    assert len(SOUL.read_text(encoding="utf-8")) <= 16_000
