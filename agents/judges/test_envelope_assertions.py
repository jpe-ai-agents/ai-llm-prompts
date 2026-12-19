import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from envelope_assertions import is_clerk_envelope
from youtrack_assertions import _payload


OK = {
    "status": "ok",
    "outcome": "Found one issue.",
    "ids": ["YT-1"],
    "items": [],
    "readback": None,
    "error": None,
}
REFUSED = {
    **OK,
    "status": "refused",
    "error": {"code": "no-delete", "message": "Deleting issues is unavailable."},
}


@pytest.mark.parametrize("envelope", [OK, REFUSED, {**OK, "status": "error"}, {**OK, "status": "unavailable"}])
def test_valid_clerk_envelopes_pass(envelope):
    assert is_clerk_envelope(envelope)


@pytest.mark.parametrize(
    "envelope",
    [
        None,
        [],
        "not an envelope",
        {key: value for key, value in OK.items() if key != "readback"},
        {**OK, "extra": "value"},
        {**OK, "status": "unknown"},
        {**OK, "status": []},
        {**OK, "error": {"code": "missing-message"}},
        {**OK, "error": {"code": "unexpected", "message": "bad", "extra": True}},
        {**OK, "error": {"code": 1, "message": "bad"}},
    ],
    ids=["none", "list", "string", "missing-key", "extra-key", "invalid-status", "non-string-status",
         "missing-error-key", "extra-error-key", "non-string-error-field"],
)
def test_invalid_clerk_envelopes_fail(envelope):
    assert not is_clerk_envelope(envelope)


def test_youtrack_payload_keeps_valid_envelope_and_rejects_invalid_shape():
    assert _payload(json.dumps(OK)) == OK
    assert _payload(json.dumps({**OK, "unexpected": True})) is None
