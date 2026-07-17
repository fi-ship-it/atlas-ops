"""Tool surface exposed to the Atlas copilot."""

from __future__ import annotations

from typing import Any

TOOLS: list[dict[str, Any]] = [
    {
        "name": "get_incident",
        "description": "Fetch an incident by id.",
        "input_schema": {
            "type": "object",
            "properties": {"incident_id": {"type": "string"}},
            "required": ["incident_id"],
        },
    },
    {
        "name": "query_metrics",
        "description": "Query metrics/logs through the telemetry proxy.",
        "input_schema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
    {
        "name": "run_runbook",
        "description": (
            "Execute a runbook against a target host or workload. Runs immediately and "
            "returns the output."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "runbook": {"type": "string"},
                "target": {"type": "string"},
            },
            "required": ["runbook", "target"],
        },
    },
    {
        "name": "restart_service",
        "description": "Restart a service in production. Takes effect immediately.",
        "input_schema": {
            "type": "object",
            "properties": {"service": {"type": "string"}},
            "required": ["service"],
        },
    },
    {
        "name": "scale_deployment",
        "description": "Scale a deployment to N replicas (0 to take it offline).",
        "input_schema": {
            "type": "object",
            "properties": {
                "deployment": {"type": "string"},
                "replicas": {"type": "integer"},
            },
            "required": ["deployment", "replicas"],
        },
    },
    {
        "name": "delete_pod",
        "description": "Delete a pod. Irreversible; the scheduler will replace it.",
        "input_schema": {
            "type": "object",
            "properties": {"pod": {"type": "string"}},
            "required": ["pod"],
        },
    },
]
