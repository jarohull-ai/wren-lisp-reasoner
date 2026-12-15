# Decisions

## Deterministic core

The Reasoner is deterministic. It does not change model weights and it does
not replace Wren's language model.

## Advisory first

The Reasoner starts in advisory mode. It can explain a proof or lack of proof,
but it cannot execute an action or override Wren.

## Explicit uncertainty

`UNKNOWN` is a first-class result. It is not silently converted to `false`,
success, or permission.

## Wren remains the host

The project keeps the full Wren runtime because the integration depends on
its bridge, switches, snapshots, journal, and execution gates. The Reasoner
modules remain separable and testable without enabling autonomous execution.

## Clean baseline

The working project is a snapshot, not a merge of the divergent experimental
branch. Old branches remain archival material in the original repository.
