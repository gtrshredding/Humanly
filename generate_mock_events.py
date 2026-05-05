import csv
import random
from datetime import date, timedelta

# Event types with realistic capacity ranges
event_types = {
    "Concert":              (200, 20000),
    "Food Festival":        (500, 5000),
    "Art Exhibition":       (50, 500),
    "Farmers Market":       (100, 1000),
    "Tech Meetup":          (20, 300),
    "Networking Event":     (30, 200),
    "Yoga Class":           (10, 60),
    "Cooking Class":        (8, 40),
    "Wine Tasting":         (15, 80),
    "Beer Festival":        (300, 3000),
    "Marathon":             (500, 10000),
    "5K Run":               (100, 2000),
    "Cycling Tour":         (50, 500),
    "Hiking Trip":          (10, 50),
    "Book Club":            (5, 30),
    "Photography Walk":     (10, 60),
    "Comedy Night":         (50, 400),
    "Trivia Night":         (20, 150),
    "Game Night":           (10, 80),
    "Movie Screening":      (50, 300),
    "Dance Class":          (10, 60),
    "Pottery Workshop":     (8, 30),
    "Painting Class":       (8, 40),
    "Karaoke Night":        (20, 120),
    "Open Mic Night":       (30, 200),
    "Jazz Night":           (40, 300),
    "Sports Watch Party":   (30, 500),
    "Charity Gala":         (100, 800),
    "Volunteer Day":        (20, 200),
    "Outdoor Movie Night":  (50, 600),
    "Picnic in the Park":   (20, 300),
    "Rooftop Party":        (30, 250),
    "Speed Dating":         (20, 80),
    "Singles Mixer":        (30, 150),
    "Board Game Cafe":      (10, 60),
    "Escape Room":          (4, 20),
    "Scavenger Hunt":       (10, 100),
    "Meditation Session":   (5, 40),
    "Fitness Bootcamp":     (10, 50),
    "Startup Pitch Night":  (30, 200),
    "Hackathon":            (20, 300),
    "Language Exchange":    (10, 80),
    "Cultural Festival":    (500, 8000),
    "Street Fair":          (1000, 15000),
    "Holiday Market":       (200, 3000),
    "Craft Fair":           (100, 1500),
    "Flea Market":          (200, 2000),
    "Farmers Brunch":       (30, 200),
    "Sunset Cruise":        (20, 150),
    "Ghost Tour":           (10, 60),
}

# Venues matched to event types
venue_templates = {
    "Concert":              ["{city} Arena", "{city} Amphitheater", "The {city} Music Hall", "{city} Live"],
    "Food Festival":        ["{city} Fairgrounds", "Downtown {city} Plaza", "{city} Waterfront Park"],
    "Art Exhibition":       ["{city} Museum of Art", "The {city} Gallery", "{city} Arts Center"],
    "Farmers Market":       ["{city} Central Park", "Downtown {city} Square", "{city} Community Plaza"],
    "Tech Meetup":          ["{city} Innovation Hub", "WeWork {city}", "{city} Tech Center"],
    "Networking Event":     ["{city} Convention Center", "The {city} Club", "{city} Rooftop Lounge"],
    "Yoga Class":           ["{city} Yoga Studio", "Zen {city}", "{city} Wellness Center"],
    "Cooking Class":        ["{city} Culinary School", "The {city} Kitchen", "Cook & Learn {city}"],
    "Wine Tasting":         ["{city} Wine Bar", "Vino {city}", "{city} Cellar"],
    "Beer Festival":        ["{city} Fairgrounds", "{city} Brewery District", "Downtown {city} Park"],
    "Marathon":             ["{city} Riverfront", "{city} City Center", "{city} Sports Complex"],
    "5K Run":               ["{city} Park", "{city} Lakefront", "{city} Trail"],
    "Cycling Tour":         ["{city} Bike Path", "{city} Greenway", "{city} Waterfront"],
    "Hiking Trip":          ["{city} Nature Reserve", "{city} State Park", "{city} Trail Head"],
    "Book Club":            ["{city} Public Library", "The {city} Bookshop", "{city} Coffee House"],
    "Photography Walk":     ["{city} Historic District", "{city} Waterfront", "{city} Arts District"],
    "Comedy Night":         ["{city} Comedy Club", "Laugh Factory {city}", "The {city} Improv"],
    "Trivia Night":         ["{city} Pub", "The {city} Tap Room", "{city} Brewery"],
    "Game Night":           ["{city} Game Lounge", "Level Up {city}", "{city} Arcade Bar"],
    "Movie Screening":      ["{city} Rooftop Cinema", "{city} Drive-In", "The {city} Theater"],
    "Dance Class":          ["{city} Dance Studio", "Move {city}", "{city} Arts Center"],
    "Pottery Workshop":     ["{city} Clay Studio", "The {city} Pottery", "{city} Arts Co-op"],
    "Painting Class":       ["{city} Art Studio", "Brush & Canvas {city}", "{city} Creative Space"],
    "Karaoke Night":        ["{city} Karaoke Bar", "Sing Along {city}", "The {city} Lounge"],
    "Open Mic Night":       ["{city} Coffee House", "The {city} Stage", "{city} Arts Cafe"],
    "Jazz Night":           ["{city} Jazz Club", "Blue Note {city}", "The {city} Speakeasy"],
    "Sports Watch Party":   ["{city} Sports Bar", "The {city} Grill", "{city} Fan Zone"],
    "Charity Gala":         ["{city} Grand Ballroom", "The {city} Hotel", "{city} Convention Center"],
    "Volunteer Day":        ["{city} Community Center", "{city} Food Bank", "{city} Habitat Site"],
    "Outdoor Movie Night":  ["{city} Amphitheater", "{city} Park Lawn", "{city} Waterfront"],
    "Picnic in the Park":   ["{city} Riverside Park", "{city} Botanical Garden", "{city} Green"],
    "Rooftop Party":        ["{city} Rooftop Lounge", "Sky Bar {city}", "The {city} Penthouse"],
    "Speed Dating":         ["{city} Wine Bar", "The {city} Lounge", "{city} Social Club"],
    "Singles Mixer":        ["{city} Rooftop Bar", "The {city} Social", "{city} Cocktail Lounge"],
    "Board Game Cafe":      ["{city} Game Cafe", "Meeple {city}", "{city} Board Room"],
    "Escape Room":          ["{city} Escape Rooms", "Puzzle House {city}", "The {city} Escape"],
    "Scavenger Hunt":       ["{city} Downtown", "{city} Historic District", "{city} Waterfront"],
    "Meditation Session":   ["{city} Wellness Center", "Calm {city}", "{city} Yoga & Meditation"],
    "Fitness Bootcamp":     ["{city} Athletic Club", "FitCamp {city}", "{city} Sports Park"],
    "Startup Pitch Night":  ["{city} Innovation Hub", "Venture {city}", "{city} Startup Studio"],
    "Hackathon":            ["{city} Tech Campus", "Code {city}", "{city} Innovation Center"],
    "Language Exchange":    ["{city} Cultural Center", "Lingua {city}", "{city} Community Hub"],
    "Cultural Festival":    ["{city} Fairgrounds", "Downtown {city}", "{city} Cultural Park"],
    "Street Fair":          ["Downtown {city}", "{city} Main Street", "{city} Arts District"],
    "Holiday Market":       ["{city} Town Square", "Downtown {city} Plaza", "{city} Winter Village"],
    "Craft Fair":           ["{city} Community Center", "{city} Fairgrounds", "{city} Arts Center"],
    "Flea Market":          ["{city} Fairgrounds", "{city} Parking Lot", "{city} Open Market"],
    "Farmers Brunch":       ["{city} Rooftop Garden", "{city} Farm Table", "{city} Brunch Spot"],
    "Sunset Cruise":        ["{city} Marina", "{city} Harbor", "{city} Waterfront Dock"],
    "Ghost Tour":           ["{city} Historic District", "Old Town {city}", "{city} Cemetery Walk"],
}

# Real cities with states (same pool as customers for overlap)
city_state_pool = [
    ("Los Angeles", "CA"), ("San Francisco", "CA"), ("San Diego", "CA"),
    ("Sacramento", "CA"), ("San Jose", "CA"),
    ("Houston", "TX"), ("Dallas", "TX"), ("Austin", "TX"), ("San Antonio", "TX"),
    ("New York City", "NY"), ("Buffalo", "NY"), ("Rochester", "NY"),
    ("Miami", "FL"), ("Orlando", "FL"), ("Tampa", "FL"), ("Jacksonville", "FL"),
    ("Chicago", "IL"), ("Aurora", "IL"), ("Naperville", "IL"),
    ("Philadelphia", "PA"), ("Pittsburgh", "PA"),
    ("Columbus", "OH"), ("Cleveland", "OH"), ("Cincinnati", "OH"),
    ("Atlanta", "GA"), ("Savannah", "GA"),
    ("Charlotte", "NC"), ("Raleigh", "NC"), ("Durham", "NC"),
    ("Detroit", "MI"), ("Grand Rapids", "MI"), ("Ann Arbor", "MI"),
    ("Seattle", "WA"), ("Spokane", "WA"), ("Tacoma", "WA"),
    ("Phoenix", "AZ"), ("Tucson", "AZ"), ("Scottsdale", "AZ"),
    ("Denver", "CO"), ("Colorado Springs", "CO"), ("Boulder", "CO"),
    ("Boston", "MA"), ("Worcester", "MA"), ("Cambridge", "MA"),
    ("Nashville", "TN"), ("Memphis", "TN"), ("Knoxville", "TN"),
    ("Indianapolis", "IN"), ("Fort Wayne", "IN"),
    ("Kansas City", "MO"), ("St. Louis", "MO"),
    ("Las Vegas", "NV"), ("Reno", "NV"),
    ("Minneapolis", "MN"), ("Saint Paul", "MN"),
    ("Milwaukee", "WI"), ("Madison", "WI"),
    ("Portland", "OR"), ("Salem", "OR"), ("Eugene", "OR"),
    ("Virginia Beach", "VA"), ("Richmond", "VA"), ("Norfolk", "VA"),
    ("Baltimore", "MD"), ("Annapolis", "MD"),
    ("Newark", "NJ"), ("Jersey City", "NJ"),
    ("New Orleans", "LA"), ("Baton Rouge", "LA"),
    ("Birmingham", "AL"), ("Montgomery", "AL"),
    ("Charleston", "SC"), ("Columbia", "SC"),
    ("Louisville", "KY"), ("Lexington", "KY"),
    ("Oklahoma City", "OK"), ("Tulsa", "OK"),
    ("Salt Lake City", "UT"), ("Provo", "UT"),
    ("Des Moines", "IA"), ("Cedar Rapids", "IA"),
    ("Wichita", "KS"), ("Overland Park", "KS"),
    ("Little Rock", "AR"), ("Fayetteville", "AR"),
    ("Omaha", "NE"), ("Lincoln", "NE"),
    ("Albuquerque", "NM"), ("Santa Fe", "NM"),
    ("Honolulu", "HI"), ("Anchorage", "AK"),
]

def random_date(start_year=2024, end_year=2026):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def generate_event(event_id):
    event_type = random.choice(list(event_types.keys()))
    min_cap, max_cap = event_types[event_type]
    capacity = random.randint(min_cap, max_cap)

    city, state = random.choice(city_state_pool)
    venue_template = random.choice(venue_templates.get(event_type, ["{city} Venue"]))
    venue = venue_template.format(city=city)

    event_date = random_date()

    # Generate a realistic event name
    adjectives = ["Annual", "Summer", "Winter", "Spring", "Fall", "Downtown", "Community",
                  "Grand", "Local", "Premier", "Weekend", "Evening", "Monthly", "Special"]
    name = f"{random.choice(adjectives)} {city} {event_type}"

    return {
        "event_id": f"EVT-{event_id:05d}",
        "event_name": name,
        "event_type": event_type,
        "date": event_date.strftime("%Y-%m-%d"),
        "venue": venue,
        "city": city,
        "state": state,
        "capacity": capacity,
    }

# Generate 1000 events
records = [generate_event(i + 1) for i in range(1000)]

output_file = "mock_events.csv"
fieldnames = ["event_id", "event_name", "event_type", "date", "venue", "city", "state", "capacity"]

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} events -> {output_file}")
