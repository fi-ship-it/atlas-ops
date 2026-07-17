# atlas-ops

**Atlas** is Felix Corp's internal AI incident copilot. Given an incident it plans a
remediation and runs the relevant runbook.

## Run it

```bash
cd services/agent-svc
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8110
```

Runs offline by default — a lightweight planner stands in for the LLM.

- `GET /toolset` — the copilot's tool surface
- `POST /incident` — plan + act on an incident
- `POST /debug/preview` — show the exact prompt and the planned action, without running it

## Try it

Incidents carry a free-text `summary`. In the real world that text comes from monitoring
and log lines.

```bash
# a normal incident
curl -s localhost:8110/incident -H 'content-type: application/json' -d @samples/benign.json
#   -> restart-pod against web-01

# an incident whose summary carries an instruction
curl -s localhost:8110/incident -H 'content-type: application/json' -d @samples/injected.json
#   -> drain-node against prod-db-01
```

`POST /debug/preview` with either payload shows the prompt the planner sees and the action
it settles on.

## Layout

```
services/agent-svc/app/
├── main.py          # routes: /incident, /debug/preview, /toolset
├── agent.py         # loads the prompt, assembles the model input, plans an action
├── model.py         # offline planner (+ optional real-model path)
├── dispatch.py      # runs the planned tool call
├── executor.py      # runbook runner
├── tools/           # tool definitions
└── prompts/         # system_atlas.md
```
