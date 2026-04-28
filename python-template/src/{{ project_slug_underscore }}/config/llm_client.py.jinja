"""Agno model factory."""

from {{ project_slug_underscore }}.config import get_settings


def build_llm():
    s = get_settings()
    if s.llm_provider == "anthropic":
        from agno.models.anthropic import Claude
        return Claude(id=s.model_id, api_key=s.anthropic_api_key,
                      max_tokens=s.max_tokens, temperature=s.temperature)
    if s.llm_provider == "bedrock":
        from agno.models.aws import AwsBedrock
        return AwsBedrock(id=s.bedrock_model_id, region=s.aws_region)
    if s.llm_provider == "openai":
        from agno.models.openai import OpenAIChat
        return OpenAIChat(id=s.openai_model_id, api_key=s.openai_api_key,
                          temperature=s.temperature)
    raise ValueError(f"Unsupported provider: {s.llm_provider}")
