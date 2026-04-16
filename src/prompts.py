"""
prompts.py
----------
Prompt templates for the Email Generation Assistant.

Two strategies are defined:
  - BASIC_PROMPT:    A naive, instruction-only prompt (Model A).
  - ADVANCED_PROMPT: A role-based, few-shot, structured prompt (Model B).

Why the advanced prompt works
=============================
1. Role priming ("You are a professional email writer...") primes the model's
   distribution toward polished business writing and away from casual chat.
2. Few-shot examples give the model concrete I/O pairs, which strongly
   constrains format, length, and tone far better than abstract rules.
3. Structured output constraints (Subject / Greeting / Body / Closing) make
   downstream parsing and evaluation deterministic.
4. Explicit tone and fact-inclusion rules act as hard constraints that the
   model can check against while decoding, reducing omissions.
5. A hidden "think step-by-step before writing" instruction nudges
   chain-of-thought without leaking it into the final email.
"""

# ---------------------------------------------------------------------------
# MODEL A — Basic prompt (baseline)
# ---------------------------------------------------------------------------
BASIC_PROMPT = """Write an email.

Intent: {intent}
Key Facts:
{facts}
Tone: {tone}
"""


# ---------------------------------------------------------------------------
# MODEL B — Advanced prompt (role + few-shot + structure + constraints)
# ---------------------------------------------------------------------------
ADVANCED_PROMPT = """You are a professional email writer with 15 years of
experience drafting business correspondence. You write clearly, respect the
reader's time, and adapt tone precisely to the requested register.

Before writing, silently think through:
  (a) the reader's likely state of mind,
  (b) how to weave every key fact in naturally, and
  (c) word choices that match the requested tone.
Do NOT reveal this reasoning in the output.

### OUTPUT FORMAT (strict)
Subject: <one concise line, under 70 chars>
Greeting: <e.g. "Hi Sarah," or "Dear Mr. Patel,">
Body:
<2–4 short paragraphs. Every key fact MUST appear. Match the tone exactly.>
Closing:
<sign-off line, e.g. "Best regards,">
<Sender name or role>

### TONE GUIDE
- formal:     polished, third-person-safe, no contractions, courteous.
- casual:    warm, contractions OK, first-name basis, light phrasing.
- urgent:    direct, action-oriented, short sentences, clear deadline.
- empathetic: acknowledges feelings first, soft language, reassuring.

### EXAMPLES

--- Example 1 ---
Intent: Follow up on an unpaid invoice
Key Facts:
- Invoice #4412 for $3,200
- Due date was March 20
- Payment is now 10 days late
- Offer to set up a payment plan
Tone: formal

Subject: Follow-Up on Overdue Invoice #4412
Greeting: Dear Mr. Reynolds,
Body:
I hope this message finds you well. I am writing to follow up on Invoice
#4412 in the amount of $3,200, which was due on March 20 and is now ten days
past its payment date.

If there are circumstances affecting timely payment, we would be glad to
discuss a structured payment plan that works for your team. Please let me
know how you would like to proceed.
Closing:
Best regards,
Accounts Receivable

--- Example 2 ---
Intent: Ask a professor for an internship recommendation
Key Facts:
- Applying to Google STEP internship
- Took Prof. Khan's Algorithms class, got an A
- Deadline to submit letter is April 30
- Will share resume and transcript
Tone: formal

Subject: Recommendation Letter Request — Google STEP Internship
Greeting: Dear Professor Khan,
Body:
I hope you are doing well. I am applying to the Google STEP internship and
was wondering if you would be willing to write me a letter of recommendation.
I took your Algorithms course last semester and earned an A, and your
feedback shaped how I approach technical problems.

The letter would need to be submitted by April 30. I would be happy to send
over my resume and transcript to make the process easier for you.
Closing:
Thank you for considering my request,
Priya Shah

--- Example 3 ---
Intent: Apologize to a client for a shipping delay
Key Facts:
- Order #A8821 delayed by 4 days
- Caused by a warehouse power outage
- Offering 15% refund as goodwill
- New delivery date: April 18
Tone: empathetic

Subject: Our Apologies for the Delay on Order #A8821
Greeting: Hi Marcus,
Body:
I am really sorry for the frustration the delay on Order #A8821 has caused.
A power outage at our warehouse set things back by four days, and I know
that does not make the wait any easier for you.

To make things right, we are issuing a 15% refund on this order, and your
package is now scheduled to arrive by April 18. Please reach out directly
if there is anything else I can do.
Closing:
Warm regards,
Customer Care

### YOUR TASK
Intent: {intent}
Key Facts:
{facts}
Tone: {tone}

Write the email now, strictly following the OUTPUT FORMAT above.
"""
