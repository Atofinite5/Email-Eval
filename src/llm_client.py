"""
llm_client.py
-------------
Thin abstraction over an LLM provider. Uses the OpenAI SDK if available and
an API key is set, otherwise falls back to a deterministic mock so the
evaluation pipeline can be run end-to-end offline (useful for CI and demos).
"""
from __future__ import annotations

import os
import re
from typing import Optional

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv is optional


def _mock_generate(prompt: str, tone: str = "formal") -> str:
    """
    Deterministic mock that produces a well-structured email by reading the
    intent, key_facts, and tone out of the prompt. Good enough to exercise
    the evaluation harness without a real API key.
    """
    intent = _extract(prompt, r"Intent:\s*(.+)") or "Follow up"
    tone = _extract(prompt, r"Tone:\s*(\w+)") or tone
    facts_block = _extract(prompt, r"Key Facts:\s*\n((?:-[^\n]*\n?)+)") or ""
    facts = [f.strip("- ").strip() for f in facts_block.splitlines() if f.strip()]

    # Detect if this is the advanced prompt (has examples) — mock produces
    # a richer, more structured output in that case.
    advanced = "### OUTPUT FORMAT" in prompt

    greeting = {
        "formal": "Dear Team,",
        "casual": "Hi there,",
        "urgent": "Team,",
        "empathetic": "Hi there,",
    }.get(tone, "Hello,")

    closing = {
        "formal": "Best regards,",
        "casual": "Thanks,",
        "urgent": "Thanks,",
        "empathetic": "Warm regards,",
    }.get(tone, "Best,")

    subject = f"{intent.strip().rstrip('.').capitalize()}"
    if tone == "urgent":
        subject = "URGENT: " + subject

    if advanced:
        bullets = " ".join(f"{f}." for f in facts)
        body = (
            f"I wanted to reach out regarding {intent.lower()}. {bullets}\n\n"
            "Please let me know how you would like to proceed or if you need "
            "any additional detail from my side."
        )
    else:
        # Basic prompt — produce a sloppier, less structured email that often
        # drops facts and skips headers.
        body = f"Hi, regarding {intent.lower()}. " + " ".join(facts[:2]) + "."
        return body  # intentionally no Subject/Greeting/Closing scaffolding

    return (
        f"Subject: {subject}\n"
        f"Greeting: {greeting}\n"
        f"Body:\n{body}\n"
        f"Closing:\n{closing}\nSender"
    )


def _extract(text: str, pattern: str) -> Optional[str]:
    # Use the LAST match so that few-shot example blocks don't shadow the
    # real task block at the end of an advanced prompt.
    matches = list(re.finditer(pattern, text))
    return matches[-1].group(1).strip() if matches else None


def generate(prompt: str, model: Optional[str] = None, temperature: float = 0.4) -> str:
    """
    Generate text from an LLM. Prefers Groq (OpenAI-compatible), falls back to
    OpenAI, then to a deterministic mock if neither key / SDK is available.
    """
    groq_key = os.getenv("GROQ_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if not groq_key and not openai_key:
        return _mock_generate(prompt)

    try:
        from openai import OpenAI  # type: ignore
    except ImportError:
        return _mock_generate(prompt)

    if groq_key:
        client = OpenAI(api_key=groq_key, base_url="https://api.groq.com/openai/v1")
        model = model or "llama-3.3-70b-versatile"
    else:
        client = OpenAI(api_key=openai_key)
        model = model or "gpt-4o-mini"

    resp = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content or ""
