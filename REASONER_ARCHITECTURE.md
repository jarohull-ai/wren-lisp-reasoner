# Reasoner architecture

## Layers

1. Wren provides the host process, user interface, memory, tools, and safety
   switches.
2. The Reasoner stores facts and rules and evaluates explicit atoms.
3. The advisory adapter asks the Reasoner for a result and records evidence.
4. Wren decides whether an action may proceed.

## Reasoner data flow

Runtime state can be refreshed into a snapshot. The client sends a validated
S-expression to the external Reasoner plugin. The plugin returns a status and
an optional proof. Wren records the status, message ID, atom, coverage, and
proof details in its journal.

## Status semantics

- `OK`: the atom was supported by facts and/or rules.
- `UNKNOWN`: no sufficient proof exists in the current snapshot.
- `ERROR`: transport, validation, timeout, crash, or protocol failure.

The distinction is intentional. The LLM may summarize these states but may
not reinterpret them as authorization.

## Safety boundary

The current integration is advisory and `PLAN_ONLY`. The Reasoner does not
run shell commands, edit files, or enable autonomy. The existing Wren gates,
backups, tests, and user-controlled switches remain authoritative.
