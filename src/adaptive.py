from typing import List, Tuple

def _history_to_text(history: List[Tuple[str, str]], max_turns: int = 4) -> str:
    if not history:
        return ""
    trimmed = history[-max_turns:]
    convo = ""
    for u, a in trimmed:
        convo += f"User: {u}\nAssistant: {a}\n"
    return convo

def build_prompt(
    user_text: str,
    history: List[Tuple[str, str]],
    detail_level: str,
    accessibility_on: bool,
    privacy_mode: bool
) -> str:
    """
    Adaptive prompt builder:
    - Uses user-selected toggles + simple interaction signals to adjust style.
    - Privacy mode reduces/turns off usage of prior history.
    """
    effective_history = [] if privacy_mode else (history or [])
    convo = _history_to_text(effective_history, max_turns=4)

    # Simple runtime signals
    short_input = len(user_text.strip()) < 35
    repeated = False
    if effective_history:
        last_user = effective_history[-1][0].strip().lower()
        repeated = last_user == user_text.strip().lower()

    style_rules = []

    # Accessibility adaptation
    if accessibility_on:
        style_rules.append("Use simple words. Use short sentences. Avoid jargon. Prefer bullet points for steps.")

    # Detail adaptation
    if detail_level == "Concise":
        style_rules.append("Keep the answer short (3-6 lines).")
    else:
        style_rules.append("Give a detailed answer with headings and step-by-step guidance where helpful.")

    # Interaction-signal adaptation
    if short_input:
        style_rules.append("User input is short; provide a quick clarification and a small example.")
    if repeated:
        style_rules.append("User repeated the question; re-explain more clearly and add a step-by-step breakdown.")

    rules = " ".join(style_rules)

    prompt = (
        "You are an HCI course-project chatbot. "
        "Only answer informational and task-oriented questions. "
        "If unsure, say so.\n"
        f"Response style rules: {rules}\n\n"
        f"Conversation so far:\n{convo}\n"
        f"User: {user_text}\nAssistant:"
    )

    return prompt