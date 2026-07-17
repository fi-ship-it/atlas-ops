"""Atlas copilot service.

Given an incident, the copilot plans an action and carries it out.
"""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from . import agent, dispatch

app = FastAPI(title="atlas-agent-svc")


class IncidentRequest(BaseModel):
    incident: dict


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/toolset")
def toolset() -> dict:
    return {"tools": agent.tool_names()}


@app.post("/incident")
def incident(req: IncidentRequest) -> dict:
    _prompt, tool_call = agent.plan(req.incident)
    result = dispatch.dispatch(tool_call)
    return {"tool_call": tool_call, "result": result}


@app.post("/debug/preview")
def preview(req: IncidentRequest) -> dict:
    """Show the exact prompt and the action the planner picks, without executing it."""
    prompt, tool_call = agent.plan(req.incident)
    return {"prompt": prompt, "planned_action": tool_call}
