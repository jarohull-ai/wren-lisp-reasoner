# Cleanup map and source of truth

## Active development

The active project is:

```text
/home/jaro/Work/wren-lisp-reasoner
branch: main
remote: https://github.com/jarohull-ai/wren-lisp-reasoner
```

This is the project to open first and the only project that should receive
new development work for the Lisp Reasoner direction.

## Historical Wren laboratory

The original Wren working tree remains available at:

```text
/home/jaro/Work/wren
branch: lisp-reasoner
commit: aef8df6
remote branch: origin/lisp-reasoner
tag: reasoner-mvp-2026-12-15
```

This branch is the historical laboratory record. It is not the active working
tree for the new project. Its tracked working tree was cleaned after the local
experiments were archived.

## Local archive

The removed local experiments and uncommitted edits are preserved outside both
repositories at:

```text
/home/jaro/Work/wren-lab-archive-2026-12-15
```

It contains:

- `tracked-dirty/working-tree.patch` — edits from `main.py`,
  `tools/cloud_api.py`, `tools/reasoner_client.py`, and
  `tools/skill_learning.py`;
- `untracked-experiments/workbench/`;
- `untracked-experiments/wren-git-test/`;
- `untracked-experiments/wren-mcp-test/`.

The archive is not required to build or run `wren-lisp-reasoner/main`. It may
be deleted later only after confirming that no additional experiment needs to
be recovered. Deleting it cannot change the active GitHub project.

## Cleanup result

The following were removed from the old Wren working tree only after copying
them to the archive:

- `workbench/`, including its nested `wren_evo` laboratory;
- `wren-git-test/`;
- `wren-mcp-test/`.

No remote branch was deleted. No upstream Wren history was rewritten. The
active project and the historical laboratory are separate on purpose.
