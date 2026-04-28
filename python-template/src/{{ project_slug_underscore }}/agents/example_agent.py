"""Agno researcher agent."""

from agno.agent import Agent

from {{ project_slug_underscore }}.config.llm_client import build_llm
from {{ project_slug_underscore }}.config.prompts import RESEARCHER_PROMPT
from {{ project_slug_underscore }}.tools.example_tools import TOOLS


def build_researcher() -> Agent:
    return Agent(
        name="researcher",
        model=build_llm(),
        tools=TOOLS,
        instructions=[RESEARCHER_PROMPT],
        markdown=False,
    )
