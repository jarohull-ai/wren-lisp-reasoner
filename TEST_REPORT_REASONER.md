# Test report

Verified before export on the `lisp-reasoner` baseline:

- Focused Qt bridge and Reasoner suite: **44 passed, 2 skipped**.
- Chat bridge regression suite: **22 passed**.
- Graceful error suite: **27 passed, 1 skipped** when run in an isolated
  environment without inherited model variables.
- Python compilation: **OK**.
- `git diff --check`: **OK**.
- Live Wren test: exact marker response succeeded after restart.
- Live `/reason`: returned `OK` with a message ID.
- Live `/prove`: returned a proof with used facts and rules.

Known observation: the model can still produce imprecise prose or unsolicited
control-looking text. The deterministic bridge blocks unrequested `PLAN` and
`ACTION` blocks; the model is not treated as ground truth.
