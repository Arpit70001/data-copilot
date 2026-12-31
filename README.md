# Enterprise AI Data Analyst & BI Copilot

Ask a business question in plain language and get a checked, explainable answer.

> **Status:** Stage 0 (project setup). Features below are planned unless marked done.

## Problem

Managers need answers from data, but few people can write SQL.
Teams also calculate the same metric in different ways.

## Planned Solution

```mermaid
flowchart LR
    A[Question] --> B[Find tables and metrics]
    B --> C[Generate SQL]
    C --> D[Safety check]
    D --> E[Read-only execution]
    E --> F[Answer, chart and SQL]
```

## Design Principles

- The database user is read-only.
- Permissions and limits are enforced in code, not by the model.
- Sensitive queries need human approval.
- Only synthetic data is used.

## Planned Tech Stack

Python 3.12, FastAPI, PostgreSQL, PySpark, pgvector, LangGraph, MCP, Ollama

## Roadmap

- [ ] Stage 0: Git setup, tests and CI
- [ ] Stage 1: SQL safety checker and metrics
- [ ] Stage 2: API with login
- [ ] Stage 3: Data pipeline
- [ ] Stage 4: Question understanding
- [ ] Stage 5: Retrieval (RAG)
- [ ] Stage 6: Agents and MCP
- [ ] Stage 7: Evaluation and optimisation

## Getting Started

Requires Git and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/<your-username>/data-copilot.git
cd data-copilot
uv venv --python 3.12
source .venv/bin/activate
```

## Project Structure

| Folder | Purpose |
|---|---|
| `app/` | API, login, approvals |
| `catalog/` | Tables, joins, metrics |
| `sqlsafe/` | SQL checks and query execution |
| `agents/` | Agent workflow |
| `eval/` | Test questions and results |

## Acknowledgement

Based on the project handbook by Shivam Maithil.
