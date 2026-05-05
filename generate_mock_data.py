import csv
import random
from datetime import date, timedelta

# Data pools
first_names_male = [
    "James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph",
    "Thomas", "Charles", "Christopher", "Daniel", "Matthew", "Anthony", "Mark",
    "Donald", "Steven", "Paul", "Andrew", "Joshua", "Kenneth", "Kevin", "Brian",
    "George", "Timothy", "Ronald", "Edward", "Jason", "Jeffrey", "Ryan",
    "Jacob", "Gary", "Nicholas", "Eric", "Jonathan", "Stephen", "Larry", "Justin",
    "Scott", "Brandon", "Benjamin", "Samuel", "Raymond", "Gregory", "Frank",
    "Alexander", "Patrick", "Jack", "Dennis", "Jerry", "Tyler", "Aaron", "Jose",
    "Adam", "Henry", "Nathan", "Douglas", "Zachary", "Peter", "Kyle", "Walter",
    "Ethan", "Jeremy", "Harold", "Keith", "Christian", "Roger", "Noah", "Gerald",
    "Carl", "Terry", "Sean", "Austin", "Arthur", "Lawrence", "Jesse", "Dylan",
    "Bryan", "Joe", "Jordan", "Billy", "Bruce", "Albert", "Willie", "Gabriel",
    "Logan", "Alan", "Juan", "Wayne", "Roy", "Ralph", "Randy", "Eugene",
    "Vincent", "Russell", "Louis", "Philip", "Bobby", "Johnny", "Bradley", "Liam"
]

first_names_female = [
    "Mary", "Patricia", "Jennifer", "Linda", "Barbara", "Elizabeth", "Susan",
    "Jessica", "Sarah", "Karen", "Lisa", "Nancy", "Betty", "Margaret", "Sandra",
    "Ashley", "Dorothy", "Kimberly", "Emily", "Donna", "Michelle", "Carol",
    "Amanda", "Melissa", "Deborah", "Stephanie", "Rebecca", "Sharon", "Laura",
    "Cynthia", "Kathleen", "Amy", "Angela", "Shirley", "Anna", "Brenda",
    "Pamela", "Emma", "Nicole", "Helen", "Samantha", "Katherine", "Christine",
    "Debra", "Rachel", "Carolyn", "Janet", "Catherine", "Maria", "Heather",
    "Diane", "Julie", "Joyce", "Victoria", "Ruth", "Virginia", "Lauren",
    "Kelly", "Christina", "Joan", "Evelyn", "Judith", "Andrea", "Hannah",
    "Megan", "Cheryl", "Jacqueline", "Martha", "Madison", "Teresa", "Gloria",
    "Sara", "Janice", "Ann", "Kathryn", "Abigail", "Sophia", "Frances",
    "Jean", "Alice", "Judy", "Isabella", "Julia", "Grace", "Amber", "Denise",
    "Danielle", "Marilyn", "Beverly", "Charlotte", "Natalie", "Theresa",
    "Diana", "Brittany", "Doris", "Kayla", "Alexis", "Lori", "Olivia", "Ava"
]

last_names = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen",
    "Hill", "Flores", "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera",
    "Campbell", "Mitchell", "Carter", "Roberts", "Gomez", "Phillips", "Evans",
    "Turner", "Diaz", "Parker", "Cruz", "Edwards", "Collins", "Reyes", "Stewart",
    "Morris", "Morales", "Murphy", "Cook", "Rogers", "Gutierrez", "Ortiz",
    "Morgan", "Cooper", "Peterson", "Bailey", "Reed", "Kelly", "Howard",
    "Ramos", "Kim", "Cox", "Ward", "Richardson", "Watson", "Brooks", "Chavez",
    "Wood", "James", "Bennett", "Gray", "Mendoza", "Ruiz", "Hughes", "Price",
    "Alvarez", "Castillo", "Sanders", "Patel", "Myers", "Long", "Ross", "Foster",
    "Jimenez", "Powell", "Jenkins", "Perry", "Russell", "Sullivan", "Bell", "Coleman"
]

hobbies_pool = [
    "Reading", "Hiking", "Photography", "Cooking", "Traveling", "Gaming",
    "Painting", "Cycling", "Yoga", "Running", "Swimming", "Dancing",
    "Gardening", "Music", "Writing", "Fishing", "Rock Climbing", "Knitting",
    "Woodworking", "Volunteering", "Meditation", "Birdwatching", "Pottery",
    "Surfing", "Skiing", "Tennis", "Basketball", "Soccer", "Golf", "Archery",
    "Martial Arts", "Astronomy", "Coding", "Drawing", "Sculpting", "Baking",
    "Wine Tasting", "Board Games", "Podcasting", "Journaling", "Origami",
    "Calligraphy", "Scrapbooking", "Candle Making", "Beekeeping", "Foraging",
    "Kayaking", "Paragliding", "Skydiving", "Weightlifting"
]

personalities_pool = [
    "Introverted", "Extroverted", "Adventurous", "Analytical", "Creative",
    "Empathetic", "Ambitious", "Laid-back", "Optimistic", "Pessimistic",
    "Curious", "Organized", "Spontaneous", "Compassionate", "Independent",
    "Sociable", "Reserved", "Energetic", "Calm", "Humorous",
    "Thoughtful", "Assertive", "Gentle", "Competitive", "Cooperative",
    "Idealistic", "Pragmatic", "Sensitive", "Confident", "Humble"
]

marital_statuses = ["Single", "Married", "Divorced", "Widowed", "In a Relationship", "Separated"]

# Real US cities grouped by state — weighted so popular cities appear more often
city_state_pool = [
    # California
    ("Los Angeles", "CA"), ("Los Angeles", "CA"), ("Los Angeles", "CA"),
    ("San Francisco", "CA"), ("San Francisco", "CA"),
    ("San Diego", "CA"), ("San Diego", "CA"),
    ("Sacramento", "CA"), ("San Jose", "CA"), ("Fresno", "CA"), ("Oakland", "CA"),
    # Texas
    ("Houston", "TX"), ("Houston", "TX"), ("Houston", "TX"),
    ("Dallas", "TX"), ("Dallas", "TX"),
    ("Austin", "TX"), ("Austin", "TX"),
    ("San Antonio", "TX"), ("Fort Worth", "TX"), ("El Paso", "TX"),
    # New York
    ("New York City", "NY"), ("New York City", "NY"), ("New York City", "NY"),
    ("Buffalo", "NY"), ("Rochester", "NY"), ("Albany", "NY"), ("Syracuse", "NY"),
    # Florida
    ("Miami", "FL"), ("Miami", "FL"),
    ("Orlando", "FL"), ("Orlando", "FL"),
    ("Tampa", "FL"), ("Jacksonville", "FL"), ("Fort Lauderdale", "FL"),
    # Illinois
    ("Chicago", "IL"), ("Chicago", "IL"), ("Chicago", "IL"),
    ("Aurora", "IL"), ("Naperville", "IL"), ("Rockford", "IL"),
    # Pennsylvania
    ("Philadelphia", "PA"), ("Philadelphia", "PA"),
    ("Pittsburgh", "PA"), ("Allentown", "PA"), ("Erie", "PA"),
    # Ohio
    ("Columbus", "OH"), ("Columbus", "OH"),
    ("Cleveland", "OH"), ("Cincinnati", "OH"), ("Toledo", "OH"), ("Akron", "OH"),
    # Georgia
    ("Atlanta", "GA"), ("Atlanta", "GA"),
    ("Savannah", "GA"), ("Augusta", "GA"), ("Columbus", "GA"),
    # North Carolina
    ("Charlotte", "NC"), ("Charlotte", "NC"),
    ("Raleigh", "NC"), ("Greensboro", "NC"), ("Durham", "NC"),
    # Michigan
    ("Detroit", "MI"), ("Detroit", "MI"),
    ("Grand Rapids", "MI"), ("Ann Arbor", "MI"), ("Lansing", "MI"),
    # Washington
    ("Seattle", "WA"), ("Seattle", "WA"),
    ("Spokane", "WA"), ("Tacoma", "WA"), ("Bellevue", "WA"),
    # Arizona
    ("Phoenix", "AZ"), ("Phoenix", "AZ"),
    ("Tucson", "AZ"), ("Scottsdale", "AZ"), ("Mesa", "AZ"),
    # Colorado
    ("Denver", "CO"), ("Denver", "CO"),
    ("Colorado Springs", "CO"), ("Aurora", "CO"), ("Boulder", "CO"),
    # Massachusetts
    ("Boston", "MA"), ("Boston", "MA"),
    ("Worcester", "MA"), ("Springfield", "MA"), ("Cambridge", "MA"),
    # Tennessee
    ("Nashville", "TN"), ("Nashville", "TN"),
    ("Memphis", "TN"), ("Knoxville", "TN"), ("Chattanooga", "TN"),
    # Indiana
    ("Indianapolis", "IN"), ("Indianapolis", "IN"),
    ("Fort Wayne", "IN"), ("Evansville", "IN"), ("South Bend", "IN"),
    # Missouri
    ("Kansas City", "MO"), ("St. Louis", "MO"), ("Springfield", "MO"),
    # Nevada
    ("Las Vegas", "NV"), ("Las Vegas", "NV"), ("Las Vegas", "NV"),
    ("Reno", "NV"), ("Henderson", "NV"),
    # Minnesota
    ("Minneapolis", "MN"), ("Minneapolis", "MN"),
    ("Saint Paul", "MN"), ("Rochester", "MN"), ("Duluth", "MN"),
    # Wisconsin
    ("Milwaukee", "WI"), ("Madison", "WI"), ("Green Bay", "WI"),
    # Oregon
    ("Portland", "OR"), ("Portland", "OR"),
    ("Salem", "OR"), ("Eugene", "OR"), ("Bend", "OR"),
    # Virginia
    ("Virginia Beach", "VA"), ("Richmond", "VA"), ("Norfolk", "VA"), ("Arlington", "VA"),
    # Maryland
    ("Baltimore", "MD"), ("Baltimore", "MD"),
    ("Annapolis", "MD"), ("Rockville", "MD"),
    # New Jersey
    ("Newark", "NJ"), ("Jersey City", "NJ"), ("Trenton", "NJ"), ("Camden", "NJ"),
    # Louisiana
    ("New Orleans", "LA"), ("New Orleans", "LA"),
    ("Baton Rouge", "LA"), ("Shreveport", "LA"),
    # Alabama
    ("Birmingham", "AL"), ("Montgomery", "AL"), ("Huntsville", "AL"),
    # South Carolina
    ("Charleston", "SC"), ("Columbia", "SC"), ("Greenville", "SC"),
    # Kentucky
    ("Louisville", "KY"), ("Lexington", "KY"), ("Bowling Green", "KY"),
    # Oklahoma
    ("Oklahoma City", "OK"), ("Tulsa", "OK"), ("Norman", "OK"),
    # Utah
    ("Salt Lake City", "UT"), ("Provo", "UT"), ("Ogden", "UT"),
    # Iowa
    ("Des Moines", "IA"), ("Cedar Rapids", "IA"), ("Davenport", "IA"),
    # Kansas
    ("Wichita", "KS"), ("Overland Park", "KS"), ("Topeka", "KS"),
    # Arkansas
    ("Little Rock", "AR"), ("Fort Smith", "AR"), ("Fayetteville", "AR"),
    # Mississippi
    ("Jackson", "MS"), ("Gulfport", "MS"), ("Biloxi", "MS"),
    # Nebraska
    ("Omaha", "NE"), ("Lincoln", "NE"), ("Bellevue", "NE"),
    # New Mexico
    ("Albuquerque", "NM"), ("Santa Fe", "NM"), ("Las Cruces", "NM"),
    # Hawaii
    ("Honolulu", "HI"), ("Hilo", "HI"), ("Kailua", "HI"),
    # Alaska
    ("Anchorage", "AK"), ("Fairbanks", "AK"), ("Juneau", "AK"),
]

# Real zip codes per city (multiple zips per city so neighbors can share or differ)
city_zips = {
    "Los Angeles":       ["90001", "90012", "90024", "90036", "90045", "90064", "90210"],
    "San Francisco":     ["94102", "94103", "94110", "94117", "94122", "94133"],
    "San Diego":         ["92101", "92103", "92115", "92122", "92131"],
    "Sacramento":        ["95814", "95816", "95822", "95831", "95841"],
    "San Jose":          ["95101", "95112", "95126", "95128", "95148"],
    "Fresno":            ["93701", "93710", "93720", "93726"],
    "Oakland":           ["94601", "94606", "94609", "94612"],
    "Houston":           ["77001", "77019", "77030", "77056", "77077", "77098"],
    "Dallas":            ["75201", "75204", "75214", "75225", "75243"],
    "Austin":            ["78701", "78704", "78723", "78745", "78759"],
    "San Antonio":       ["78201", "78205", "78216", "78230", "78250"],
    "Fort Worth":        ["76101", "76107", "76116", "76132"],
    "El Paso":           ["79901", "79912", "79924", "79936"],
    "New York City":     ["10001", "10007", "10019", "10025", "10036", "10128", "11201", "11215"],
    "Buffalo":           ["14201", "14209", "14214", "14222"],
    "Rochester":         ["14604", "14607", "14610", "14620"],
    "Albany":            ["12201", "12206", "12208", "12210"],
    "Syracuse":          ["13201", "13204", "13210", "13214"],
    "Miami":             ["33101", "33125", "33130", "33145", "33157"],
    "Orlando":           ["32801", "32803", "32809", "32819", "32835"],
    "Tampa":             ["33601", "33606", "33612", "33629"],
    "Jacksonville":      ["32099", "32202", "32207", "32218"],
    "Fort Lauderdale":   ["33301", "33308", "33315", "33334"],
    "Chicago":           ["60601", "60607", "60614", "60625", "60637", "60647", "60657"],
    "Aurora":            ["60502", "60505", "60506", "80010", "80012"],
    "Naperville":        ["60540", "60563", "60565"],
    "Rockford":          ["61101", "61103", "61107"],
    "Philadelphia":      ["19101", "19103", "19107", "19120", "19143"],
    "Pittsburgh":        ["15201", "15206", "15213", "15222"],
    "Allentown":         ["18101", "18103", "18104"],
    "Erie":              ["16501", "16505", "16509"],
    "Columbus":          ["43201", "43204", "43210", "43215", "43220", "31901", "31904"],
    "Cleveland":         ["44101", "44106", "44113", "44120"],
    "Cincinnati":        ["45201", "45206", "45212", "45220"],
    "Toledo":            ["43601", "43604", "43607", "43612"],
    "Akron":             ["44301", "44303", "44307", "44313"],
    "Atlanta":           ["30301", "30306", "30309", "30318", "30324"],
    "Savannah":          ["31401", "31404", "31406", "31410"],
    "Augusta":           ["30901", "30904", "30906", "30909"],
    "Charlotte":         ["28201", "28205", "28209", "28215", "28226"],
    "Raleigh":           ["27601", "27604", "27607", "27612"],
    "Greensboro":        ["27401", "27403", "27405", "27410"],
    "Durham":            ["27701", "27703", "27705", "27707"],
    "Detroit":           ["48201", "48205", "48214", "48221", "48235"],
    "Grand Rapids":      ["49501", "49503", "49505", "49507"],
    "Ann Arbor":         ["48103", "48104", "48105", "48108"],
    "Lansing":           ["48901", "48906", "48910", "48912"],
    "Seattle":           ["98101", "98103", "98107", "98115", "98122"],
    "Spokane":           ["99201", "99203", "99205", "99207"],
    "Tacoma":            ["98401", "98403", "98405", "98408"],
    "Bellevue":          ["98004", "98005", "98006", "98007"],
    "Phoenix":           ["85001", "85004", "85013", "85021", "85032"],
    "Tucson":            ["85701", "85704", "85710", "85718"],
    "Scottsdale":        ["85250", "85251", "85254", "85257"],
    "Mesa":              ["85201", "85203", "85206", "85210"],
    "Denver":            ["80201", "80203", "80209", "80218", "80224"],
    "Colorado Springs":  ["80901", "80903", "80906", "80909"],
    "Boulder":           ["80301", "80302", "80303", "80304"],
    "Boston":            ["02101", "02108", "02115", "02118", "02127", "02134"],
    "Worcester":         ["01601", "01602", "01603", "01604"],
    "Springfield":       ["01101", "01103", "01105", "65801", "65806"],
    "Cambridge":         ["02138", "02139", "02140", "02141"],
    "Nashville":         ["37201", "37203", "37206", "37211", "37215"],
    "Memphis":           ["38101", "38103", "38106", "38111"],
    "Knoxville":         ["37901", "37902", "37909", "37916"],
    "Chattanooga":       ["37401", "37402", "37404", "37411"],
    "Indianapolis":      ["46201", "46204", "46208", "46218", "46227"],
    "Fort Wayne":        ["46801", "46802", "46804", "46807"],
    "Evansville":        ["47701", "47708", "47710", "47714"],
    "South Bend":        ["46601", "46613", "46615", "46617"],
    "Kansas City":       ["64101", "64105", "64109", "64112", "64118"],
    "St. Louis":         ["63101", "63103", "63108", "63116", "63118"],
    "Las Vegas":         ["89101", "89104", "89109", "89117", "89128", "89135"],
    "Reno":              ["89501", "89502", "89503", "89505"],
    "Henderson":         ["89002", "89014", "89015", "89052"],
    "Minneapolis":       ["55401", "55403", "55408", "55414", "55419"],
    "Saint Paul":        ["55101", "55104", "55106", "55108"],
    "Duluth":            ["55801", "55803", "55804", "55806"],
    "Milwaukee":         ["53201", "53204", "53206", "53211", "53215"],
    "Madison":           ["53701", "53703", "53705", "53711"],
    "Green Bay":         ["54301", "54302", "54303", "54304"],
    "Portland":          ["97201", "97202", "97206", "97211", "97217"],
    "Salem":             ["97301", "97302", "97303", "97304"],
    "Eugene":            ["97401", "97402", "97403", "97404"],
    "Bend":              ["97701", "97702", "97703"],
    "Virginia Beach":    ["23450", "23451", "23452", "23454"],
    "Richmond":          ["23218", "23220", "23222", "23224"],
    "Norfolk":           ["23501", "23503", "23505", "23507"],
    "Arlington":         ["22201", "22202", "22203", "22204"],
    "Baltimore":         ["21201", "21205", "21210", "21215", "21218"],
    "Annapolis":         ["21401", "21403", "21404", "21409"],
    "Rockville":         ["20850", "20851", "20852", "20853"],
    "Newark":            ["07101", "07102", "07103", "07104"],
    "Jersey City":       ["07302", "07304", "07305", "07306"],
    "Trenton":           ["08601", "08608", "08609", "08610"],
    "Camden":            ["08101", "08102", "08103", "08104"],
    "New Orleans":       ["70112", "70115", "70118", "70122", "70125"],
    "Baton Rouge":       ["70801", "70802", "70806", "70808"],
    "Shreveport":        ["71101", "71103", "71104", "71105"],
    "Birmingham":        ["35201", "35203", "35205", "35209"],
    "Montgomery":        ["36101", "36104", "36106", "36109"],
    "Huntsville":        ["35801", "35802", "35803", "35805"],
    "Charleston":        ["29401", "29403", "29405", "29407"],
    "Columbia":          ["29201", "29203", "29204", "29205"],
    "Greenville":        ["29601", "29605", "29607", "29609"],
    "Louisville":        ["40201", "40203", "40205", "40207", "40214"],
    "Lexington":         ["40502", "40503", "40504", "40505"],
    "Bowling Green":     ["42101", "42103", "42104"],
    "Oklahoma City":     ["73101", "73103", "73107", "73112", "73120"],
    "Tulsa":             ["74101", "74103", "74105", "74112"],
    "Norman":            ["73019", "73069", "73071", "73072"],
    "Salt Lake City":    ["84101", "84102", "84103", "84104", "84105"],
    "Provo":             ["84601", "84602", "84604", "84606"],
    "Ogden":             ["84401", "84403", "84404", "84405"],
    "Des Moines":        ["50301", "50309", "50310", "50311", "50315"],
    "Cedar Rapids":      ["52401", "52402", "52403", "52404"],
    "Davenport":         ["52801", "52803", "52804", "52806"],
    "Wichita":           ["67201", "67202", "67203", "67204", "67206"],
    "Overland Park":     ["66061", "66062", "66063", "66204"],
    "Topeka":            ["66601", "66603", "66604", "66606"],
    "Little Rock":       ["72201", "72202", "72204", "72205"],
    "Fort Smith":        ["72901", "72903", "72904", "72908"],
    "Fayetteville":      ["72701", "72703", "72704"],
    "Jackson":           ["39201", "39202", "39203", "39204"],
    "Gulfport":          ["39501", "39503", "39507"],
    "Biloxi":            ["39530", "39531", "39532"],
    "Omaha":             ["68101", "68102", "68104", "68107", "68114"],
    "Lincoln":           ["68501", "68502", "68503", "68504"],
    "Albuquerque":       ["87101", "87102", "87104", "87106", "87110"],
    "Santa Fe":          ["87501", "87502", "87505", "87507"],
    "Las Cruces":        ["88001", "88003", "88004", "88005"],
    "Honolulu":          ["96801", "96813", "96814", "96816", "96817"],
    "Hilo":              ["96720", "96721", "96722"],
    "Kailua":            ["96734"],
    "Anchorage":         ["99501", "99502", "99503", "99504", "99507"],
    "Fairbanks":         ["99701", "99703", "99705", "99709"],
    "Juneau":            ["99801", "99802", "99803"],
    "Bellevue":          ["98004", "98005", "98006", "98007"],
}

street_names = [
    "Main St", "Oak Ave", "Maple Dr", "Cedar Ln", "Elm St", "Pine Rd",
    "Washington Blvd", "Park Ave", "Lake Dr", "River Rd", "Hill St",
    "Forest Way", "Sunset Blvd", "Sunrise Ave", "Valley Rd", "Spring St",
    "Meadow Ln", "Highland Ave", "Willow Way", "Birch St", "Cherry Ln",
    "Walnut St", "Chestnut Ave", "Poplar Dr", "Magnolia Blvd", "Ivy Ln",
    "Rosewood Dr", "Brookside Ave", "Lakeview Rd", "Hillcrest Dr",
]

def random_date(start_year=1955, end_year=2005):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def generate_record(customer_id: int):
    gender = random.choice(["Male", "Female"])
    if gender == "Male":
        first_name = random.choice(first_names_male)
    else:
        first_name = random.choice(first_names_female)
    
    last_name = random.choice(last_names)
    full_name = f"{first_name} {last_name}"
    
    birthday = random_date()
    
    # 2-4 hobbies per person
    num_hobbies = random.randint(2, 4)
    hobbies = ", ".join(random.sample(hobbies_pool, num_hobbies))
    
    # 1-3 personality traits per person
    num_personalities = random.randint(1, 3)
    personalities = ", ".join(random.sample(personalities_pool, num_personalities))
    
    marital_status = random.choice(marital_statuses)

    street_number = random.randint(100, 9999)
    street = random.choice(street_names)
    city, state = random.choice(city_state_pool)
    zip_code = random.choice(city_zips.get(city, ["00000"]))
    address = f"{street_number} {street}, {city}, {state} {zip_code}"

    return {
        "customer_id": f"CUST-{customer_id:05d}",
        "name": full_name,
        "gender": gender,
        "birthday": birthday.strftime("%Y-%m-%d"),
        "hobbies": hobbies,
        "personalities": personalities,
        "marital_status": marital_status,
        "address": address,
        "city": city,
        "state": state,
        "zip_code": zip_code,
    }

# Generate 5000 records
records = [generate_record(i) for i in range(1, 5001)]

output_file = "mock_customers.csv"
fieldnames = ["customer_id", "name", "gender", "birthday", "hobbies", "personalities", "marital_status", "address", "city", "state", "zip_code"]

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print(f"Generated {len(records)} records -> {output_file}")
