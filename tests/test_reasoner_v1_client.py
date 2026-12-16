from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.reasoner_v1_client import ReasonerV1Client


SNAPSHOT = """\
(fact :id "f-001" :subject "sensor-1" :relation "temperature" :object "high" :source "event-001")
(rule :id "r-001" :premises ((temperature "high")) :conclusion (fan "on"))
"""


def _worker() -> Path:
    configured = os.environ.get("WREN_REASONER_V1_PLUGIN")
    return Path(configured) if configured else ROOT.parent.parent / "lisp-reasoner" / "target" / "debug" / "reasoner_worker"


@pytest.fixture()
def client(tmp_path: Path) -> ReasonerV1Client:
    worker = _worker()
    if not worker.is_file():
        pytest.skip("reasoner_worker is not built")
    snapshot = tmp_path / "knowledge.snapshot"
    snapshot.write_text(SNAPSHOT, encoding="utf-8")
    return ReasonerV1Client(plugin=worker, snapshot=snapshot)


def test_v1_query_and_proof_are_read_only(client: ReasonerV1Client):
    query = client.query('(fan "on")')
    assert query["ok"] is True
    assert query["status"] == "OK"
    assert query["body"].startswith("(result :verdict true")

    proof = client.prove('(fan "off")')
    assert proof["ok"] is True
    assert ":conclusion unknown" in proof["body"]


def test_v1_unknown_and_invalid_atom_are_not_actions(client: ReasonerV1Client):
    unknown = client.query('(fan "off")')
    assert unknown["ok"] is True
    assert ":verdict unknown" in unknown["body"]

    invalid = client.query("not-an-atom")
    assert invalid["status"] == "ERROR"
    assert invalid["ok"] is False


def test_v1_missing_snapshot_is_error(tmp_path: Path):
    client = ReasonerV1Client(plugin=_worker(), snapshot=tmp_path / "missing.snapshot")
    response = client.query('(fan "on")')
    assert response["status"] == "ERROR"
    assert "snapshot not found" in response["error"]
