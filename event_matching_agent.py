"""
Event Matching Agent
====================
Maps events to customers using a multi-factor scoring model:
  1. Location match   – same city > same state > anywhere
  2. Hobby affinity   – customer hobbies aligned to event type
  3. Personality fit  – personality traits aligned to event type
  4. Age suitability  – some events skew younger/older

Usage
-----
  # Top-5 event recommendations for every customer (default)
  python event_matching_agent.py

  # Recommendations for a specific customer
  python event_matching_agent.py --customer "Samuel Sullivan"

  # Top-N recommendations
  python event_matching_agent.py --top 10

  # Find best-matched customers for a specific event
  python event_matching_agent.py --event EVT-00042 --top 20

  # Export all matches to CSV
  python event_matching_agent.py --export matches.csv --top 5
"""

import csv
import argparse
from datetime import date, datetime
from collections import defaultdict

# ---------------------------------------------------------------------------
# Affinity maps
# ---------------------------------------------------------------------------

# hobby -> list of event types it aligns with
HOBBY_EVENT_AFFINITY: dict[str, list[str]] = {
    "Reading":          ["Book Club", "Open Mic Night", "Language Exchange"],
    "Hiking":           ["Hiking Trip", "5K Run", "Scavenger Hunt", "Photography Walk"],
    "Photography":      ["Photography Walk", "Art Exhibition", "Cultural Festival"],
    "Cooking":          ["Cooking Class", "Food Festival", "Farmers Market", "Farmers Brunch", "Wine Tasting"],
    "Traveling":        ["Cultural Festival", "Street Fair", "Ghost Tour", "Sunset Cruise"],
    "Gaming":           ["Game Night", "Board Game Cafe", "Escape Room", "Hackathon", "Trivia Night"],
    "Painting":         ["Painting Class", "Art Exhibition", "Craft Fair"],
    "Cycling":          ["Cycling Tour", "Marathon", "5K Run", "Fitness Bootcamp"],
    "Yoga":             ["Yoga Class", "Meditation Session", "Fitness Bootcamp"],
    "Running":          ["Marathon", "5K Run", "Fitness Bootcamp"],
    "Swimming":         ["Marathon", "5K Run"],
    "Dancing":          ["Dance Class", "Concert", "Karaoke Night", "Open Mic Night"],
    "Gardening":        ["Farmers Market", "Farmers Brunch", "Picnic in the Park"],
    "Music":            ["Concert", "Jazz Night", "Open Mic Night", "Karaoke Night", "Music Festival"],
    "Writing":          ["Book Club", "Open Mic Night", "Language Exchange"],
    "Fishing":          ["Sunset Cruise", "Hiking Trip"],
    "Rock Climbing":    ["Hiking Trip", "Fitness Bootcamp", "5K Run"],
    "Knitting":         ["Craft Fair", "Book Club"],
    "Woodworking":      ["Craft Fair", "Flea Market"],
    "Volunteering":     ["Volunteer Day", "Charity Gala", "Cultural Festival"],
    "Meditation":       ["Meditation Session", "Yoga Class"],
    "Birdwatching":     ["Hiking Trip", "Photography Walk", "Picnic in the Park"],
    "Pottery":          ["Pottery Workshop", "Craft Fair", "Art Exhibition"],
    "Surfing":          ["5K Run", "Fitness Bootcamp", "Sunset Cruise"],
    "Skiing":           ["Hiking Trip", "Fitness Bootcamp"],
    "Tennis":           ["Fitness Bootcamp", "5K Run"],
    "Basketball":       ["Sports Watch Party", "Fitness Bootcamp"],
    "Soccer":           ["Sports Watch Party", "5K Run", "Fitness Bootcamp"],
    "Golf":             ["Charity Gala", "Networking Event"],
    "Archery":          ["Scavenger Hunt", "Hiking Trip"],
    "Martial Arts":     ["Fitness Bootcamp", "5K Run"],
    "Astronomy":        ["Photography Walk", "Outdoor Movie Night", "Hiking Trip"],
    "Coding":           ["Hackathon", "Tech Meetup", "Startup Pitch Night"],
    "Drawing":          ["Painting Class", "Art Exhibition", "Craft Fair"],
    "Sculpting":        ["Pottery Workshop", "Art Exhibition", "Craft Fair"],
    "Baking":           ["Cooking Class", "Food Festival", "Farmers Market"],
    "Wine Tasting":     ["Wine Tasting", "Food Festival", "Charity Gala"],
    "Board Games":      ["Board Game Cafe", "Game Night", "Trivia Night"],
    "Podcasting":       ["Tech Meetup", "Open Mic Night", "Networking Event"],
    "Journaling":       ["Book Club", "Open Mic Night"],
    "Origami":          ["Craft Fair", "Art Exhibition"],
    "Calligraphy":      ["Craft Fair", "Art Exhibition"],
    "Scrapbooking":     ["Craft Fair", "Photography Walk"],
    "Candle Making":    ["Craft Fair", "Holiday Market", "Flea Market"],
    "Beekeeping":       ["Farmers Market", "Farmers Brunch"],
    "Foraging":         ["Hiking Trip", "Farmers Market"],
    "Kayaking":         ["Sunset Cruise", "Hiking Trip", "5K Run"],
    "Paragliding":      ["Hiking Trip", "Fitness Bootcamp"],
    "Skydiving":        ["Fitness Bootcamp", "Scavenger Hunt"],
    "Weightlifting":    ["Fitness Bootcamp", "Marathon", "5K Run"],
}

# personality -> list of event types it aligns with
PERSONALITY_EVENT_AFFINITY: dict[str, list[str]] = {
    "Introverted":      ["Book Club", "Art Exhibition", "Meditation Session", "Pottery Workshop",
                         "Painting Class", "Photography Walk", "Cooking Class"],
    "Extroverted":      ["Concert", "Networking Event", "Speed Dating", "Singles Mixer",
                         "Karaoke Night", "Rooftop Party", "Cultural Festival", "Street Fair"],
    "Adventurous":      ["Hiking Trip", "Scavenger Hunt", "Ghost Tour", "Sunset Cruise",
                         "Skydiving", "Escape Room", "Cycling Tour"],
    "Analytical":       ["Hackathon", "Tech Meetup", "Trivia Night", "Escape Room",
                         "Startup Pitch Night", "Board Game Cafe"],
    "Creative":         ["Art Exhibition", "Painting Class", "Pottery Workshop", "Open Mic Night",
                         "Craft Fair", "Photography Walk", "Dance Class"],
    "Empathetic":       ["Volunteer Day", "Charity Gala", "Book Club", "Language Exchange",
                         "Meditation Session"],
    "Ambitious":        ["Networking Event", "Startup Pitch Night", "Hackathon", "Marathon",
                         "Charity Gala", "Tech Meetup"],
    "Laid-back":        ["Picnic in the Park", "Outdoor Movie Night", "Farmers Market",
                         "Trivia Night", "Beer Festival", "Jazz Night"],
    "Optimistic":       ["Cultural Festival", "Street Fair", "Charity Gala", "Concert",
                         "Food Festival", "Volunteer Day"],
    "Pessimistic":      ["Book Club", "Meditation Session", "Ghost Tour"],
    "Curious":          ["Language Exchange", "Tech Meetup", "Ghost Tour", "Scavenger Hunt",
                         "Photography Walk", "Cultural Festival"],
    "Organized":        ["Networking Event", "Hackathon", "Volunteer Day", "Startup Pitch Night"],
    "Spontaneous":      ["Rooftop Party", "Karaoke Night", "Speed Dating", "Scavenger Hunt",
                         "Open Mic Night", "Beer Festival"],
    "Compassionate":    ["Volunteer Day", "Charity Gala", "Language Exchange", "Book Club"],
    "Independent":      ["Hiking Trip", "Photography Walk", "Cycling Tour", "Meditation Session"],
    "Sociable":         ["Networking Event", "Speed Dating", "Singles Mixer", "Rooftop Party",
                         "Karaoke Night", "Beer Festival", "Food Festival"],
    "Reserved":         ["Book Club", "Art Exhibition", "Meditation Session", "Cooking Class"],
    "Energetic":        ["Concert", "Marathon", "5K Run", "Fitness Bootcamp", "Dance Class",
                         "Beer Festival", "Street Fair"],
    "Calm":             ["Meditation Session", "Yoga Class", "Jazz Night", "Picnic in the Park",
                         "Art Exhibition", "Sunset Cruise"],
    "Humorous":         ["Comedy Night", "Trivia Night", "Karaoke Night", "Game Night",
                         "Open Mic Night"],
    "Thoughtful":       ["Book Club", "Art Exhibition", "Meditation Session", "Language Exchange"],
    "Assertive":        ["Networking Event", "Startup Pitch Night", "Marathon", "Fitness Bootcamp"],
    "Gentle":           ["Yoga Class", "Meditation Session", "Picnic in the Park", "Book Club"],
    "Competitive":      ["Marathon", "5K Run", "Trivia Night", "Escape Room", "Hackathon",
                         "Sports Watch Party"],
    "Cooperative":      ["Volunteer Day", "Language Exchange", "Hackathon", "Scavenger Hunt"],
    "Idealistic":       ["Volunteer Day", "Charity Gala", "Cultural Festival"],
    "Pragmatic":        ["Tech Meetup", "Networking Event", "Hackathon", "Startup Pitch Night"],
    "Sensitive":        ["Art Exhibition", "Jazz Night", "Meditation Session", "Book Club"],
    "Confident":        ["Networking Event", "Speed Dating", "Open Mic Night", "Startup Pitch Night"],
    "Humble":           ["Volunteer Day", "Book Club", "Language Exchange", "Farmers Market"],
}

# event types that skew toward certain age groups
# format: (min_age, max_age, score_boost)
AGE_AFFINITY: dict[str, tuple[int, int]] = {
    "Concert":          (18, 40),
    "Beer Festival":    (21, 45),
    "Wine Tasting":     (25, 60),
    "Rooftop Party":    (21, 40),
    "Speed Dating":     (22, 45),
    "Singles Mixer":    (22, 45),
    "Hackathon":        (18, 40),
    "Tech Meetup":      (20, 45),
    "Startup Pitch Night": (20, 45),
    "Yoga Class":       (20, 60),
    "Meditation Session": (25, 70),
    "Charity Gala":     (30, 70),
    "Networking Event": (22, 55),
    "Book Club":        (25, 75),
    "Cooking Class":    (20, 65),
    "Pottery Workshop": (20, 65),
    "Painting Class":   (20, 65),
    "Marathon":         (18, 55),
    "5K Run":           (16, 60),
    "Fitness Bootcamp": (18, 50),
    "Cycling Tour":     (18, 55),
    "Hiking Trip":      (18, 60),
    "Ghost Tour":       (16, 45),
    "Escape Room":      (14, 45),
    "Game Night":       (16, 45),
    "Board Game Cafe":  (16, 50),
    "Trivia Night":     (18, 55),
    "Karaoke Night":    (21, 45),
    "Comedy Night":     (18, 55),
    "Jazz Night":       (25, 70),
    "Farmers Market":   (20, 75),
    "Farmers Brunch":   (22, 65),
    "Picnic in the Park": (18, 75),
    "Outdoor Movie Night": (16, 65),
    "Cultural Festival": (18, 75),
    "Street Fair":      (16, 75),
    "Holiday Market":   (18, 75),
    "Craft Fair":       (20, 70),
    "Flea Market":      (18, 70),
    "Volunteer Day":    (16, 80),
    "Language Exchange": (18, 60),
    "Scavenger Hunt":   (16, 50),
    "Sunset Cruise":    (21, 65),
    "Photography Walk": (18, 65),
    "Open Mic Night":   (18, 50),
    "Dance Class":      (16, 60),
    "Sports Watch Party": (18, 55),
    "Food Festival":    (18, 70),
    "Art Exhibition":   (18, 75),
}

# ---------------------------------------------------------------------------
# Scoring engine
# ---------------------------------------------------------------------------

def calculate_age(birthday_str: str) -> int:
    bday = datetime.strptime(birthday_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - bday.year - ((today.month, today.day) < (bday.month, bday.day))


def score_match(customer: dict, event: dict) -> tuple[float, dict]:
    """
    Returns (total_score, score_breakdown) for a customer-event pair.
    Max possible score: 100
      - Location:    30 pts
      - Hobby:       35 pts
      - Personality: 25 pts
      - Age:         10 pts
    """
    breakdown = {"location": 0, "hobby": 0, "personality": 0, "age": 0}

    # --- Location (30 pts) ---
    if customer["city"].lower() == event["city"].lower():
        breakdown["location"] = 30
    elif customer["state"].upper() == event["state"].upper():
        breakdown["location"] = 15
    else:
        breakdown["location"] = 2   # small base score — anyone can travel

    # --- Hobby affinity (35 pts) ---
    customer_hobbies = [h.strip() for h in customer["hobbies"].split(",")]
    event_type = event["event_type"]
    hobby_hits = sum(
        1 for hobby in customer_hobbies
        if event_type in HOBBY_EVENT_AFFINITY.get(hobby, [])
    )
    # Scale: 1 hit = 20pts, 2 hits = 30pts, 3+ hits = 35pts
    if hobby_hits >= 3:
        breakdown["hobby"] = 35
    elif hobby_hits == 2:
        breakdown["hobby"] = 30
    elif hobby_hits == 1:
        breakdown["hobby"] = 20
    else:
        breakdown["hobby"] = 0

    # --- Personality fit (25 pts) ---
    customer_personalities = [p.strip() for p in customer["personalities"].split(",")]
    personality_hits = sum(
        1 for p in customer_personalities
        if event_type in PERSONALITY_EVENT_AFFINITY.get(p, [])
    )
    if personality_hits >= 2:
        breakdown["personality"] = 25
    elif personality_hits == 1:
        breakdown["personality"] = 15
    else:
        breakdown["personality"] = 0

    # --- Age suitability (10 pts) ---
    age = calculate_age(customer["birthday"])
    if event_type in AGE_AFFINITY:
        min_age, max_age = AGE_AFFINITY[event_type]
        if min_age <= age <= max_age:
            breakdown["age"] = 10
        elif abs(age - min_age) <= 5 or abs(age - max_age) <= 5:
            breakdown["age"] = 5   # close to the range
        else:
            breakdown["age"] = 0
    else:
        breakdown["age"] = 5  # neutral if no age preference defined

    total = sum(breakdown.values())
    return total, breakdown


def explain_match(customer: dict, event: dict, score: float, breakdown: dict) -> str:
    reasons = []
    if breakdown["location"] == 30:
        reasons.append(f"lives in {event['city']} (same city)")
    elif breakdown["location"] == 15:
        reasons.append(f"lives in {customer['city']}, same state ({event['state']})")

    customer_hobbies = [h.strip() for h in customer["hobbies"].split(",")]
    matched_hobbies = [
        h for h in customer_hobbies
        if event["event_type"] in HOBBY_EVENT_AFFINITY.get(h, [])
    ]
    if matched_hobbies:
        reasons.append(f"hobbies match: {', '.join(matched_hobbies)}")

    customer_personalities = [p.strip() for p in customer["personalities"].split(",")]
    matched_personalities = [
        p for p in customer_personalities
        if event["event_type"] in PERSONALITY_EVENT_AFFINITY.get(p, [])
    ]
    if matched_personalities:
        reasons.append(f"personality fit: {', '.join(matched_personalities)}")

    age = calculate_age(customer["birthday"])
    if breakdown["age"] == 10:
        reasons.append(f"age {age} is ideal for this event")

    return "; ".join(reasons) if reasons else "general interest match"


# ---------------------------------------------------------------------------
# Data loaders
# ---------------------------------------------------------------------------

def load_csv(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------------------
# Agent actions
# ---------------------------------------------------------------------------

def recommend_events_for_customer(
    customer: dict,
    events: list[dict],
    top_n: int = 5,
    min_score: float = 0,
) -> list[dict]:
    """Return top-N events for a single customer, sorted by score."""
    scored = []
    for event in events:
        score, breakdown = score_match(customer, event)
        if score >= min_score:
            scored.append({
                "event_id":   event["event_id"],
                "event_name": event["event_name"],
                "event_type": event["event_type"],
                "date":       event["date"],
                "venue":      event["venue"],
                "city":       event["city"],
                "state":      event["state"],
                "capacity":   event["capacity"],
                "score":      score,
                "breakdown":  breakdown,
                "reason":     explain_match(customer, event, score, breakdown),
            })
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_n]


def recommend_customers_for_event(
    event: dict,
    customers: list[dict],
    top_n: int = 20,
    min_score: float = 0,
) -> list[dict]:
    """Return top-N customers for a single event, sorted by score."""
    scored = []
    for customer in customers:
        score, breakdown = score_match(customer, event)
        if score >= min_score:
            scored.append({
                "name":           customer["name"],
                "city":           customer["city"],
                "state":          customer["state"],
                "hobbies":        customer["hobbies"],
                "personalities":  customer["personalities"],
                "age":            calculate_age(customer["birthday"]),
                "score":          score,
                "breakdown":      breakdown,
                "reason":         explain_match(customer, event, score, breakdown),
            })
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_n]


def print_customer_recommendations(customer: dict, recommendations: list[dict]):
    age = calculate_age(customer["birthday"])
    print(f"\n{'='*70}")
    print(f"  Customer : {customer['name']}")
    print(f"  Location : {customer['city']}, {customer['state']}")
    print(f"  Age      : {age}")
    print(f"  Hobbies  : {customer['hobbies']}")
    print(f"  Traits   : {customer['personalities']}")
    print(f"{'='*70}")
    if not recommendations:
        print("  No matching events found.")
        return
    for i, rec in enumerate(recommendations, 1):
        bd = rec["breakdown"]
        print(f"\n  #{i}  [{rec['score']}/100]  {rec['event_name']}")
        print(f"       Type     : {rec['event_type']}")
        print(f"       Date     : {rec['date']}")
        print(f"       Venue    : {rec['venue']}, {rec['city']}, {rec['state']}")
        print(f"       Capacity : {int(rec['capacity']):,}")
        print(f"       Score    : location={bd['location']} | hobby={bd['hobby']} | personality={bd['personality']} | age={bd['age']}")
        print(f"       Why      : {rec['reason']}")


def print_event_recommendations(event: dict, recommendations: list[dict]):
    print(f"\n{'='*70}")
    print(f"  Event    : {event['event_name']}  ({event['event_id']})")
    print(f"  Type     : {event['event_type']}")
    print(f"  Date     : {event['date']}")
    print(f"  Venue    : {event['venue']}, {event['city']}, {event['state']}")
    print(f"  Capacity : {int(event['capacity']):,}")
    print(f"{'='*70}")
    if not recommendations:
        print("  No matching customers found.")
        return
    for i, rec in enumerate(recommendations, 1):
        bd = rec["breakdown"]
        print(f"\n  #{i}  [{rec['score']}/100]  {rec['name']}  (age {rec['age']})")
        print(f"       Location : {rec['city']}, {rec['state']}")
        print(f"       Hobbies  : {rec['hobbies']}")
        print(f"       Traits   : {rec['personalities']}")
        print(f"       Score    : location={bd['location']} | hobby={bd['hobby']} | personality={bd['personality']} | age={bd['age']}")
        print(f"       Why      : {rec['reason']}")


def export_all_matches(customers: list[dict], events: list[dict], output_path: str, top_n: int = 5):
    """Export all customer→event matches to a flat CSV."""
    rows = []
    total = len(customers)
    for idx, customer in enumerate(customers, 1):
        if idx % 500 == 0:
            print(f"  Processing customer {idx}/{total}...")
        recs = recommend_events_for_customer(customer, events, top_n=top_n)
        for rank, rec in enumerate(recs, 1):
            rows.append({
                "customer_name":    customer["name"],
                "customer_city":    customer["city"],
                "customer_state":   customer["state"],
                "customer_hobbies": customer["hobbies"],
                "rank":             rank,
                "event_id":         rec["event_id"],
                "event_name":       rec["event_name"],
                "event_type":       rec["event_type"],
                "event_date":       rec["date"],
                "event_city":       rec["city"],
                "event_state":      rec["state"],
                "venue":            rec["venue"],
                "capacity":         rec["capacity"],
                "match_score":      rec["score"],
                "score_location":   rec["breakdown"]["location"],
                "score_hobby":      rec["breakdown"]["hobby"],
                "score_personality":rec["breakdown"]["personality"],
                "score_age":        rec["breakdown"]["age"],
                "match_reason":     rec["reason"],
            })

    fieldnames = list(rows[0].keys()) if rows else []
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\n  Exported {len(rows):,} matches ({top_n} per customer) -> {output_path}")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Event Matching Agent — maps events to customers using AI scoring"
    )
    parser.add_argument("--customers", default="mock_customers.csv",
                        help="Path to customers CSV (default: mock_customers.csv)")
    parser.add_argument("--events", default="mock_events.csv",
                        help="Path to events CSV (default: mock_events.csv)")
    parser.add_argument("--customer", type=str, default=None,
                        help="Show recommendations for a specific customer name")
    parser.add_argument("--event", type=str, default=None,
                        help="Show best-matched customers for a specific event ID (e.g. EVT-00042)")
    parser.add_argument("--top", type=int, default=5,
                        help="Number of top recommendations to show (default: 5)")
    parser.add_argument("--sample", type=int, default=5,
                        help="Number of random customers to show when no --customer specified (default: 5)")
    parser.add_argument("--export", type=str, default=None,
                        help="Export all matches to a CSV file (e.g. --export matches.csv)")
    parser.add_argument("--min-score", type=float, default=0,
                        help="Minimum match score to include (0-100, default: 0)")
    args = parser.parse_args()

    print("\n🤖  Event Matching Agent")
    print(f"    Loading customers from : {args.customers}")
    print(f"    Loading events from    : {args.events}")

    customers = load_csv(args.customers)
    events    = load_csv(args.events)

    print(f"    Customers loaded : {len(customers):,}")
    print(f"    Events loaded    : {len(events):,}")

    # --- Export mode ---
    if args.export:
        print(f"\n  Generating top-{args.top} matches for all {len(customers):,} customers...")
        export_all_matches(customers, events, args.export, top_n=args.top)
        return

    # --- Event mode: find best customers for one event ---
    if args.event:
        event_lookup = {e["event_id"]: e for e in events}
        event = event_lookup.get(args.event.upper())
        if not event:
            print(f"\n  ❌  Event '{args.event}' not found.")
            return
        recs = recommend_customers_for_event(event, customers, top_n=args.top, min_score=args.min_score)
        print_event_recommendations(event, recs)
        return

    # --- Customer mode: find best events for one or more customers ---
    if args.customer:
        matches = [c for c in customers if args.customer.lower() in c["name"].lower()]
        if not matches:
            print(f"\n  ❌  No customer found matching '{args.customer}'.")
            return
        for customer in matches[:3]:   # show up to 3 if name is ambiguous
            recs = recommend_events_for_customer(customer, events, top_n=args.top, min_score=args.min_score)
            print_customer_recommendations(customer, recs)
        return

    # --- Default: show recommendations for a random sample ---
    import random
    sample = random.sample(customers, min(args.sample, len(customers)))
    print(f"\n  Showing top-{args.top} event recommendations for {len(sample)} random customers:\n")
    for customer in sample:
        recs = recommend_events_for_customer(customer, events, top_n=args.top, min_score=args.min_score)
        print_customer_recommendations(customer, recs)


if __name__ == "__main__":
    main()
