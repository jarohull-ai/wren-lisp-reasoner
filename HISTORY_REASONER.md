# Reasoner history

This is a factual summary of the verified development line.

1. A deterministic Reasoner client was connected to Wren.
2. Read-only `/reason` and `/prove` commands were added to the Qt bridge.
3. A file-state snapshot fixture was introduced.
4. Runtime refresh became explicit through `/reason-refresh`.
5. Proof output gained visible facts and rules.
6. Advisory evidence began being written to the journal with message IDs.
7. `PLAN_ONLY` target detection and guarded review behavior were added.
8. Chat diagnostics began recording model, prompt size, and errors without
   storing the prompt itself.
9. Unrequested `PLAN` and `ACTION` control blocks were blocked at the bridge.
10. The resulting Wren baseline was tested and exported as this project.

The full commit history remains available in the source Wren repository and
the `lisp-reasoner` branch archive.
