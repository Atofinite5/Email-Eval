"""
metrics.py
----------
Three custom evaluation metrics for generated emails.

  1. Fact Inclusion Score  — did the email mention every key fact?
  2. Tone Accuracy Score   — does the prose match the requested register?
  3. Email Quality Score   — structure, grammar proxy, professionalism.

All metrics return a float in [0, 1]. Higher is better.
"""
from __future__ import annotations

import re
from typing import List, Dict


# ---------------------------------------------------------------------------
# Metric 1 — Fact Inclusion Score
# ---------------------------------------------------------------------------
# Logic: For each key fact we extract the "content tokens" (lowercased,
# alphanumeric, length >= 3, stop-words removed). A fact counts as included
# if at least 60% of its content tokens appear in the generated email.
# We also check for exact numeric and currency tokens (e.g. "$312",
# "#B7731", "April 6"), which must match verbatim if present in the fact.
#
# Formula:  score = (# facts matched) / (# total facts)
#
# Why it matters: An email that drops facts is functionally broken —
# recipients won't have what they need, even if the prose reads well.
# ---------------------------------------------------------------------------
_STOP = {
    "the", "a", "an", "is", "are", "was", "were", "of", "to", "for", "in",
    "on", "at", "and", "or", "with", "by", "be", "been", "will", "would",
    "this", "that", "it", "as", "our", "we", "you", "your", "my", "i",
}


def _tokens(text: str) -> List[str]:
    return [t for t in re.findall(r"[A-Za-z0-9]+", text.lower())
            if len(t) >= 3 and t not in _STOP]


def _hard_tokens(text: str) -> List[str]:
    """Currency, order numbers, times, dates — must appear verbatim."""
    return re.findall(
        r"(?:\$[\d,.]+|#[A-Za-z0-9]+|\d{1,2}:\d{2}|\d+%|\d+(?:am|pm|AM|PM))",
        text,
    )


def evaluate_fact_score(email: str, key_facts: List[str]) -> float:
    if not key_facts:
        return 1.0
    email_lc = email.lower()
    matched = 0
    for fact in key_facts:
        hard = _hard_tokens(fact)
        if hard and not all(h.lower() in email_lc for h in hard):
            continue  # missing a required verbatim token
        toks = _tokens(fact)
        if not toks:
            matched += 1
            continue
        hits = sum(1 for t in toks if t in email_lc)
        if hits / len(toks) >= 0.6:
            matched += 1
    return round(matched / len(key_facts), 3)


# ---------------------------------------------------------------------------
# Metric 2 — Tone Accuracy Score
# ---------------------------------------------------------------------------
# Logic: Rule-based lexicon scorer. Each tone has positive markers (words,
# phrases, punctuation patterns) and negative markers that should NOT appear.
# We normalize hits to [0, 1]:
#
#   raw      = min(positive_hits, 3) / 3
#   penalty  = 0.25 * min(negative_hits, 2)
#   score    = max(0, raw - penalty)
#
# Why it matters: Tone is often the single biggest reason an email "lands
# wrong" even when the content is correct. A measurable tone signal catches
# register mismatches (casual email where formal was requested, etc.).
# ---------------------------------------------------------------------------
_TONE_LEX: Dict[str, Dict[str, List[str]]] = {
    "formal": {
        "pos": ["dear ", "sincerely", "best regards", "kind regards",
                "i am writing", "please", "thank you", "i would"],
        "neg": ["hey ", "yo ", "gonna", "wanna", "lol", "haha"],
    },
    "casual": {
        "pos": ["hi ", "hey ", "thanks", "just wanted", "quick", "chat",
                "'ll", "'m", "'re"],
        "neg": ["sincerely", "to whom it may concern", "i am writing to"],
    },
    "urgent": {
        "pos": ["urgent", "immediately", "asap", "now", "impact", "action",
                "critical", "priority"],
        "neg": ["at your leisure", "whenever", "no rush"],
    },
    "empathetic": {
        "pos": ["sorry", "understand", "apologies", "appreciate", "hear you",
                "frustrat", "patience", "thank you for your"],
        "neg": ["as per", "per our records", "regrettably we must"],
    },
}


def evaluate_tone_score(email: str, tone: str) -> float:
    tone = tone.lower()
    lex = _TONE_LEX.get(tone)
    if not lex:
        return 0.5
    text = email.lower()
    pos = sum(1 for p in lex["pos"] if p in text)
    neg = sum(1 for n in lex["neg"] if n in text)
    raw = min(pos, 3) / 3.0
    penalty = 0.25 * min(neg, 2)
    return round(max(0.0, raw - penalty), 3)


# ---------------------------------------------------------------------------
# Metric 3 — Email Quality Score
# ---------------------------------------------------------------------------
# Logic: Composite of three subscores, each in [0, 1]:
#   structure:      presence of Subject / Greeting / Body / Closing (0.4)
#   fluency:        grammar/length proxy — sentence length variance and
#                   absence of obvious artifacts (0.3)
#   professionalism: no ALL-CAPS yelling outside "URGENT", no placeholder
#                   tokens, reasonable paragraphing (0.3)
#
# Formula:  quality = 0.4*structure + 0.3*fluency + 0.3*professionalism
#
# Why it matters: Captures the "would I send this?" gut-check that
# fact-inclusion and tone metrics miss. Structure alone filters a huge
# class of LLM failures (missing subject, no sign-off, wall-of-text).
# ---------------------------------------------------------------------------
_PLACEHOLDERS = ["lorem ipsum", "[name]", "[insert", "xxxx", "todo:"]


def _structure_score(email: str) -> float:
    hits = 0
    for marker in ("Subject:", "Greeting:", "Body:", "Closing:"):
        if marker.lower() in email.lower():
            hits += 1
    return hits / 4.0


def _fluency_score(email: str) -> float:
    sentences = [s.strip() for s in re.split(r"[.!?]\s", email) if s.strip()]
    if not sentences:
        return 0.0
    lengths = [len(s.split()) for s in sentences]
    avg = sum(lengths) / len(lengths)
    # Penalize if sentences are ultra-short (<4 words) or bloated (>35 words).
    if avg < 4 or avg > 35:
        base = 0.4
    else:
        base = 1.0
    # Small variance penalty — monotone, same-length sentences feel robotic.
    if len(lengths) > 1:
        spread = max(lengths) - min(lengths)
        if spread < 2:
            base -= 0.1
    return max(0.0, min(1.0, base))


def _professionalism_score(email: str) -> float:
    score = 1.0
    lowered = email.lower()
    for p in _PLACEHOLDERS:
        if p in lowered:
            score -= 0.4
    # Count ALL-CAPS words longer than 3 chars, ignoring allowed tokens.
    allowed = {"URGENT", "ASAP", "PT", "ET", "UTC", "HR", "API", "PM", "CS",
               "RAG", "UT"}
    caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", email) if w not in allowed]
    if len(caps) > 1:
        score -= 0.2 * min(len(caps), 3)
    if len(email.strip()) < 60:
        score -= 0.3
    return max(0.0, min(1.0, score))


def evaluate_quality_score(email: str) -> float:
    s = _structure_score(email)
    f = _fluency_score(email)
    p = _professionalism_score(email)
    return round(0.4 * s + 0.3 * f + 0.3 * p, 3)
