"""Runbook execution.

In production this shells out to the runbook runner (Ansible / kubectl jobs). For the
demo service it records the action so the API can show what would have happened.
"""

from __future__ import annotations


def run(runbook: str, target: str) -> str:
    """Execute a runbook against a target and return its output."""
    return f"ran {runbook} against {target}"
