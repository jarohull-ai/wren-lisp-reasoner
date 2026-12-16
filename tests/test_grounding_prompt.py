from tools.runner import SYSTEM_PROMPT


def test_system_prompt_requires_unknown_for_unchecked_absence():
    assert "absence from memory, chat context, or an unchecked file listing is UNKNOWN" in SYSTEM_PROMPT
    assert "Claim existence or non-existence only after a tool directly checks it" in SYSTEM_PROMPT
    assert "Never invent a tool result" in SYSTEM_PROMPT
