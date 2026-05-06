import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

SHEETY_PRICES_URL = os.getenv("SHEETY_PRICES_URL")
SHEETY_USERS_URL = os.getenv("SHEETY_USERS_URL")
SHEETY_HISTORY_URL = os.getenv("SHEETY_HISTORY_URL")


class DataManager:
    def __init__(self):
        self.destination_data = []
        self.users = []

    # ── Destinations ──────────────────────────────────────────
    def get_destinations(self):
        response = requests.get(url=SHEETY_PRICES_URL)
        response.raise_for_status()
        self.destination_data = response.json()["prices"]
        return self.destination_data

    # ── Users ─────────────────────────────────────────────────
    def get_users(self):
        response = requests.get(url=SHEETY_USERS_URL)
        response.raise_for_status()
        self.users = response.json().get("users", [])
        return self.users

    def add_user(self, name: str, email: str, cities: str):
        payload = {"user": {"name": name, "email": email, "cities": cities}}
        response = requests.post(url=SHEETY_USERS_URL, json=payload)
        response.raise_for_status()
        print(f"  ✅ User {name} ({email}) added successfully!")

    # ── Price History ─────────────────────────────────────────
    def log_price(self, flight: dict):
        payload = {
            "pricehistory": {
                "city": flight.get("destination_city", flight["destination"]),
                "iataCode": flight["destination"],
                "price": flight["price"],
                "date": datetime.now().strftime("%d %b %Y %H:%M"),
                "outDate": flight["out_date"],
                "returnDate": flight["return_date"],
                "airline": flight["airline"],
            }
        }
        try:
            response = requests.post(url=SHEETY_HISTORY_URL, json=payload)
            response.raise_for_status()
            print(f"  📊 Price logged to history sheet.")
        except Exception as e:
            print(f"  ⚠️  Could not log price history: {e}")

    def get_price_history(self):
        response = requests.get(url=SHEETY_HISTORY_URL)
        response.raise_for_status()
        return response.json().get("priceHistory", [])