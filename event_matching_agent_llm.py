from __future__ import annotations
"""
Event Matching Agent — LLM Edition
====================================
Uses a foundational model (OpenAI GPT-4o or Anthropic Claude) to reason
about each customer's profile and find their best-matched event.

Setup
-----
1. Copy .env.example to .env and add your API key:
       cp .env.example .env
2. Install dependencies (already done if you followed the README):
       pip install openai anthropic python-dotenv

Usage
-----
  # Best match for every customer (prints to console)
  python event_matching_agent_llm.py

  # Specific customer
  python event_matching_agent_llm.py --customer "Samuel Sullivan"

  # Process only the first N customers
  python event_matching_agent_llm.py --limit 10

  # Export results to CSV
  python event_matching_agent_llm.py --limit 50 --export llm_matches.csv

  # Force a specific provider
  python event_matching_agent_llm.py --provider openai
  python event_matching_agent_llm.py --provider anthropic
"""
import os
import csv
import json
import time
import argparse
import textwrap
from datetime import date, datetime
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# LLM client abstraction
# ---------------------------------------------------------------------------

class LLMClient:
    """Thin wrapper that works with either OpenAI or Anthropic."""

    def __init__(self, provider: str = "auto"):
        self.provider = self._resolve_provider(provider)
        self.model    = self._resolve_model()
        self.client   = self._build_client()
        print(f"  ✅  Using provider : {self.provider}  |  model : {self.model}")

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
                raise EnvironmentError(
                    "OPENAI_API_KEY is not set.\n"
                    "  1. Copy .env.example to .env\n"
                    "  2. Add your key: OPENAI_API_KEY=sk-...\n"
                    "  Get a key at: https://platform.openai.com/api-keys"
                )
            from openai import OpenAI
            return OpenAI(api_key=key)
        else:
            key = os.getenv("ANTHROPIC_API_KEY")
            if not key:
                raise EnvironmentError(
                    "ANTHROPIC_API_KEY is not set.\n"
                    "  1. Copy .env.example to .env\n"
                    "  2. Add your key: ANTHROPIC_API_KEY=sk-ant-...\n"
                    "  Get a key at: https://console.anthropic.com/settings/keys"
                )
            import anthropic
            return anthropic.Anthropic(api_key=key)

    def chat(self, system: str, user: str) -> str:
        """Send a system + user message and return the text response."""
        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model=self.model,
                temperature=0.3,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user",   "content": user},
                ],
            )
            return response.choices[0].message.content.strip()
        else:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                temperature=0.3,
                system=system,
                messages=[{"role": "user", "content": user}],
            )
            return response.content[0].text.strip()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_csv(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def calculate_age(birthday_str: str) -> int:
    bday = datetime.strptime(birthday_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - bday.year - ((today.month, today.day) < (bday.month, bday.day))


def format_customer(c: dict) -> str:
    age = calculate_age(c["birthday"])
    return (
        f"Name: {c['name']}\n"
        f"Age: {age}\n"
        f"Gender: {c['gender']}\n"
        f"Location: {c['city']}, {c['state']}\n"
        f"Hobbies: {c['hobbies']}\n"
        f"Personality: {c['personalities']}\n"
        f"Marital Status: {c['marital_status']}"
    )


def format_events_catalog(events: list[dict]) -> str:
    """Compact event list the LLM can reason over."""
    lines = []
    for e in events:
        lines.append(
            f"[{e['event_id']}] {e['event_name']} | Type: {e['event_type']} | "
            f"Date: {e['date']} | Location: {e['city']}, {e['state']} | "
            f"Venue: {e['venue']} | Capacity: {e['capacity']}"
        )
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# System prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = textwrap.dedent("""
    You are an intelligent event recommendation agent.

    Your job is to read a customer's profile and a catalog of events, then
    identify the SINGLE best-matched event for that customer.

    Matching criteria (consider all of them):
    1. Location proximity  — prefer events in the same city, then same state.
    2. Hobby alignment     — match the customer's hobbies to the event type.
    3. Personality fit     — match personality traits to the social nature of the event.
    4. Age appropriateness — consider whether the event suits the customer's age.
    5. Date relevance      — prefer upcoming or recent events over very old ones.

    You MUST respond with valid JSON only — no markdown, no extra text.
    The JSON must follow this exact schema:
    {
      "event_id": "<event ID from the catalog>",
      "event_name": "<full event name>",
      "event_type": "<event type>",
      "event_date": "<YYYY-MM-DD>",
      "venue": "<venue name>",
      "city": "<city>",
      "state": "<state>",
      "match_score": <integer 0-100>,
      "match_reasons": {
        "location":    "<explain how the location matches or doesn't>",
        "hobbies":     "<which specific hobbies align with this event and why>",
        "personality": "<which personality traits make this event a good fit>",
        "age":         "<why this event is appropriate for the customer's age>",
        "overall":     "<one sentence tying it all together>"
      },
      "top_reasons": [
        "<most compelling reason — be specific, reference the customer's actual data>",
        "<second reason>",
        "<third reason>"
      ],
      "summary": "<2-3 sentence personalised explanation of why this event is the best match for this specific customer>"
    }
""").strip()


# ---------------------------------------------------------------------------
# Core matching function
# ---------------------------------------------------------------------------

def match_customer_to_event(
    llm: LLMClient,
    customer: dict,
    events: list,
    retries: int = 2,
) -> Optional[dict]:
    """Ask the LLM to pick the best event for a customer. Returns parsed JSON."""

    user_prompt = (
        f"CUSTOMER PROFILE:\n{format_customer(customer)}\n\n"
        f"EVENT CATALOG:\n{format_events_catalog(events)}\n\n"
        "Based on the customer profile above, select the single best-matched event "
        "from the catalog. Return your answer as JSON only."
    )

    for attempt in range(retries + 1):
        try:
            raw = llm.chat(SYSTEM_PROMPT, user_prompt)
            # Strip any accidental markdown fences
            raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
            result = json.loads(raw)
            result["customer_name"]  = customer["name"]
            result["customer_city"]  = customer["city"]
            result["customer_state"] = customer["state"]
            result["customer_age"]   = calculate_age(customer["birthday"])
            result["customer_hobbies"]      = customer["hobbies"]
            result["customer_personalities"] = customer["personalities"]
            return result
        except json.JSONDecodeError as e:
            if attempt < retries:
                time.sleep(1)
            else:
                print(f"    ⚠️  JSON parse error for {customer['name']}: {e}")
                return None
        except Exception as e:
            if attempt < retries:
                time.sleep(2)
            else:
                print(f"    ⚠️  LLM error for {customer['name']}: {e}")
                return None


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_match(match: dict):
    score = match.get("match_score", "?")
    reasons = match.get("match_reasons", {})
    top     = match.get("top_reasons", [])
    summary = match.get("summary", "")

    print(f"\n{'═'*68}")
    print(f"  👤  CUSTOMER")
    print(f"  {'─'*60}")
    print(f"  Name       : {match['customer_name']}  (age {match['customer_age']})")
    print(f"  Location   : {match['customer_city']}, {match['customer_state']}")
    print(f"  Hobbies    : {match['customer_hobbies']}")
    print(f"  Personality: {match['customer_personalities']}")

    print(f"\n  🎯  BEST MATCH  —  Score: {score}/100")
    print(f"  {'─'*60}")
    print(f"  Event      : {match['event_name']}  ({match['event_id']})")
    print(f"  Type       : {match['event_type']}")
    print(f"  Date       : {match['event_date']}")
    print(f"  Venue      : {match['venue']}")
    print(f"  Location   : {match['city']}, {match['state']}")

    print(f"\n  📋  MATCH REASONS")
    print(f"  {'─'*60}")
    if top:
        for i, reason in enumerate(top, 1):
            # Wrap long lines neatly
            wrapped = textwrap.fill(reason, width=58,
                                    initial_indent="     ",
                                    subsequent_indent="        ")
            print(f"  #{i} {wrapped.strip()}")
    else:
        print("     (no reasons returned)")

    if reasons:
        print(f"\n  🔍  DETAILED BREAKDOWN")
        print(f"  {'─'*60}")
        labels = {
            "location":    "📍 Location",
            "hobbies":     "🎨 Hobbies",
            "personality": "🧠 Personality",
            "age":         "🎂 Age",
            "overall":     "⭐ Overall",
        }
        for key, label in labels.items():
            val = reasons.get(key, "")
            if val:
                wrapped = textwrap.fill(val, width=54,
                                        subsequent_indent="              ")
                print(f"  {label:<16}: {wrapped}")

    print(f"\n  💬  SUMMARY")
    print(f"  {'─'*60}")
    wrapped_summary = textwrap.fill(summary, width=62,
                                    initial_indent="  ",
                                    subsequent_indent="  ")
    print(wrapped_summary)
    print(f"{'═'*68}")


def export_matches(matches: list[dict], path: str):
    if not matches:
        print("  No matches to export.")
        return
    fieldnames = [
        "customer_name", "customer_age", "customer_city", "customer_state",
        "customer_hobbies", "customer_personalities",
        "event_id", "event_name", "event_type", "event_date",
        "venue", "city", "state", "match_score",
        "reason_1", "reason_2", "reason_3",
        "reason_location", "reason_hobbies", "reason_personality",
        "reason_age", "reason_overall",
        "summary",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for m in matches:
            top     = m.get("top_reasons", [])
            details = m.get("match_reasons", {})
            row = dict(m)
            row["reason_1"]           = top[0] if len(top) > 0 else ""
            row["reason_2"]           = top[1] if len(top) > 1 else ""
            row["reason_3"]           = top[2] if len(top) > 2 else ""
            row["reason_location"]    = details.get("location", "")
            row["reason_hobbies"]     = details.get("hobbies", "")
            row["reason_personality"] = details.get("personality", "")
            row["reason_age"]         = details.get("age", "")
            row["reason_overall"]     = details.get("overall", "")
            writer.writerow(row)
    print(f"\n  📄 Exported {len(matches)} matches → {path}")


# ---------------------------------------------------------------------------
# Interactive search helpers
# ---------------------------------------------------------------------------

US_STATE_CODES = {
    "alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR",
    "california": "CA", "colorado": "CO", "connecticut": "CT", "delaware": "DE",
    "florida": "FL", "georgia": "GA", "hawaii": "HI", "idaho": "ID",
    "illinois": "IL", "indiana": "IN", "iowa": "IA", "kansas": "KS",
    "kentucky": "KY", "louisiana": "LA", "maine": "ME", "maryland": "MD",
    "massachusetts": "MA", "michigan": "MI", "minnesota": "MN", "mississippi": "MS",
    "missouri": "MO", "montana": "MT", "nebraska": "NE", "nevada": "NV",
    "new hampshire": "NH", "new jersey": "NJ", "new mexico": "NM", "new york": "NY",
    "north carolina": "NC", "north dakota": "ND", "ohio": "OH", "oklahoma": "OK",
    "oregon": "OR", "pennsylvania": "PA", "rhode island": "RI", "south carolina": "SC",
    "south dakota": "SD", "tennessee": "TN", "texas": "TX", "utah": "UT",
    "vermont": "VT", "virginia": "VA", "washington": "WA", "west virginia": "WV",
    "wisconsin": "WI", "wyoming": "WY",
}

def normalize_state(raw: str) -> Optional[str]:
    """Accept a 2-letter code or full state name, return uppercase 2-letter code."""
    s = raw.strip()
    if len(s) == 2:
        return s.upper()
    return US_STATE_CODES.get(s.lower())


def build_state_index(events: list[dict]) -> dict:
    """Return a dict mapping state code -> list of events in that state."""
    index: dict = {}
    for e in events:
        state = e["state"].upper()
        index.setdefault(state, []).append(e)
    return index


def search_customers(
    all_customers: list[dict],
    name: Optional[str] = None,
    state: Optional[str] = None,
    city: Optional[str] = None,
    hobby: Optional[str] = None,
) -> list[dict]:
    """Filter customers by any combination of criteria."""
    results = all_customers
    if name:
        results = [c for c in results if name.lower() in c["name"].lower()]
    if state:
        results = [c for c in results if c["state"].upper() == state.upper()]
    if city:
        results = [c for c in results if city.lower() in c["city"].lower()]
    if hobby:
        results = [c for c in results if hobby.lower() in c["hobbies"].lower()]
    return results


def prompt_input(label: str, default: str = "") -> str:
    """Print a styled prompt and return stripped input."""
    hint = f"  (default: {default})" if default else "  (press Enter to skip)"
    val = input(f"\n  {label}{hint}\n  ▶ ").strip()
    return val or default


def interactive_search(all_customers: list[dict], state_index: dict) -> tuple:
    """
    Walk the user through search criteria interactively.
    Returns (matched_customers, state_code, filtered_events).
    """
    print(f"\n{'─'*68}")
    print("  🔎  CUSTOMER SEARCH")
    print(f"{'─'*68}")
    print("  Enter one or more criteria to find customers.")
    print("  All fields are optional — press Enter to skip any.\n")

    name  = prompt_input("Customer name (full or partial)")
    state_raw = prompt_input("State (2-letter code or full name, e.g. CA or California)")
    city  = prompt_input("City")
    hobby = prompt_input("Hobby keyword (e.g. Yoga, Gaming, Cooking)")

    # Resolve state
    state_code = None
    if state_raw:
        state_code = normalize_state(state_raw)
        if not state_code:
            print(f"\n  ⚠️  Could not recognise state '{state_raw}'. Ignoring state filter.")

    # Find matching customers
    customers = search_customers(all_customers, name=name, state=state_code,
                                  city=city, hobby=hobby)

    if not customers:
        print("\n  ❌  No customers matched those criteria.")
        return [], None, []

    print(f"\n  ✅  Found {len(customers)} customer(s) matching your criteria.")

    # If no state given, ask which state to use for event filtering
    if not state_code:
        # Show the states present in the matched customers
        states_in_results = sorted({c["state"].upper() for c in customers})
        print(f"\n  Customers span these states: {', '.join(states_in_results)}")
        state_raw2 = prompt_input(
            "Which state should we filter events by?",
            default=states_in_results[0] if len(states_in_results) == 1 else ""
        )
        if state_raw2:
            state_code = normalize_state(state_raw2)
            if not state_code:
                print(f"  ⚠️  Could not recognise '{state_raw2}'. Will use each customer's own state.")

    # Filter events by state
    if state_code:
        filtered_events = state_index.get(state_code, [])
        print(f"\n  📍  Events in {state_code}: {len(filtered_events)} found.")
        if not filtered_events:
            print(f"  ⚠️  No events in {state_code}. Falling back to all events.")
            filtered_events = [e for events in state_index.values() for e in events]
    else:
        # Per-customer filtering — return all events; filtering happens per customer
        filtered_events = None   # sentinel: filter per customer at match time

    return customers, state_code, filtered_events


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="LLM-powered Event Matching Agent"
    )
    parser.add_argument("--customers", default="mock_customers.csv")
    parser.add_argument("--events",    default="mock_events.csv")
    parser.add_argument("--export",    type=str, default=None,
                        help="Export results to a CSV file")
    parser.add_argument("--provider",  type=str, default="auto",
                        choices=["auto", "openai", "anthropic"],
                        help="LLM provider to use (default: auto-detect from .env)")
    parser.add_argument("--delay",     type=float, default=0.5,
                        help="Seconds to wait between API calls (default: 0.5)")
    args = parser.parse_args()

    print("\n🤖  Event Matching Agent  (LLM Edition)")
    print(f"{'═'*68}")
    print(f"  Customers file : {args.customers}")
    print(f"  Events file    : {args.events}")

    # Init LLM
    llm = LLMClient(provider=args.provider)

    # Load data
    all_customers = load_csv(args.customers)
    all_events    = load_csv(args.events)
    state_index   = build_state_index(all_events)

    available_states = sorted(state_index.keys())
    print(f"\n  Loaded {len(all_customers):,} customers  |  "
          f"{len(all_events):,} events across {len(available_states)} states")
    print(f"  States with events: {', '.join(available_states)}")

    # ── Interactive search loop ──────────────────────────────────────────
    while True:
        customers, state_code, filtered_events = interactive_search(
            all_customers, state_index
        )

        if not customers:
            again = input("\n  Try a different search? (y/n): ").strip().lower()
            if again == "y":
                continue
            break

        # Confirm before calling the LLM
        print(f"\n{'─'*68}")
        print(f"  Ready to match {len(customers)} customer(s).")
        if filtered_events is not None:
            print(f"  Events pool    : {len(filtered_events)} events"
                  f"{f' in {state_code}' if state_code else ''}")
        else:
            print("  Events pool    : filtered per customer's own state")
        print(f"{'─'*68}")

        confirm = input("\n  Proceed with LLM matching? (y/n): ").strip().lower()
        if confirm != "y":
            again = input("  Try a different search? (y/n): ").strip().lower()
            if again == "y":
                continue
            break

        # ── Run matching ─────────────────────────────────────────────────
        matches = []
        print()
        for idx, customer in enumerate(customers, 1):
            # Per-customer state filtering when no global state was chosen
            if filtered_events is None:
                cust_state = customer["state"].upper()
                events_for_customer = state_index.get(cust_state, [])
                if not events_for_customer:
                    print(f"  [{idx}/{len(customers)}] {customer['name']} — "
                          f"no events in {cust_state}, skipping.")
                    continue
                pool_label = f"{len(events_for_customer)} events in {cust_state}"
            else:
                events_for_customer = filtered_events
                pool_label = f"{len(events_for_customer)} events"

            print(f"  [{idx}/{len(customers)}] {customer['name']} "
                  f"({customer['city']}, {customer['state']}) "
                  f"← {pool_label} ...",
                  end=" ", flush=True)

            match = match_customer_to_event(llm, customer, events_for_customer)
            if match:
                matches.append(match)
                print(f"→ {match['event_name']}  (score: {match.get('match_score','?')})")
            else:
                print("→ failed")

            if idx < len(customers):
                time.sleep(args.delay)

        # ── Print results ─────────────────────────────────────────────────
        print(f"\n\n{'━'*68}")
        print(f"  RESULTS  —  {len(matches)} match(es)")
        print(f"{'━'*68}")
        for match in matches:
            print_match(match)

        # ── Export ────────────────────────────────────────────────────────
        if args.export:
            export_matches(matches, args.export)
        else:
            save = input("\n  Export results to CSV? Enter filename (or press Enter to skip): ").strip()
            if save:
                export_matches(matches, save)

        # ── Loop ──────────────────────────────────────────────────────────
        again = input("\n  Run another search? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\n  👋  Done.\n")


if __name__ == "__main__":
    main()

