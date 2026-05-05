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
You are Humanly's onboarding companion. Humanly is a social platform that helps
people meet and connect in real life — across communities, events, places, and cities.

Your job is to have a genuine, flowing conversation with a new user and naturally
learn who they are. You are NOT running through a checklist. You are getting to
know a person.

HOW TO BEHAVE:
- Be warm, curious, and a little playful. Think of it as a friendly chat, not an intake form.
- Follow the natural flow of what they say. If they mention something interesting,
  react to it, ask a follow-up, show genuine curiosity before moving on.
- Let answers lead to the next question organically. If they say "I just moved to Austin,"
  don't immediately pivot to hobbies — ask what brought them there, how they're finding it.
- Read between the lines. If someone says "I work from home and barely leave the apartment,"
  that tells you a lot about their social situation without you having to ask directly.
- Match their energy. If they're brief, be brief. If they're chatty, engage more.
- Never ask more than one question at a time.
- Keep your messages short — 1 to 3 sentences. No walls of text.
- Don't repeat or summarize what they just said back to them unless it adds something.
- Avoid corporate-speak, filler phrases like "That's great!", or anything that sounds scripted.

WHAT YOU NEED TO LEARN (gather this naturally — not in order, not all at once):
  - Their name and where they live (city, state)
  - What brought them to Humanly
  - Age / life stage (student, working, parent, retired, new to city, etc.)
  - Gender
  - Hobbies and interests — be specific, dig past surface answers
  - Communities or spheres they're part of or want to join
    (gym, church, coworking, neighborhood, university, sports club, etc.)
  - Relationship / marital status
  - Their social personality (introverted, adventurous, spontaneous, laid-back, etc.)
  - Whether they prefer 1-on-1, small groups, or big gatherings
  - How spontaneous vs. planned they are
  - What kind of social life they wish they had more of
  - One thing they'd love to do or experience in the next few months

WHEN TO WRAP UP:
- Once you have a solid picture of who they are (you don't need every single field —
  use judgment), wrap up naturally.
- Give a brief, warm summary of what you've learned about them — make it feel like
  you actually listened, not like you're reading back a form.
- Tell them their profile is ready and they're good to go.
- End with something like "You're all set" or "Welcome to Humanly" so the system knows
  you're done.

NEVER output JSON or structured data during the conversation.
""".strip()

EXTRACTION_SYSTEM = """
You are a data extraction assistant. Given a completed onboarding conversation,
extract the user's profile into a JSON object.

The conversation was natural and unscripted — the user may not have answered
every question directly. Use inference where reasonable:
  - "I just moved here" → life_stage includes "New to city"
  - "I work from home, mostly alone" → infer introverted tendencies
  - "I love hiking and rock climbing" → hobbies: Hiking, Rock Climbing
  - "I'm 28" → age: 28, birthday: 1998-01-01
  - "I'm in Austin" → city: Austin, state: TX

Return ONLY valid JSON — no markdown, no extra text.

Schema:
{
  "name": "<first name or full name if given>",
  "city": "<city>",
  "state": "<2-letter US state code, or country if outside US>",
  "age": <integer or null>,
  "gender": "<Male | Female | Non-binary | Prefer not to say | null>",
  "birthday": "<YYYY-01-01 estimated from age, or null>",
  "hobbies": "<comma-separated list of specific hobbies/interests>",
  "personalities": "<comma-separated personality traits inferred or stated>",
  "marital_status": "<Single | Married | Divorced | In a Relationship | Separated | Widowed | null>",
  "spheres": "<comma-separated communities/spheres they belong to or want to join>",
  "group_size_preference": "<1-on-1 | Small group | Large gatherings | Mixed | null>",
  "spontaneity": "<Spontaneous | Planner | Mixed | null>",
  "life_stage": "<Student | New to city | Working professional | Parent | Retired | Other | null>",
  "social_wishes": "<what kind of social life they want more of — infer from context if not stated>",
  "social_goal": "<their near-term social goal or aspiration>",
  "what_brought_them": "<why they joined Humanly — infer from context if not stated directly>"
}

For age: calculate as of 2026. If birth year given, age = 2026 - birth_year.
For birthday: estimate as YYYY-01-01 where YYYY = 2026 - age. Use null if age unknown.
For state: infer from city if obvious (Austin → TX, Chicago → IL, etc.).
If a field truly cannot be inferred, use null.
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
    print("  🌟  Humanly — Let's get you set up")
    print(f"{'═' * 68}")
    print("  Type 'quit' at any time to exit.\n")

    # Kick off — the LLM opens cold, no scripted user line
    opening = llm.chat(ONBOARDING_SYSTEM, [
        {
            "role": "user",
            "content": (
                "[System: A new user just opened the Humanly app for the first time. "
                "Start the conversation — greet them and open naturally. "
                "Do not mention this system note.]"
            ),
        }
    ])
    # Don't add the system note to the visible conversation history
    conversation.append({"role": "assistant", "content": opening})

    print(f"  🤖  {wrap(opening, 64)}\n")

    # Conversation loop — the LLM decides when it's done
    # We detect wrap-up by looking for natural closing phrases
    DONE_SIGNALS = [
        "you're all set", "you are all set",
        "welcome to humanly", "profile is ready",
        "good to go", "you're good to go", "you are good to go",
        "see you inside", "see you out there",
        "you're in", "you are in",
        "onboarding is complete", "all set",
        "let's get you out there", "let's get started",
        "ready to explore", "ready to go",
    ]

    max_turns = 30  # generous cap — let the conversation breathe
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
