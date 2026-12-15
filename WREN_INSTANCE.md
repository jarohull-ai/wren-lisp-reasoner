# Canonical Wren instance

This note exists so a new Codex, Claude, Antigravity, or other agent does not
have to infer which application is Wren from appearance.

## Current canonical target

The one Linux Wren instance to inspect is:

```text
Root:  /home/jaro/Work/wren-lisp-reasoner
App:   /home/jaro/Work/wren-lisp-reasoner/ui_qt/build/wren-qt
Class: wren-qt
Title: W R E N · Linux Glass UI / Ollama Heartbeat
Bridge: /home/jaro/Work/wren-lisp-reasoner/tools/qt_bridge.py
```

The original `/home/jaro/Work/wren` repository is the historical laboratory.
It is not the active process and must not be selected for new work.

## Identification rule

The process/window identity is ground truth. Confirm it with Hyprland:

```bash
hyprctl clients -j | jq -r '.[] | select(.class == "wren-qt") | [.pid, .class, .title, .workspace.id, .at, .size] | @json'
```

Expected result: exactly one record. `astra2`, `Hermes`, `chatgpt`,
`google-chrome`, and a Tk window titled `Wren` are not the canonical target.

## Screenshot rule

Select the `wren-qt` window by its exact window address, capture the desktop,
and crop to the coordinates and size returned by `hyprctl clients -j`. A
screenshot is valid only if it visibly contains the WREN logo, the current Wren
Qt navigation/chat UI, and the Wren heartbeat panel. Never substitute an Astra
dashboard or an old Tk screenshot.
