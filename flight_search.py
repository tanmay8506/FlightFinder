import requests
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")
SERPAPI_URL = "https://serpapi.com/search"


class FlightSearch:
    def __init__(self):
        self.api_key = SERPAPI_KEY

    def get_iata_code(self, city_name: str) -> str:
        """
        Search for IATA airport code using SerpApi Google Flights.
        Returns the first IATA code found for the city.
        """
        params = {
            "engine": "google_flights",
            "departure_id": "DEL",       # dummy origin needed by the API
            "arrival_id": city_name,     # city name — SerpApi resolves it
            "outbound_date": (datetime.today() + timedelta(days=30)).strftime("%Y-%m-%d"),
            "currency": "INR",
            "hl": "en",
            "api_key": self.api_key,
            "type": "2",                 # one-way, just to get airport info
        }

        try:
            response = requests.get(SERPAPI_URL, params=params)
            response.raise_for_status()
            data = response.json()

            # SerpApi returns airport info in airports key
            airports = data.get("airports", [])
            for group in airports:
                for airport in group.get("arrival", []):
                    iata = airport.get("id", "")
                    if iata:
                        return iata
        except Exception as e:
            print(f"  ⚠️  Could not resolve IATA for {city_name}: {e}")

        return "N/A"

    def search_flights(self, origin_iata: str, destination_iata: str) -> dict | None:
        """
        Search cheapest round-trip flights from origin to destination
        departing within the next 6 months, returning within 1–28 days.
        Returns dict with flight info or None if nothing found.
        """
        today = datetime.today()
        results = []

        # Check flights for the next 6 months (check every 2 weeks)
        for weeks_ahead in range(4, 14, 4):
            depart_date = today + timedelta(weeks=weeks_ahead)
            return_date = depart_date + timedelta(days=7)

            params = {
                "engine": "google_flights",
                "departure_id": origin_iata,
                "arrival_id": destination_iata,
                "outbound_date": depart_date.strftime("%Y-%m-%d"),
                "return_date": return_date.strftime("%Y-%m-%d"),
                "currency": "INR",
                "hl": "en",
                "api_key": self.api_key,
                "type": "1",             # round-trip
            }

            try:
                response = requests.get(SERPAPI_URL, params=params)
                response.raise_for_status()
                data = response.json()

                best = data.get("best_flights", [])
                other = data.get("other_flights", [])
                all_flights = best + other

                if all_flights:
                    cheapest = min(all_flights, key=lambda x: x.get("price", float("inf")))
                    price = cheapest.get("price")
                    if price:
                        results.append({
                            "price": price,
                            "origin": origin_iata,
                            "destination": destination_iata,
                            "out_date": depart_date.strftime("%d %b %Y"),
                            "return_date": return_date.strftime("%d %b %Y"),
                            "airline": cheapest.get("flights", [{}])[0].get("airline", "Unknown"),
                            "duration": cheapest.get("total_duration", "N/A"),
                        })

            except Exception as e:
                print(f"  ⚠️  Error searching {origin_iata}→{destination_iata} on {depart_date.strftime('%Y-%m-%d')}: {e}")
                continue

        if results:
            return min(results, key=lambda x: x["price"])

        return None