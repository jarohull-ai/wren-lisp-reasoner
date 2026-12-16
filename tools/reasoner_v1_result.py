"""Conservative normalization of read-only Reasoner v1 responses."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class NormalizedResult:
    kind: str
    body: str = ""
    coverage: str | None = None
    unknown_reason: str | None = None
    error_code: str | None = None


_COVERAGE_RE = re.compile(r":coverage \(scope ([^)]+)\)")
_UNKNOWN_REASON_RE = re.compile(r':unknown-reason "([^"]+)"')
_ERROR_CODE_RE = re.compile(r":code ([A-Z_]+)")


def normalize_response(response: dict) -> NormalizedResult:
    """Map a v1 response to a small explicit model; never authorizes action."""
    body = str(response.get("body", ""))
    if any(key in response for key in ("action", "execute", "approve")):
        return NormalizedResult("ERROR", body=body, error_code="PROTOCOL")

    status = response.get("status")
    if status == "ERROR":
        return NormalizedResult(
            "ERROR",
            body=body,
            error_code=_ERROR_CODE_RE.search(body).group(1)
            if _ERROR_CODE_RE.search(body)
            else None,
        )
    if status != "OK":
        return NormalizedResult("ERROR", body=body, error_code="PROTOCOL")

    coverage_match = _COVERAGE_RE.search(body)
    coverage = coverage_match.group(1) if coverage_match else None
    reason_match = _UNKNOWN_REASON_RE.search(body)
    unknown_reason = reason_match.group(1) if reason_match else None

    if body.startswith("(result ") and ":verdict true" in body:
        return NormalizedResult("TRUE", body=body, coverage=coverage)
    if body.startswith("(result ") and ":verdict unknown" in body:
        return NormalizedResult(
            "UNKNOWN", body=body, coverage=coverage, unknown_reason=unknown_reason
        )
    if body.startswith("(proof ") and ":conclusion unknown" in body:
        return NormalizedResult(
            "UNKNOWN", body=body, coverage=coverage, unknown_reason=unknown_reason
        )
    if body.startswith("(proof ") and ":conclusion (" in body:
        return NormalizedResult("PROOF", body=body, coverage=coverage)
    return NormalizedResult("ERROR", body=body, error_code="PROTOCOL")
