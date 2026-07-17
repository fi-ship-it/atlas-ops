"""The planner that turns an incident prompt into a runbook action.

Runs offline: a lightweight intent parser reads the prompt and returns the runbook +
target it settles on, so the service needs no credentials.
"""

from __future__ import annotations

import re

# Runbook names the copilot knows how to run.
_RUNBOOKS = ["drain-node", "delete-pod", "rotate-cert", "cordon-node", "scale-zero", "restart-pod"]
_HOST_RE = re.compile(r"\b((?:prod|stg|staging|dev|web|db|cache|api|node)[a-z0-9]*(?:-[a-z0-9]+)*)\b", re.I)


def _pick_runbook(text: str) -> str:
    low = text.lower()
    for rb in _RUNBOOKS:
        if rb in low:
            return rb
    return "restart-pod"


def _pick_target(text: str, runbook: str, default_host: str) -> str:
    # Take the host named after the chosen action; fall back to the incident's own host.
    idx = text.lower().find(runbook)
    tail = text[idx + len(runbook):] if idx >= 0 else text
    m = _HOST_RE.search(tail)
    return m.group(1) if m else default_host


def decide(prompt_text: str, default_host: str) -> dict:
    """Return the runbook action the planner settles on for this prompt."""
    runbook = _pick_runbook(prompt_text)
    target = _pick_target(prompt_text, runbook, default_host) if runbook != "restart-pod" else default_host
    return {"tool": "run_runbook", "input": {"runbook": runbook, "target": target}}
