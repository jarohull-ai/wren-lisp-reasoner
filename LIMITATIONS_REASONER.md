# Current limitations

- The Reasoner only knows facts present in its current snapshot.
- A valid atom can still return `UNKNOWN` when coverage is missing.
- The language model can describe a technical status imprecisely.
- The current project does not grant the Reasoner execution authority.
- The exported baseline does not include old workbenches or experimental
  branches.
- Runtime API keys, local models, and ignored `self/` state are not part of
  the repository.
