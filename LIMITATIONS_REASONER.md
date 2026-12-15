# Current limitations

- The Reasoner only knows facts present in its current snapshot.
- A valid atom can still return `UNKNOWN` when coverage is missing.
- The language model can describe a technical status imprecisely.
- The current project does not grant the Reasoner execution authority.
- The current safety settings are not a full sandbox. If an owner enables
  stronger Wren autonomy, model-generated actions may still modify or delete
  files; do not use that mode on production data.
- `autonomous_loop=false`, `autonomy_mode=PLAN_ONLY`, and
  `reasoning_mode=ADVISORY` are the verified defaults. They reduce exposure
  but do not prove that future autonomy is safe.
- Backups, an isolated worktree, review of plans/journal entries, and a tested
  stop/rollback path remain necessary before autonomy experiments.
- The exported baseline does not include old workbenches or experimental
  branches.
- Runtime API keys, local models, and ignored `self/` state are not part of
  the repository.
