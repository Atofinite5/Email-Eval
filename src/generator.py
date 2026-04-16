"""
generator.py
------------
High-level email generation functions wired to the prompt templates.
"""
from __future__ import annotations

from typing import List

from .llm_client import generate
from .prompts import BASIC_PROMPT, ADVANCED_PROMPT


def _format_facts(facts: List[str]) -> str:
    return "\n".join(f"- {f}" for f in facts)


def generate_email(
    intent: str,
    key_facts: List[str],
    tone: str,
    strategy: str = "advanced",
) -> str:
    """
    Generate an email using either the basic or advanced prompt.

    Args:
        intent:    purpose of the email.
        key_facts: list of bullet-point facts to include.
        tone:      formal | casual | urgent | empathetic.
        strategy:  "basic" (Model A) or "advanced" (Model B).
    """
    template = ADVANCED_PROMPT if strategy == "advanced" else BASIC_PROMPT
    prompt = template.format(
        intent=intent,
        facts=_format_facts(key_facts),
        tone=tone,
    )
    return generate(prompt)
