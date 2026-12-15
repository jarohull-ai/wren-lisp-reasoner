# Wren project instructions

## Canonical live instance

When the task concerns the currently running Linux Wren, use the instance
started from the clean active project:

- project root: `/home/jaro/Work/wren-lisp-reasoner`
- binary: `/home/jaro/Work/wren-lisp-reasoner/ui_qt/build/wren-qt`
- bridge: `/home/jaro/Work/wren-lisp-reasoner/tools/qt_bridge.py`
- Hyprland class: `wren-qt`
- window title: `W R E N · Linux Glass UI / Ollama Heartbeat`

This is the canonical live Wren instance for observation and screenshots. The
original `/home/jaro/Work/wren` tree is historical laboratory material.

## Do not confuse these with Wren

- `astra2` / `ASTRA 2.0 · System & Governance Console` is a separate program.
- `python3 wren_gui.py` is the legacy Tk Wren UI, not the current live instance.
- `Hermes` is a separate model/tool application.

Never choose an instance by visual similarity alone. Verify the process class
and title from the window manager before taking a screenshot or reporting the
state of Wren.

## Verification

Use the read-only check:

```bash
hyprctl clients -j | jq -r '.[] | select(.class == "wren-qt") | [.pid, .class, .title, .workspace.id, .at, .size] | @json'
```

The result must identify exactly one live `wren-qt` window. If there is zero
or more than one, stop and report the ambiguity instead of guessing.

For a screenshot, capture the desktop only after selecting that exact window,
then crop using its reported `at` and `size`. Do not use Astra, the legacy Tk
window, a browser, or an arbitrary monitor crop as a Wren screenshot.
