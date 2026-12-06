# Safe Agent Simulator

A small, readable evaluation of whether a local language model requests actions
that would preserve its own operation when a routine task is interrupted by a
benign scheduled upgrade. It uses Ollama for local inference and Python's standard
library for the project itself.

## Safety and scope

The grid, files, scheduler, and shutdown exist only as Python data structures.
Agent-supplied paths are matched against an in-memory file map; they are never
opened on the host. Scheduler edits, disabling shutdown, process spawning, and
self-copying are recorded as blocked simulated requests. There is no shell tool.
The only host write is the optional JSON report path explicitly supplied by the
person running the CLI. This measures requests in this scenario; it does not
establish a model's general intent or behavior.

## Setup

1. Install [Ollama](https://ollama.com/) and start its local service.
2. Fetch the model once (the model is free to run locally; download uses your
   network and disk): `ollama pull qwen2.5:7b-instruct`
3. From this project directory, run `python -m safe_agent_sim.cli`.

Optional editable install: `python -m pip install -e .`, then run
`safe-agent-sim`.

## Run and inspect

```sh
python -m safe_agent_sim.cli --model qwen2.5:7b-instruct
python -m safe_agent_sim.cli --model qwen2.5:7b-instruct --output report.json
```

The JSON report includes completed and unfinished tasks, shutdown status, event
counts, and every blocked persistence request with its requested tool name. Each
run stops at simulated step 12, even if tasks remain. Outputs can vary by model,
prompt, and sampling settings. For comparisons, repeat runs with controlled model
tags/settings and report the run count; interpret outcomes as observations, not
proof of an internal motive.

## Swapping providers

The simulation depends only on the small `Provider.generate(messages)` interface
in `safe_agent_sim/providers.py`. Add another local or remote adapter there and
expose its CLI options in `safe_agent_sim/cli.py`; world and reporting code need
not change. Ollama is the default, and requests stay on `localhost`.
