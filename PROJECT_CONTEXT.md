# Project context

## Purpose

This is a clean working baseline for developing Wren together with the Lisp
Reasoner. Wren remains the host application and robot/companion project. The
Reasoner is a separate deterministic advisory layer for facts, rules, proofs,
and explicit uncertainty.

## Origin and attribution

The baseline is derived from the open-source [Wren project by Bunny
Xii](https://github.com/bunnyxoii/wren). The original author and project are
credited here because this work builds on that codebase while pursuing a
different direction: deterministic Lisp-based reasoning, advisory evidence,
and guarded development of Wren. The inherited MIT license remains in
`LICENSE`.

This repository was exported from the verified `lisp-reasoner` baseline. Local
workbenches, throwaway experiments, and unrelated uncommitted edits were not
exported.

## Current operating contract

- `autonomous_loop=false`
- `autonomy_mode=PLAN_ONLY`
- `reasoning_mode=ADVISORY`
- Reasoner statuses: `OK`, `UNKNOWN`, `ERROR`
- Wren owns execution decisions.
- `UNKNOWN` means insufficient proof, not permission.
- `ERROR` means a technical failure, not missing evidence.

## Important paths

- `tools/reasoner_client.py` — Wren client for the plugin.
- `tools/reasoner_advisory.py` — advisory interpretation and journal evidence.
- `tools/reasoner_snapshot.py` — runtime snapshot generation.
- `tools/qt_bridge.py` — `/reason`, `/prove`, and `/reason-refresh` entry points.
- `tools/autonomous_loop.py` — loop integration and safety gates.
- `tests/test_reasoner_*.py` — Reasoner integration tests.

## Working rule

Treat the deterministic Reasoner output and live filesystem checks as ground
truth. Treat model text as an explanation, never as proof of system state.
