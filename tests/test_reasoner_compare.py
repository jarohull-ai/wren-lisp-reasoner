from __future__ import annotations

from tools.reasoner_compare import classify_difference


def test_classifies_legacy_false_as_v1_unknown():
    old = {"status": "OK", "body": "false"}
    new = {
        "status": "OK",
        "body": '(result :verdict unknown :coverage (scope covered) :unknown-reason "missing-fact")',
    }

    assert classify_difference(old, new) == "legacy_false_vs_v1_unknown"


def test_does_not_treat_transport_ok_as_logical_truth():
    old = {"status": "OK", "body": "false"}
    new = {"status": "OK", "body": '(result :verdict true :coverage (scope covered))'}

    assert classify_difference(old, new) == "different_or_unclassified"


def test_classifies_matching_proofs():
    old = {"status": "OK", "body": '(proof :conclusion (plan-ready "true"))'}
    new = {"status": "OK", "body": '(proof :conclusion (plan-ready "true") :coverage (scope covered))'}

    assert classify_difference(old, new) == "equivalent_proof"


def test_classifies_matching_unknown_proofs():
    old = {"status": "OK", "body": "(proof :conclusion unknown)"}
    new = {"status": "OK", "body": '(proof :conclusion unknown :unknown-reason "missing-fact")'}

    assert classify_difference(old, new) == "equivalent_unknown"
