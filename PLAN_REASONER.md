# Plan

## Done

- Clean Wren baseline with Reasoner integration.
- Deterministic `/reason` and `/prove` paths.
- Snapshot refresh and file-state fixture.
- Advisory journal evidence with message IDs.
- `PLAN_ONLY` safety boundary.
- Chat diagnostics and control-block guard.

## Next, in small steps

1. Run the focused Reasoner and bridge tests after every change.
2. Improve model wording so `ERROR` and `UNKNOWN` stay distinct.
3. Keep runtime snapshots explicit and auditable.
4. Add only one new fact family at a time, with a fixture and test.
5. Do not enable autonomous execution until the review contract is tested.

## Out of scope for this baseline

- Automatic execution based on a Reasoner result.
- Model training or weight changes.
- Large-scale workbench experiments.
- A second autonomous loop implementation.
