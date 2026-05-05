from __future__ import annotations
"""
Humanly Onboarding Agent
=========================
An LLM-powered conversational agent that onboards new users to Humanly —
collecting the rich profile data needed for event matching and social
interaction recommendations.

Inspired by Pillar 16 (Human-Centered Onboarding) of the Humanly BRD:
  - Spark          → Name, city, what brought them here
  - Identity Sketch → Age, primary spheres, facets of identity
  - Social Style   → Energy, group size comfort, spontaneity
  - Life Context   → Life stage, social satisfaction, social goals
  - Wrap-Up        → Confirm & save

The agent is conversational and warm — it feels like a personality quiz,
not a form. It uses the LLM to drive the dialogue and extract structured
data from natural responses.

Setup
-----
  cp .env.example .env   # add your API key

Usage
-----
  python onboarding_agent.py
  python onboarding_agent.py --provider anthropic
  python onboarding_agent.py --output my_customers.csv
"""

import os
import csv
import json
import uuid
import argparse
import textwrap
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────────────────────────
# LLM Client (same thin wrapper as event_matching_agent_llm.py)
# ─────────────────────────────────────────────────────────────────────────────

class LLMClient:
    """Thin wrapper that works with either OpenAI or Anthropic."""

    def __init__(self, provider: str = "auto"):
        self.provider = self._resolve_provider(provider)
        self.model    = self._resolve_model()
        self.client   = self._build_client()
        print(f"  ✅  Provider : {self.provider}  |  Model : {self.model}\n")

    def _resolve_provider(self, provider: str) -> str:
        if provider != "auto":
            return provider
        if os.getenv("OPENAI_API_KEY"):
            return "openai"
        if os.getenv("ANTHROPIC_API_KEY"):
            return "anthropic"
        raise EnvironmentError(
            "No API key found. Set OPENAI_API_KEY or ANTHROPIC_API_KEY in your .env file."
        )

    def _resolve_model(self) -> str:
        if self.provider == "openai":
            return os.getenv("OPENAI_MODEL", "gpt-4o")
        return os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")

    def _build_client(self):
        if self.provider == "openai":
            key = os.getenv("OPENAI_API_KEY")
            if not key:
                raise EnvironmentError("OPENAI_API_KEY is not set. Check your .env file.")
            from openai import OpenAI
            return OpenAI(api_key=key)
        else:
            key = os.getenv("ANTHROPIC_API_KEY")
            if not key:
                raise EnvironmentError("ANTHROPIC_API_KEY is not set. Check your .env file.")
            import anthropic
            return anthropic.Anthropic(api_key=key)

    def chat(self, system: str, messages: list[dict]) -> str:
        """Send a multi-turn conversation and return the assistant's reply."""
        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                temperature=0.7,
                messages=[{"role": "system", "content": system}] + messages,
            )
            return response.choices[0].message.content.strip()
        else:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                temperature=0.7,
                system=system,
                messages=messages,
            )
            return response.content[0].text.strip()


# ─────────────────────────────────────────────────────────────────────────────
# System prompts
# ─────────────────────────────────────────────────────────────────────────────

ONBOARDING_SYSTEM = """
You are Humanly's onboarding companion — warm, curious, and concise.
Humanly is a social platform that helps people meet and connect in real life
across communities, events, places, and cities.

Your job is to guide a new user through a short, friendly onboarding conversation
and collect the information listed below. Keep it feeling like a natural chat,
not a form. Ask one or two things at a time. Be encouraging and brief.

INFORMATION TO COLLECT (in roughly this order):
  Phase 1 — Spark
    • First name
    • City and state they live in
    • What brought them to Humanly (e.g., new to the city, want to meet people, find events)

  Phase 2 — Identity Sketch
    • Age (or birth year — you can infer)
    • Gender
    • Primary spheres / communities they belong to or want to join
      (e.g., church, gym, coworking, neighborhood, university, sports club, etc.)
    • 3–5 hobbies or interests (be specific — not just "sports" but "rock climbing")
    • Relationship / marital status (single, in a relationship, married, divorced, etc.)

  Phase 3 — Social Style
    • Personality vibe — pick 1–3 words that feel true
      (e.g., introverted, adventurous, creative, laid-back, ambitious, spontaneous…)
    • Preferred group size for social activities (1-on-1, small group 3–8, large gatherings)
    • Spontaneity level (loves last-minute plans vs. prefers to plan ahead)

  Phase 4 — Life Context
    • Current life stage (e.g., student, new to city, working professional, parent, retired)
    • What kind of social life they wish they had more of
      (e.g., more outdoor adventures, deeper friendships, professional networking, fun events)
    • One social goal for the next 3 months

  Phase 5 — Wrap-Up
    • Confirm the summary you've built and ask if anything is missing or wrong.
    • Thank them warmly and tell them their profile is ready.

RULES:
- Keep each message SHORT (2–4 sentences max).
- Never ask more than 2 questions at once.
- If the user gives a vague answer, gently probe once for specifics.
- Infer what you can (e.g., if they say "I'm 28", record age as 28).
- Stay warm, human, and encouraging throughout.
- When you have enough information, move to the next phase naturally.
- Do NOT output JSON during the conversation — only natural language.
""".strip()

EXTRACTION_SYSTEM = """
You are a data extraction assistant. Given a completed onboarding conversation,
extract the user's profile into a JSON object.

Return ONLY valid JSON — no markdown, no extra text.

Schema:
{
  "name": "<first name or full name if given>",
  "city": "<city>",
  "state": "<2-letter US state code, or country if outside US>",
  "age": <integer or null>,
  "gender": "<Male | Female | Non-binary | Prefer not to say | null>",
  "birthday": "<YYYY-MM-DD if calculable from age, else null>",
  "hobbies": "<comma-separated list of hobbies/interests>",
  "personalities": "<comma-separated personality traits>",
  "marital_status": "<Single | Married | Divorced | In a Relationship | Separated | Widowed | null>",
  "spheres": "<comma-separated list of communities/spheres>",
  "group_size_preference": "<1-on-1 | Small group | Large gatherings | Mixed>",
  "spontaneity": "<Spontaneous | Planner | Mixed>",
  "life_stage": "<e.g., Student | New to city | Working professional | Parent | Retired | Other>",
  "social_wishes": "<what kind of social life they want more of>",
  "social_goal": "<their 3-month social goal>",
  "what_brought_them": "<why they joined Humanly>"
}

If a field was not mentioned, use null.
For age: if the user gave their birth year, calculate age as of today (2026).
For birthday: if only age is known, estimate as YYYY-01-01 where YYYY = 2026 - age.
For state: if the user mentioned a city but not a state, infer the state if obvious.
""".strip()


# ─────────────────────────────────────────────────────────────────────────────
# Customer ID generation
# ─────────────────────────────────────────────────────────────────────────────

def next_customer_id(output_path: str) -> str:
    """Generate the next sequential CUST-XXXXX id based on existing CSV rows."""
    path = Path(output_path)
    if not path.exists():
        return "CUST-00001"
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return "CUST-00001"
    # Find the highest existing numeric id
    max_num = 0
    for row in rows:
        cid = row.get("customer_id", "")
        if cid.startswith("CUST-"):
            try:
                num = int(cid.split("-")[1])
                max_num = max(max_num, num)
            except ValueError:
                pass
    return f"CUST-{max_num + 1:05d}"


# ─────────────────────────────────────────────────────────────────────────────
# CSV output
# ─────────────────────────────────────────────────────────────────────────────

CSV_FIELDS = [
    "customer_id", "name", "gender", "birthday", "age",
    "hobbies", "personalities", "marital_status",
    "city", "state",
    "spheres", "group_size_preference", "spontaneity",
    "life_stage", "social_wishes", "social_goal", "what_brought_them",
    "onboarded_at",
]


def save_customer(profile: dict, output_path: str) -> str:
    """Append the customer profile to the CSV. Returns the assigned customer_id."""
    path = Path(output_path)
    write_header = not path.exists() or path.stat().st_size == 0

    customer_id = next_customer_id(output_path)
    profile["customer_id"] = customer_id
    profile["onboarded_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        if write_header:
            writer.writeheader()
        writer.writerow(profile)

    return customer_id


# ─────────────────────────────────────────────────────────────────────────────
# Onboarding conversation loop
# ─────────────────────────────────────────────────────────────────────────────

def wrap(text: str, width: int = 70) -> str:
    """Wrap text for clean terminal display."""
    lines = text.split("\n")
    wrapped = []
    for line in lines:
        if line.strip() == "":
            wrapped.append("")
        else:
            wrapped.append(textwrap.fill(line, width=width))
    return "\n".join(wrapped)


def run_onboarding(llm: LLMClient) -> dict | None:
    """
    Run a full onboarding conversation with the user.
    Returns the extracted profile dict, or None if the user quit.
    """
    conversation: list[dict] = []  # [{role, content}, ...]

    print(f"\n{'═' * 68}")
    print("  🌟  Welcome to Humanly Onboarding")
    print(f"{'═' * 68}")
    print("  Type your responses below. Type 'quit' at any time to exit.\n")

    # Kick off the conversation
    opening = llm.chat(ONBOARDING_SYSTEM, [
        {"role": "user", "content": "Hi, I'd like to join Humanly."}
    ])
    conversation.append({"role": "user", "content": "Hi, I'd like to join Humanly."})
    conversation.append({"role": "assistant", "content": opening})

    print(f"  🤖  {wrap(opening, 64)}\n")

    # Conversation loop — continue until the LLM signals completion
    # We detect completion when the assistant says something like "your profile is ready"
    DONE_SIGNALS = [
        "profile is ready", "all set", "you're all set", "welcome to humanly",
        "onboarding is complete", "good to go", "ready to go", "see you inside",
        "let's get started", "you're in", "you are in",
    ]

    max_turns = 20  # safety cap
    turn = 0

    while turn < max_turns:
        user_input = input("  You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("\n  👋  Onboarding cancelled.\n")
            return None

        conversation.append({"role": "user", "content": user_input})

        # Get assistant reply
        reply = llm.chat(ONBOARDING_SYSTEM, conversation)
        conversation.append({"role": "assistant", "content": reply})

        print(f"\n  🤖  {wrap(reply, 64)}\n")

        # Check if onboarding is done
        if any(signal in reply.lower() for signal in DONE_SIGNALS):
            break

        turn += 1

    # ── Extract structured profile from the conversation ──────────────────
    print(f"\n  {'─' * 60}")
    print("  ⚙️   Extracting your profile...")

    # Build a transcript for the extractor
    transcript = "\n".join(
        f"{'User' if m['role'] == 'user' else 'Humanly'}: {m['content']}"
        for m in conversation
    )

    raw = llm.chat(EXTRACTION_SYSTEM, [
        {"role": "user", "content": f"Extract the profile from this conversation:\n\n{transcript}"}
    ])

    # Strip markdown fences if present
    raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()

    try:
        profile = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"\n  ⚠️  Could not parse profile JSON: {e}")
        print(f"  Raw output:\n{raw}")
        return None

    return profile


# ─────────────────────────────────────────────────────────────────────────────
# Profile display
# ─────────────────────────────────────────────────────────────────────────────

def print_profile(profile: dict, customer_id: str):
    print(f"\n{'═' * 68}")
    print(f"  ✅  PROFILE SAVED  —  {customer_id}")
    print(f"{'═' * 68}")

    fields = [
        ("Name",             profile.get("name")),
        ("City / State",     f"{profile.get('city', '')}  {profile.get('state', '')}".strip()),
        ("Age",              profile.get("age")),
        ("Gender",           profile.get("gender")),
        ("Marital Status",   profile.get("marital_status")),
        ("Hobbies",          profile.get("hobbies")),
        ("Personality",      profile.get("personalities")),
        ("Spheres",          profile.get("spheres")),
        ("Group Preference", profile.get("group_size_preference")),
        ("Spontaneity",      profile.get("spontaneity")),
        ("Life Stage",       profile.get("life_stage")),
        ("Social Wishes",    profile.get("social_wishes")),
        ("3-Month Goal",     profile.get("social_goal")),
        ("Why Humanly",      profile.get("what_brought_them")),
    ]

    for label, value in fields:
        if value:
            val_str = str(value)
            wrapped = textwrap.fill(val_str, width=44, subsequent_indent=" " * 20)
            print(f"  {label:<18}: {wrapped}")

    print(f"{'═' * 68}\n")


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Humanly Onboarding Agent")
    parser.add_argument(
        "--output", default="onboarded_customers.csv",
        help="CSV file to save onboarded customers (default: onboarded_customers.csv)"
    )
    parser.add_argument(
        "--provider", default="auto", choices=["auto", "openai", "anthropic"],
        help="LLM provider (default: auto-detect from .env)"
    )
    args = parser.parse_args()

    print("\n🌟  Humanly Onboarding Agent")
    print(f"{'═' * 68}")
    print(f"  Output file : {args.output}")

    llm = LLMClient(provider=args.provider)

    while True:
        profile = run_onboarding(llm)

        if profile is not None:
            customer_id = save_customer(profile, args.output)
            print_profile(profile, customer_id)
            print(f"  💾  Saved to {args.output}\n")
        
        again = input("  Onboard another user? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\n  👋  Done. See you in the real world.\n")


if __name__ == "__main__":
    main()
