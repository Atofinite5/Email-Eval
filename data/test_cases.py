"""
test_cases.py
-------------
10 diverse scenarios used to evaluate the Email Generation Assistant.

Each case contains:
  - id:            scenario identifier
  - intent:        purpose of the email
  - key_facts:     3–5 concrete facts the output MUST include
  - tone:          formal | casual | urgent | empathetic
  - reference:     a human-written "gold" email used for comparison
"""

TEST_CASES = [
    {
        "id": 1,
        "intent": "Follow up with a prospect after a sales demo",
        "key_facts": [
            "Demo was held last Tuesday",
            "Prospect asked about bulk pricing",
            "Offering 12% discount for annual plans",
            "Proposing a 20-minute call this Friday",
        ],
        "tone": "formal",
        "reference": (
            "Subject: Following Up on Last Week's Demo\n"
            "Greeting: Dear Ms. Alvarez,\n"
            "Body:\n"
            "Thank you again for joining the demo last Tuesday. You raised a "
            "helpful question about bulk pricing, and I wanted to share that "
            "we can offer a 12% discount on annual plans for teams of your "
            "size.\n\n"
            "Would a 20-minute call this Friday work to walk through the "
            "numbers and answer any remaining questions?\n"
            "Closing:\n"
            "Best regards,\n"
            "Daniel Cruz"
        ),
    },
    {
        "id": 2,
        "intent": "Request a summer internship at a startup",
        "key_facts": [
            "Junior CS major at UT Austin",
            "Built a React + FastAPI portfolio app",
            "Available June through August",
            "Open to remote or hybrid",
        ],
        "tone": "formal",
        "reference": (
            "Subject: Summer Internship Inquiry — Computer Science, UT Austin\n"
            "Greeting: Dear Hiring Team,\n"
            "Body:\n"
            "I am a junior Computer Science student at UT Austin writing to ask "
            "whether your team is hiring summer interns. I recently built a "
            "portfolio application with React and FastAPI and am eager to "
            "contribute to production engineering work.\n\n"
            "I am available from June through August and open to either a "
            "remote or hybrid arrangement. I have attached my resume for your "
            "review.\n"
            "Closing:\n"
            "Thank you for your time,\n"
            "Jamie Chen"
        ),
    },
    {
        "id": 3,
        "intent": "File a complaint about a defective product",
        "key_facts": [
            "Purchased blender on March 2 — order #B7731",
            "Motor stopped working after 3 uses",
            "Warranty covers 12 months",
            "Requesting full refund or replacement",
        ],
        "tone": "formal",
        "reference": (
            "Subject: Defective Blender — Order #B7731\n"
            "Greeting: Dear Customer Support,\n"
            "Body:\n"
            "I am writing regarding order #B7731, placed on March 2. The "
            "blender's motor stopped working after only three uses, which is "
            "well within the 12-month warranty period.\n\n"
            "I would like to request either a full refund or a replacement "
            "unit at your earliest convenience. Please let me know what "
            "documentation you need.\n"
            "Closing:\n"
            "Sincerely,\n"
            "Ravi Kapoor"
        ),
    },
    {
        "id": 4,
        "intent": "Schedule a team meeting to review Q2 roadmap",
        "key_facts": [
            "Proposing Thursday 2pm PT",
            "60-minute block",
            "Please review the roadmap doc beforehand",
            "Meeting will be on Zoom",
        ],
        "tone": "casual",
        "reference": (
            "Subject: Q2 Roadmap Review — Thursday 2pm PT?\n"
            "Greeting: Hey team,\n"
            "Body:\n"
            "Let's get together to walk through the Q2 roadmap. I'm proposing "
            "Thursday at 2pm PT for 60 minutes on Zoom.\n\n"
            "Please take a quick pass through the roadmap doc before we meet "
            "so we can spend the time on decisions, not catch-up.\n"
            "Closing:\n"
            "Thanks,\n"
            "Morgan"
        ),
    },
    {
        "id": 5,
        "intent": "Apologize to a customer for a billing error",
        "key_facts": [
            "Customer was double-charged $89.99",
            "Refund already processed today",
            "Will appear in 3-5 business days",
            "Offering one month free as goodwill",
        ],
        "tone": "empathetic",
        "reference": (
            "Subject: Our Apologies for the Billing Error\n"
            "Greeting: Hi Laura,\n"
            "Body:\n"
            "I am really sorry about the double charge of $89.99 on your "
            "account. That should never have happened, and I understand how "
            "frustrating it must have been to see.\n\n"
            "The refund has already been processed today and should appear on "
            "your statement within 3–5 business days. As a small thank-you "
            "for your patience, we are also adding one month of service free "
            "to your account.\n"
            "Closing:\n"
            "Warm regards,\n"
            "Customer Care"
        ),
    },
    {
        "id": 6,
        "intent": "Escalate a production outage to the engineering team",
        "key_facts": [
            "Checkout API returning 500s since 10:42 UTC",
            "Error rate above 60%",
            "Revenue impact roughly $4k per hour",
            "Need an on-call engineer immediately",
        ],
        "tone": "urgent",
        "reference": (
            "Subject: URGENT: Checkout API Down — 60%+ Error Rate\n"
            "Greeting: Team,\n"
            "Body:\n"
            "Checkout API has been returning 500s since 10:42 UTC with error "
            "rate above 60%. Estimated revenue impact is about $4,000 per "
            "hour.\n\n"
            "We need an on-call engineer engaged immediately. Please confirm "
            "who is picking this up.\n"
            "Closing:\n"
            "Thanks,\n"
            "Incident Commander"
        ),
    },
    {
        "id": 7,
        "intent": "Thank a mentor after a career coaching session",
        "key_facts": [
            "Call was yesterday afternoon",
            "Helped me clarify a pivot into product management",
            "Applying to three PM roles this week",
            "Would love to keep you posted",
        ],
        "tone": "casual",
        "reference": (
            "Subject: Thank You for Yesterday's Chat\n"
            "Greeting: Hi Priya,\n"
            "Body:\n"
            "Just wanted to say a quick thank you for the call yesterday "
            "afternoon. Your questions really helped me clarify that I do "
            "want to pivot into product management.\n\n"
            "I'm planning to apply to three PM roles this week and would "
            "love to keep you posted on how it goes.\n"
            "Closing:\n"
            "Thanks again,\n"
            "Alex"
        ),
    },
    {
        "id": 8,
        "intent": "Decline a vendor proposal politely",
        "key_facts": [
            "Reviewed the proposal carefully",
            "Pricing is above our current budget",
            "May revisit in Q4",
            "Appreciate the time invested",
        ],
        "tone": "formal",
        "reference": (
            "Subject: Update on Your Proposal\n"
            "Greeting: Dear Mr. Tanaka,\n"
            "Body:\n"
            "Thank you for submitting your proposal. After reviewing it "
            "carefully, we have concluded that the pricing sits above our "
            "current budget and we will not be moving forward at this time.\n\n"
            "We genuinely appreciate the time you invested and may revisit "
            "this in Q4 should our budget situation change.\n"
            "Closing:\n"
            "Best regards,\n"
            "Procurement Team"
        ),
    },
    {
        "id": 9,
        "intent": "Remind attendees about tomorrow's webinar",
        "key_facts": [
            "Webinar is tomorrow at 11am ET",
            "Topic: scaling RAG systems in production",
            "Zoom link in the calendar invite",
            "Slides will be shared afterward",
        ],
        "tone": "casual",
        "reference": (
            "Subject: Reminder — Tomorrow's RAG Webinar, 11am ET\n"
            "Greeting: Hi all,\n"
            "Body:\n"
            "Quick reminder that tomorrow at 11am ET we're running our "
            "webinar on scaling RAG systems in production. The Zoom link is "
            "in the calendar invite.\n\n"
            "We'll share the slides afterward, so no need to furiously take "
            "notes.\n"
            "Closing:\n"
            "See you there,\n"
            "Events Team"
        ),
    },
    {
        "id": 10,
        "intent": "Ask HR to correct a payroll discrepancy",
        "key_facts": [
            "April paycheck short by $312",
            "Overtime hours not included",
            "Logged 8 extra hours on April 6 and 7",
            "Please correct in next pay cycle",
        ],
        "tone": "urgent",
        "reference": (
            "Subject: Payroll Discrepancy on April Paycheck — $312 Short\n"
            "Greeting: Hi HR,\n"
            "Body:\n"
            "My April paycheck came in $312 short. The missing amount "
            "corresponds to 8 overtime hours I logged on April 6 and 7, "
            "which were not included.\n\n"
            "Please correct this in the next pay cycle and confirm once it "
            "is adjusted.\n"
            "Closing:\n"
            "Thanks,\n"
            "Chris Patel"
        ),
    },
]
