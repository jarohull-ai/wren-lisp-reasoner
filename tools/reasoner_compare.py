"""Read-only comparison harness for the legacy and Reasoner v1 backends."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.reasoner_client import ReasonerClient
from tools.reasoner_v1_client import ReasonerV1Client


DEFAULT_ATOMS = (
    '(reasoner-plan-ready "true")',
    '(file-exists "PLAN_REASONER.md")',
    '(file-exists "missing.txt")',
    '(plan-ready "true")',
    '(file-exists "PLAN_REASONER.md"',
)


def _body(response: dict) -> str:
    return str(response.get("body", ""))


def classify_difference(old: dict, new: dict) -> str:
    """Classify a pair without treating transport OK as logical truth."""
    old_body = _body(old)
    new_body = _body(new)
    if old.get("status") == "OK" and old_body == "true" and ":verdict true" in new_body:
        return "equivalent_true"
    if old.get("status") == "OK" and old_body == "false" and ":verdict unknown" in new_body:
        return "legacy_false_vs_v1_unknown"
    if old.get("status") == "ERROR" and new.get("status") == "ERROR":
        return "equivalent_error"
    if ":conclusion unknown" in old_body and ":conclusion unknown" in new_body:
        return "equivalent_unknown"
    if "(proof " in old_body and "(proof " in new_body:
        return "equivalent_proof"
    return "different_or_unclassified"


def compare_backends(
    snapshot: Path,
    atoms: tuple[str, ...] = DEFAULT_ATOMS,
    old_plugin: str | os.PathLike[str] | None = None,
    new_plugin: str | os.PathLike[str] | None = None,
) -> dict:
    """Run the same read-only QUERY/PROVE matrix against both backends."""
    old = ReasonerClient(plugin=old_plugin, snapshot=snapshot)
    new = ReasonerV1Client(plugin=new_plugin, snapshot=snapshot)
    cases = []
    for atom in atoms:
        for command, method in (("QUERY", "query"), ("PROVE", "prove")):
            old_response = getattr(old, method)(atom)
            new_response = getattr(new, method)(atom)
            cases.append(
                {
                    "command": command,
                    "atom": atom,
                    "classification": classify_difference(old_response, new_response),
                    "legacy": old_response,
                    "v1": new_response,
                }
            )
    return {
        "snapshot": str(snapshot),
        "read_only": True,
        "cases": cases,
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", required=True, type=Path)
    parser.add_argument("--old-plugin", default=os.environ.get("WREN_REASONER_PLUGIN"))
    parser.add_argument("--new-plugin", default=os.environ.get("WREN_REASONER_V1_PLUGIN"))
    parser.add_argument("--output", type=Path)
    return parser


def main() -> int:
    args = _parser().parse_args()
    report = compare_backends(args.snapshot, old_plugin=args.old_plugin, new_plugin=args.new_plugin)
    rendered = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
