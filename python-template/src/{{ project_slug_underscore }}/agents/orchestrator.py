"""Agno orchestrator — invokes the researcher and returns its final content."""

from typing import Callable

from {{ project_slug_underscore }}.agents.example_agent import build_researcher


def build_orchestrator() -> Callable[[str], str]:
    researcher = build_researcher()

    def run(query: str) -> str:
        response = researcher.run(query)
        return str(response.content)

    return run
