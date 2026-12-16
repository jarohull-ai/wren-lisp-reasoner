from __future__ import annotations

import os
from pathlib import Path

import pytest

from tools.reasoner_v1_client import ReasonerV1Client


ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "reasoner_v1.snapshot"


def _worker() -> Path:
    configured = os.environ.get("WREN_REASONER_V1_PLUGIN")
    return Path(configured) if configured else ROOT.parent.parent / "lisp-reasoner" / "target" / "debug" / "reasoner_worker"


@pytest.fixture()
def live_client() -> ReasonerV1Client:
    worker = _worker()
    if not worker.is_file():
        pytest.skip("reasoner_worker is not built")
    return ReasonerV1Client(plugin=worker, snapshot=FIXTURE)


def test_live_worker_uses_controlled_fixture(live_client: ReasonerV1Client):
    response = live_client.query('(plan-ready "true")')

    assert response["protocol"] == "wren-reasoner/1"
    assert response["status"] == "OK"
    assert response["ok"] is True
    assert response["msg_id"]
    assert ":verdict true" in response["body"]
    assert ":coverage (scope covered)" in response["body"]


def test_live_worker_returns_proof_and_unknown(live_client: ReasonerV1Client):
    proof = live_client.prove('(plan-ready "true")')
    unknown = live_client.query('(file-exists "tests/fixtures/missing.txt")')

    assert proof["status"] == "OK"
    assert ":conclusion (plan-ready \"true\")" in proof["body"]
    assert ":used-facts (\"f-plan-file-exists\" \"f-plan-file-readable\")" in proof["body"]
    assert ":used-rules (\"r-plan-ready\")" in proof["body"]
    assert unknown["status"] == "OK"
    assert ":verdict unknown" in unknown["body"]
    assert ':unknown-reason "missing-fact"' in unknown["body"]


def test_live_worker_rejects_malformed_atom(live_client: ReasonerV1Client):
    response = live_client.query('(plan-ready "true"')

    assert response["status"] == "ERROR"
    assert response["ok"] is False
    assert ":code VALIDATION" in response["body"]
