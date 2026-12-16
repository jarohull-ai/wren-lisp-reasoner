# Reasoner compatibility

The canonical compatibility matrix for the legacy plugin and Reasoner v1 is
maintained in the `lisp-reasoner` repository:

[`COMPATIBILITY_MATRIX.md`](../../lisp-reasoner/COMPATIBILITY_MATRIX.md)

Key rule: keep `/reason` and `/prove` on the legacy client while the opt-in
`/reason-v1` and `/prove-v1` routes are used for comparison. Do not collapse
v1 `unknown` into legacy `false`.
