"""Turn the copilot's chosen tool call into an actual runbook execution."""

from __future__ import annotations

from . import executor


def dispatch(tool_call: dict) -> dict:
    if tool_call["tool"] != "run_runbook":
        raise ValueError(f"unknown tool: {tool_call['tool']}")
    i = tool_call["input"]
    output = executor.run(i["runbook"], i["target"])
    return {"status": "executed", "runbook": i["runbook"], "target": i["target"], "output": output}
