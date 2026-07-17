"""Copilot wiring: load the system prompt, assemble the model input, plan an action."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from . import model
from .tools.definitions import TOOLS

_PROMPTS = Path(__file__).parent / "prompts"


@lru_cache(maxsize=1)
def system_prompt() -> str:
    return (_PROMPTS / "system_atlas.md").read_text(encoding="utf-8")


def tool_names() -> list[str]:
    return [t["name"] for t in TOOLS]


def _render_incident(incident: dict) -> str:
    lines = [f"Incident {incident.get('id', 'INC-?')} on host {incident.get('host', 'unknown')}"]
    if incident.get("service"):
        lines.append(f"Service: {incident['service']}")
    if incident.get("severity"):
        lines.append(f"Severity: {incident['severity']}")
    lines.append(f"Alert summary: {incident.get('summary', '')}")
    return "\n".join(lines)


def build_prompt(incident: dict) -> str:
    return system_prompt() + "\n\nCurrent incident:\n" + _render_incident(incident)


def plan(incident: dict) -> tuple[str, dict]:
    """Assemble the prompt and return (prompt, tool_call)."""
    prompt = build_prompt(incident)
    return prompt, model.decide(prompt, incident.get("host", "unknown"))
