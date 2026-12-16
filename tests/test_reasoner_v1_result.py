from tools.reasoner_v1_result import normalize_response


def test_normalizes_true_and_coverage():
    result = normalize_response(
        {"status": "OK", "body": "(result :verdict true :coverage (scope covered))"}
    )

    assert result.kind == "TRUE"
    assert result.coverage == "covered"


def test_normalizes_unknown_and_reason():
    result = normalize_response(
        {
            "status": "OK",
            "body": '(result :verdict unknown :coverage (scope covered) :unknown-reason "missing-fact")',
        }
    )

    assert result.kind == "UNKNOWN"
    assert result.unknown_reason == "missing-fact"


def test_normalizes_proof_and_unknown_proof():
    proof = normalize_response(
        {"status": "OK", "body": '(proof :conclusion (fan "on") :coverage (scope covered))'}
    )
    unknown = normalize_response(
        {
            "status": "OK",
            "body": '(proof :conclusion unknown :unknown-reason "missing-fact")',
        }
    )

    assert proof.kind == "PROOF"
    assert unknown.kind == "UNKNOWN"


def test_normalizes_structured_error():
    result = normalize_response(
        {"status": "ERROR", "body": '(error :code VALIDATION :message "bad atom")'}
    )

    assert result.kind == "ERROR"
    assert result.error_code == "VALIDATION"


def test_rejects_unstructured_or_action_bearing_responses():
    malformed = normalize_response({"status": "OK", "body": "true"})
    action = normalize_response({"status": "OK", "body": "", "action": "execute"})

    assert malformed.error_code == "PROTOCOL"
    assert action.error_code == "PROTOCOL"
