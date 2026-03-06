# VoyageX — Multi-Modal Travel Booking Platform

A full-stack travel booking app built with **Python + Flask** (backend) and a creative dark-themed frontend. Supports Buses, Trains, and Flights — inspired by RedBus, extended to all travel modes.

---

## 🚀 Features

### Travel Modes
- 🚌 **Buses** — Multiple operators (VRL, Neeta, Paulo etc.), Volvo AC, Sleeper, Semi-Sleeper
- 🚆 **Trains** — Rajdhani, Shatabdi, Vande Bharat, Humsafar + class-wise pricing (SL/3A/2A/1A)
- ✈️ **Flights** — IndiGo, Air India, Vistara, SpiceJet + stops info + cabin class

### Core Functionality
- ✅ City autocomplete search
- ✅ Real-time search results via REST API
- ✅ Smart filtering (price, departure time, rating)
- ✅ Sorting (price, departure, rating, duration)
- ✅ Multi-passenger booking form
- ✅ Booking confirmation with PNR generation
- ✅ Responsive design

### Design
- Dark, futuristic UI with purple/teal/electric color palette
- Animated hero section with floating orbs & grid overlay
- Smooth card hover effects, animated transitions
- Syne + DM Sans typography for a premium feel

---

## 🛠️ Setup & Run

### Prerequisites
- Python 3.8+
- Flask (`pip install flask`)

### Install & Run
```bash
cd travelapp
pip install flask
python app.py
```

Open: **http://localhost:5000**

---

## 📁 Project Structure

```
travelapp/
├── app.py                  # Flask backend (routes + data generation)
├── templates/
│   ├── base.html           # Base layout with nav
│   ├── index.html          # Homepage with search widget
│   ├── search.html         # Results page with filters
│   └── booking.html        # Booking + payment form
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Homepage |
| GET | `/search` | Search results page |
| GET | `/api/search` | JSON search API |
| GET | `/api/cities` | City autocomplete |
| GET | `/booking/<type>/<id>` | Booking page |
| POST | `/api/book` | Confirm booking |

### Search API Query Params
```
/api/search?type=bus&source=Mumbai&destination=Delhi&date=2024-12-01&sort=price
```
- `type`: bus | train | flight
- `source`: City name
- `destination`: City name
- `date`: YYYY-MM-DD
- `sort`: price | departure | rating | duration

---

## 🎨 Design Philosophy

The UI follows a **dark retro-futuristic** aesthetic:
- Deep void backgrounds with subtle purple glow
- Electric purple + teal accent system
- CSS-only animations (float, glow, shimmer)
- Grid overlay with radial gradient masking
- Glassmorphism panels with backdrop blur
