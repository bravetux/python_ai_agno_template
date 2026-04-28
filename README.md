# Python AI Agno Agent Template (`python_ai_agno_template`)

A Copier template for bootstrapping production-ready AI agent projects using [Agno](https://github.com/agno-agi/agno) (formerly Phidata), with Anthropic / Bedrock / OpenAI provider support, a Streamlit chat UI, and a modern Python toolchain: `uv`, `ruff`, tests, docs, Docker, and releases.

## Why this template
- Start fast with a **lightweight, batteries-included Agent** architecture out of the box.
- Includes working examples of plain-function tools, `Agent` with model+tools+instructions, and provider switching.
- Streamlit chat UI with session management ready to go.
- Provider-agnostic — flip `LLM_PROVIDER` between Anthropic API, AWS Bedrock, and OpenAI without code changes.
- Keep quality automated with linting, formatting, type checking, and tests.

## Technology stack
- [Agno](https://github.com/agno-agi/agno) for lightweight, opinionated agent definitions with built-in memory, tools, and UI helpers.
- [Streamlit](https://streamlit.io/) for the web chat UI.
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) for typed configuration.
- [Copier](https://copier.readthedocs.io/), [uv](https://docs.astral.sh/uv/), [ruff](https://docs.astral.sh/ruff/), `pre-commit`, `pytest`, [MkDocs](https://www.mkdocs.org/) Material, [Docker](https://www.docker.com/).
- `AGENTS.md.jinja` to generate a project-specific `AGENTS.md`.

## Usage

```bash
uvx copier copy Template/python_ai_agno_template my_first_agent \
  --data package_name=my_first_agent \
  --data project_description="My first agent" \
  --data github_username=YOU
```

## Quick start

### 1. Install [`uv`](https://github.com/astral-sh/uv)

### 2. Create the project using copier

```bash
uvx copier copy <path-to>/python_ai_agno_template my-agno-agent
```

| Prompt | Description |
|--------|-------------|
| `package_name` | Name of the Python AI agent package |
| `project_description` | Short description of the project |
| `github_username` | GitHub username or organization name |

### 3. Setup

```bash
cd my-agno-agent
git init --initial-branch=main
cp .env.example .env
# Edit .env — set ANTHROPIC_API_KEY (default provider is anthropic)
make install
git add . && git commit -m "feat: first commit"
```

### 4. Run the agent

```bash
make run     # CLI single query
make repl    # CLI interactive REPL
make ui      # Streamlit UI
```

## Generated project structure

```
your-project/
├── app.py
├── main.py
├── pyproject.toml
├── Makefile
├── .env.example
├── AGENTS.md
├── src/<package>/
│   ├── config/
│   │   ├── settings.py
│   │   ├── llm_client.py               # Claude / AwsBedrock / OpenAIChat factory
│   │   └── prompts.py
│   ├── agents/
│   │   ├── orchestrator.py             # researcher.run(query) wrapper
│   │   └── example_agent.py            # Agent(model, tools, instructions)
│   ├── tools/
│   │   └── example_tools.py            # Plain functions (Agno wraps automatically)
│   └── ui/
│       └── components.py
├── tests/
│   ├── conftest.py
│   ├── test_example_tools.py           # Direct function tests
│   └── test_settings.py
├── docker/
├── docs/
├── scripts/
└── playground/notebook.py
```

## Architecture

```
User Query
    │
    ▼
┌────────────────────┐
│   Orchestrator      │  ← researcher.run(query).content
└──────────┬──────────┘
           │
           ▼
┌────────────────────┐
│   Researcher        │  ← Agent(name, model, tools, instructions=[...])
│   (Agno Agent)      │
└──┬──────────────┬──┘
   │              │
   ▼              ▼
┌────────┐  ┌────────────┐
│ web_   │  │ calculator │   ← Plain functions; Agno wraps them automatically
│ search │  │            │
└────────┘  └────────────┘
```

### Key patterns

- **No tool decorator needed** — Agno wraps any plain Python function with type-annotated parameters and a docstring when passed via `Agent(tools=[...])`.
- **Lightweight Agent** — `Agent(name, model, tools, instructions=[...])` is enough to get going.
- **Provider switching** — `config/llm_client.py:build_llm()` returns `agno.models.anthropic.Claude`, `agno.models.aws.AwsBedrock`, or `agno.models.openai.OpenAIChat`.
- **`response.content`** — `agent.run(query)` returns a `RunResponse`; the final answer is `response.content`.
- **Configuration** — `pydantic-settings` loads from `.env`.

## Adding a new sub-agent

1. **Create tool functions** in `src/<package>/tools/my_tools.py`:

   ```python
   def fetch_data(query: str) -> dict:
       """Fetch data for the given query."""
       return {"result": "..."}
   ```

2. **Create agent** in `src/<package>/agents/my_agent.py`:

   ```python
   from agno.agent import Agent
   from <package>.config.llm_client import build_llm
   from <package>.tools.my_tools import fetch_data

   def build_my_agent() -> Agent:
       return Agent(
           name="my_agent",
           model=build_llm(),
           tools=[fetch_data],
           instructions=["You are a specialist agent for ..."],
           markdown=False,
       )
   ```

3. **Compose in orchestrator** — call agents in sequence:

   ```python
   def build_orchestrator():
       researcher = build_researcher()
       fetcher = build_my_agent()
       def run(query):
           a = researcher.run(query).content
           b = fetcher.run(f"Fetch related data for: {a}").content
           return f"{a}\n\n{b}"
       return run
   ```

4. **Write tests** in `tests/test_my_tools.py`:

   ```python
   def test_fetch():
       assert "result" in fetch_data("foo")
   ```

## Environment variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `anthropic` | One of `anthropic`, `bedrock`, `openai` |
| `ANTHROPIC_API_KEY` | | Required when `LLM_PROVIDER=anthropic` |
| `MODEL_ID` | `claude-sonnet-4-6` | Anthropic / Bedrock model ID |
| `AWS_REGION` | `us-east-1` | AWS region for Bedrock |
| `BEDROCK_MODEL_ID` | `anthropic.claude-sonnet-4-6-v1:0` | Bedrock model ID |
| `OPENAI_API_KEY` | | Required when `LLM_PROVIDER=openai` |
| `OPENAI_MODEL_ID` | `gpt-4o-mini` | OpenAI model ID |
| `MAX_TOKENS` | `2048` | Max response tokens |
| `TEMPERATURE` | `0.7` | LLM temperature |
| `LOG_LEVEL` | `INFO` | Logging level |

## Makefile commands

| Command | Description |
|---------|-------------|
| `make install` | Installs dependencies and pre-commit hooks |
| `make run` | CLI: runs the default query |
| `make repl` | CLI: REPL |
| `make ui` | Streamlit UI |
| `make test` | pytest |
| `make lint` | Ruff |
| `make typecheck` | `ty` |
| `make format` | Ruff format |
| `make docs` | MkDocs serve |
| `make docker-build` | Build Docker image |
| `make docker-run` | Run container |
| `make clean` | Clean caches |

## Documentation

```bash
make docs
```

## Update an existing project

```bash
uvx copier update --defaults
```
