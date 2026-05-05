"""
Sphere Mapping Generator
=========================
Reads spheres.json and mock_customers.csv, evaluates each customer
against every sphere's matching rules, and outputs:

  customer_sphere_mapping.csv  — one row per customer-sphere assignment
  customer_sphere_summary.csv  — one row per customer with all their spheres

Usage
-----
  python generate_sphere_mapping.py
  python generate_sphere_mapping.py --customers mock_customers.csv --spheres spheres.json
"""

import csv
import json
import argparse
from collections import defaultdict


# ---------------------------------------------------------------------------
# Sphere assignment engine
# ---------------------------------------------------------------------------

def load_spheres(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["spheres"]


def load_csv(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def assign_spheres(customer: dict, spheres: list[dict]) -> list[dict]:
    """
    Evaluate a customer against all sphere rules.
    Returns a list of matched sphere dicts (with match metadata).
    """
    customer_hobbies       = {h.strip() for h in customer["hobbies"].split(",")}
    customer_personalities = {p.strip() for p in customer["personalities"].split(",")}

    matched = []
    for sphere in spheres:
        rules = sphere["matching_rules"]

        sphere_hobbies       = set(rules.get("hobbies", []))
        sphere_personalities = set(rules.get("personalities", []))

        hobby_hits       = customer_hobbies & sphere_hobbies
        personality_hits = customer_personalities & sphere_personalities

        min_hobby_hits       = rules.get("min_hobby_hits", 1)
        min_personality_hits = rules.get("min_personality_hits", 0)

        # A customer qualifies if they meet EITHER the hobby OR personality threshold
        qualifies = (
            len(hobby_hits) >= min_hobby_hits and min_hobby_hits > 0
        ) or (
            len(personality_hits) >= min_personality_hits and min_personality_hits > 0
        )

        if qualifies:
            # Compute a simple affinity score (0-100)
            max_possible = max(len(sphere_hobbies), 1) + max(len(sphere_personalities), 1)
            raw_score    = len(hobby_hits) + len(personality_hits)
            affinity     = round((raw_score / max_possible) * 100, 1)

            matched.append({
                "sphere_id":          sphere["id"],
                "sphere_name":        sphere["name"],
                "sphere_description": sphere["description"],
                "sphere_icon":        sphere["icon"],
                "matched_hobbies":    ", ".join(sorted(hobby_hits)),
                "matched_personalities": ", ".join(sorted(personality_hits)),
                "hobby_hits":         len(hobby_hits),
                "personality_hits":   len(personality_hits),
                "affinity_score":     affinity,
            })

    # Sort by affinity score descending
    matched.sort(key=lambda x: x["affinity_score"], reverse=True)
    return matched


# ---------------------------------------------------------------------------
# Output writers
# ---------------------------------------------------------------------------

def write_mapping_csv(rows: list[dict], path: str):
    """One row per customer-sphere pair."""
    fieldnames = [
        "customer_id", "customer_name", "customer_city", "customer_state",
        "customer_hobbies", "customer_personalities",
        "sphere_id", "sphere_name", "sphere_icon",
        "matched_hobbies", "matched_personalities",
        "hobby_hits", "personality_hits", "affinity_score",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"  ✅  Mapping written  → {path}  ({len(rows):,} rows)")


def write_summary_csv(customers: list[dict], sphere_map: dict, path: str):
    """One row per customer with all their spheres collapsed into columns."""
    fieldnames = [
        "customer_id", "customer_name", "customer_city", "customer_state",
        "customer_hobbies", "customer_personalities",
        "sphere_count",
        "sphere_ids",
        "sphere_names",
        "primary_sphere_id",
        "primary_sphere_name",
        "primary_sphere_icon",
        "primary_affinity_score",
    ]
    rows = []
    for c in customers:
        name    = c["name"]
        spheres = sphere_map.get(name, [])
        if not spheres:
            primary_id    = "NONE"
            primary_name  = "Unclassified"
            primary_icon  = "❓"
            primary_score = 0.0
        else:
            primary_id    = spheres[0]["sphere_id"]
            primary_name  = spheres[0]["sphere_name"]
            primary_icon  = spheres[0]["sphere_icon"]
            primary_score = spheres[0]["affinity_score"]

        rows.append({
            "customer_id":          c.get("customer_id", ""),
            "customer_name":        name,
            "customer_city":        c["city"],
            "customer_state":       c["state"],
            "customer_hobbies":     c["hobbies"],
            "customer_personalities": c["personalities"],
            "sphere_count":         len(spheres),
            "sphere_ids":           " | ".join(s["sphere_id"]   for s in spheres),
            "sphere_names":         " | ".join(s["sphere_name"] for s in spheres),
            "primary_sphere_id":    primary_id,
            "primary_sphere_name":  primary_name,
            "primary_sphere_icon":  primary_icon,
            "primary_affinity_score": primary_score,
        })

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"  ✅  Summary written  → {path}  ({len(rows):,} rows)")


# ---------------------------------------------------------------------------
# Stats printer
# ---------------------------------------------------------------------------

def print_stats(sphere_map: dict, spheres: list[dict], customers: list[dict]):
    total = len(customers)
    unclassified = sum(1 for c in customers if not sphere_map.get(c["name"]))

    print(f"\n{'═'*60}")
    print(f"  📊  SPHERE ASSIGNMENT STATS")
    print(f"{'═'*60}")
    print(f"  Total customers   : {total:,}")
    print(f"  Unclassified      : {unclassified:,}  ({unclassified/total*100:.1f}%)")

    # Count per sphere
    sphere_counts = defaultdict(int)
    multi_sphere  = 0
    for name, assigned in sphere_map.items():
        if len(assigned) > 1:
            multi_sphere += 1
        for s in assigned:
            sphere_counts[s["sphere_id"]] += 1

    print(f"  Multi-sphere      : {multi_sphere:,}  ({multi_sphere/total*100:.1f}%)")
    print(f"\n  {'Sphere':<35} {'Icon':<5} {'Customers':>10}")
    print(f"  {'─'*52}")
    for sphere in spheres:
        sid   = sphere["id"]
        count = sphere_counts.get(sid, 0)
        pct   = count / total * 100
        print(f"  {sphere['name']:<35} {sphere['icon']:<5} {count:>6,}  ({pct:4.1f}%)")

    # Distribution of sphere counts per customer
    dist = defaultdict(int)
    for name, assigned in sphere_map.items():
        dist[len(assigned)] += 1
    print(f"\n  Spheres per customer distribution:")
    for count in sorted(dist):
        label = f"{count} sphere{'s' if count != 1 else ''}"
        print(f"    {label:<12}: {dist[count]:,} customers")
    print(f"{'═'*60}\n")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Generate customer sphere mappings")
    parser.add_argument("--customers", default="mock_customers.csv")
    parser.add_argument("--spheres",   default="spheres.json")
    parser.add_argument("--mapping",   default="customer_sphere_mapping.csv",
                        help="Output: one row per customer-sphere pair")
    parser.add_argument("--summary",   default="customer_sphere_summary.csv",
                        help="Output: one row per customer with all spheres")
    args = parser.parse_args()

    print(f"\n🔮  Sphere Mapping Generator")
    print(f"{'─'*60}")

    spheres   = load_spheres(args.spheres)
    customers = load_csv(args.customers)
    print(f"  Loaded {len(spheres)} spheres  |  {len(customers):,} customers")

    # Assign spheres to every customer
    sphere_map: dict = {}   # name -> list of matched sphere dicts
    mapping_rows = []

    for customer in customers:
        matched = assign_spheres(customer, spheres)
        sphere_map[customer["name"]] = matched

        for sphere in matched:
            mapping_rows.append({
                "customer_id":            customer.get("customer_id", ""),
                "customer_name":          customer["name"],
                "customer_city":          customer["city"],
                "customer_state":         customer["state"],
                "customer_hobbies":       customer["hobbies"],
                "customer_personalities": customer["personalities"],
                **sphere,
            })

    # Write outputs
    print()
    write_mapping_csv(mapping_rows, args.mapping)
    write_summary_csv(customers, sphere_map, args.summary)

    # Print stats
    print_stats(sphere_map, spheres, customers)


if __name__ == "__main__":
    main()
