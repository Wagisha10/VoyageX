from flask import Flask, render_template, request, jsonify, session
import json
import random
from datetime import datetime, timedelta
import uuid

app = Flask(__name__)
app.secret_key = 'voyageX_secret_2024'

# ─── Seed Data ────────────────────────────────────────────────────────────────

CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata",
    "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow",
    "Kochi", "Goa", "Bhopal", "Chandigarh", "Surat"
]

BUS_OPERATORS = [
    {"name": "VRL Travels", "rating": 4.5, "type": "Volvo A/C Sleeper"},
    {"name": "RedBus Express", "rating": 4.2, "type": "Non-A/C Seater"},
    {"name": "Neeta Tours", "rating": 4.7, "type": "Volvo Multi-Axle"},
    {"name": "Orange Travels", "rating": 4.3, "type": "A/C Semi-Sleeper"},
    {"name": "SRS Travels", "rating": 4.1, "type": "Sleeper Luxury"},
    {"name": "Paulo Travels", "rating": 4.6, "type": "Volvo B9R"},
    {"name": "Intercity Express", "rating": 4.0, "type": "Non-A/C Sleeper"},
]

TRAIN_NAMES = [
    {"name": "Rajdhani Express", "code": "12301", "type": "Superfast"},
    {"name": "Shatabdi Express", "code": "12001", "type": "Superfast"},
    {"name": "Duronto Express", "code": "12213", "type": "Superfast"},
    {"name": "Humsafar Express", "code": "12595", "type": "Premium"},
    {"name": "Tejas Express", "code": "82501", "type": "Premium"},
    {"name": "Vande Bharat", "code": "22435", "type": "Semi-High Speed"},
    {"name": "Garib Rath", "code": "12909", "type": "Economy"},
]

AIRLINES = [
    {"name": "IndiGo", "code": "6E", "rating": 4.3},
    {"name": "Air India", "code": "AI", "rating": 4.1},
    {"name": "SpiceJet", "code": "SG", "rating": 3.9},
    {"name": "Vistara", "code": "UK", "rating": 4.6},
    {"name": "GoFirst", "code": "G8", "rating": 3.8},
    {"name": "AirAsia India", "code": "I5", "rating": 4.0},
]

AMENITIES_BUS = ["WiFi", "Charging Point", "Blanket", "Water Bottle", "Snacks", "Reading Light", "Movie Screen"]
AMENITIES_TRAIN = ["Pantry Car", "AC Coaches", "Bedroll", "WiFi", "Charging Points", "Bio Toilets"]
AMENITIES_FLIGHT = ["Meal", "In-flight Entertainment", "Extra Legroom", "Priority Boarding", "Lounge Access"]

def generate_time():
    hour = random.randint(0, 23)
    minute = random.choice([0, 15, 30, 45])
    return f"{hour:02d}:{minute:02d}"

def calc_arrival(dep_time, duration_hrs):
    dep = datetime.strptime(dep_time, "%H:%M")
    arr = dep + timedelta(hours=duration_hrs)
    return arr.strftime("%H:%M"), "+" + str(int(duration_hrs // 24)) + "d" if duration_hrs >= 24 else ""

def generate_buses(source, destination, date, count=8):
    buses = []
    for i in range(count):
        op = random.choice(BUS_OPERATORS)
        dep = generate_time()
        dur = round(random.uniform(4, 18), 1)
        arr, day_label = calc_arrival(dep, dur)
        price = random.randint(350, 2500)
        seats = random.randint(1, 42)
        amenities = random.sample(AMENITIES_BUS, random.randint(3, 6))
        buses.append({
            "id": str(uuid.uuid4())[:8],
            "operator": op["name"],
            "type": op["type"],
            "rating": op["rating"],
            "departure": dep,
            "arrival": arr,
            "day_label": day_label,
            "duration": f"{int(dur)}h {int((dur%1)*60)}m",
            "price": price,
            "seats_available": seats,
            "amenities": amenities,
            "source": source,
            "destination": destination,
            "date": date,
            "travel_type": "bus"
        })
    return sorted(buses, key=lambda x: x["price"])

def generate_trains(source, destination, date, count=6):
    trains = []
    for i in range(count):
        train = random.choice(TRAIN_NAMES)
        dep = generate_time()
        dur = round(random.uniform(3, 36), 1)
        arr, day_label = calc_arrival(dep, dur)
        classes = {
            "SL": random.randint(150, 600),
            "3A": random.randint(400, 1200),
            "2A": random.randint(700, 2000),
            "1A": random.randint(1500, 4000),
        }
        amenities = random.sample(AMENITIES_TRAIN, random.randint(3, 5))
        trains.append({
            "id": str(uuid.uuid4())[:8],
            "name": train["name"],
            "code": train["code"],
            "type": train["type"],
            "departure": dep,
            "arrival": arr,
            "day_label": day_label,
            "duration": f"{int(dur)}h {int((dur%1)*60)}m",
            "classes": classes,
            "price": min(classes.values()),
            "seats_available": random.randint(0, 200),
            "amenities": amenities,
            "source": source,
            "destination": destination,
            "date": date,
            "travel_type": "train"
        })
    return sorted(trains, key=lambda x: x["price"])

def generate_flights(source, destination, date, count=6):
    flights = []
    for i in range(count):
        airline = random.choice(AIRLINES)
        dep = generate_time()
        dur = round(random.uniform(1, 4), 1)
        arr, day_label = calc_arrival(dep, dur)
        price = random.randint(2500, 18000)
        amenities = random.sample(AMENITIES_FLIGHT, random.randint(2, 4))
        stops = random.choices([0, 1, 2], weights=[60, 30, 10])[0]
        flights.append({
            "id": str(uuid.uuid4())[:8],
            "airline": airline["name"],
            "code": airline["code"] + str(random.randint(100, 999)),
            "iata": airline["code"],
            "rating": airline["rating"],
            "departure": dep,
            "arrival": arr,
            "day_label": day_label,
            "duration": f"{int(dur)}h {int((dur%1)*60)}m",
            "price": price,
            "stops": stops,
            "stop_label": "Non-stop" if stops == 0 else f"{stops} Stop{'s' if stops > 1 else ''}",
            "seats_available": random.randint(1, 50),
            "amenities": amenities,
            "cabin": random.choice(["Economy", "Business"]),
            "source": source,
            "destination": destination,
            "date": date,
            "travel_type": "flight"
        })
    return sorted(flights, key=lambda x: x["price"])

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html', cities=CITIES)

@app.route('/search')
def search():
    travel_type = request.args.get('type', 'bus')
    source = request.args.get('source', '')
    destination = request.args.get('destination', '')
    date = request.args.get('date', '')
    return render_template('search.html', cities=CITIES,
                           travel_type=travel_type, source=source,
                           destination=destination, date=date)

@app.route('/api/search')
def api_search():
    travel_type = request.args.get('type', 'bus')
    source = request.args.get('source', '')
    destination = request.args.get('destination', '')
    date = request.args.get('date', '')
    sort_by = request.args.get('sort', 'price')
    
    if not source or not destination or not date:
        return jsonify({"error": "Missing parameters"}), 400
    
    if travel_type == 'bus':
        results = generate_buses(source, destination, date)
    elif travel_type == 'train':
        results = generate_trains(source, destination, date)
    elif travel_type == 'flight':
        results = generate_flights(source, destination, date)
    else:
        return jsonify({"error": "Invalid type"}), 400
    
    if sort_by == 'price':
        results.sort(key=lambda x: x['price'])
    elif sort_by == 'departure':
        results.sort(key=lambda x: x['departure'])
    elif sort_by == 'rating':
        results.sort(key=lambda x: x.get('rating', 0), reverse=True)
    elif sort_by == 'duration':
        results.sort(key=lambda x: x['duration'])
    
    return jsonify({"results": results, "count": len(results)})

@app.route('/api/cities')
def api_cities():
    q = request.args.get('q', '').lower()
    filtered = [c for c in CITIES if q in c.lower()]
    return jsonify(filtered)

@app.route('/booking/<travel_type>/<item_id>')
def booking(travel_type, item_id):
    return render_template('booking.html', travel_type=travel_type, item_id=item_id)

@app.route('/api/book', methods=['POST'])
def api_book():
    data = request.json
    booking_id = "VX" + str(random.randint(100000, 999999))
    return jsonify({
        "success": True,
        "booking_id": booking_id,
        "message": "Booking confirmed!",
        "pnr": booking_id
    })

if __name__ == '__main__':
    app.run(debug=True, port=5003)
