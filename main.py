"""
✈️  Intelligent Flight Price Alert System
=========================================
- Fetches destinations + price thresholds from Google Sheets
- Searches cheapest flights via SerpApi (Google Flights)
- Logs every price found to priceHistory sheet
- Sends personalized HTML email alerts to all subscribed users
- Multi-user: each user gets alerts only for their chosen cities

Run:  python main.py
"""

import os
from dotenv import load_dotenv
from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager

load_dotenv()

ORIGIN_CITY = os.getenv("ORIGIN_CITY", "Delhi")
ORIGIN_IATA = os.getenv("ORIGIN_IATA", "DEL")


def main():
    print("=" * 55)
    print("  ✈️   Intelligent Flight Price Alert System")
    print("=" * 55)

    data_manager = DataManager()
    flight_search = FlightSearch()
    notifier = NotificationManager()

    # ── Step 1: Load destinations from Google Sheets ──────────
    print("\n📊 Fetching destinations from Google Sheets...")
    destinations = data_manager.get_destinations()
    print(f"   Found {len(destinations)} destination(s).")

    # ── Step 2: Load users ────────────────────────────────────
    print("\n👥 Fetching subscribed users...")
    users = data_manager.get_users()
    print(f"   Found {len(users)} user(s).\n")

    if not users:
        print("⚠️  No users found in the users sheet. Add users and re-run.")
        return

    # ── Step 3: Search flights for each destination ───────────
    print(f"🛫 Searching for cheap flights from {ORIGIN_CITY} ({ORIGIN_IATA})...\n")

    deals_found = 0

    for dest in destinations:
        city = dest.get("city", "Unknown")
        iata = dest.get("iataCode", "N/A")
        threshold = int(dest.get("lowestPrice", 999999))

        print(f"  ➡️  {city} ({iata}) — threshold: ₹{threshold:,}")

        if iata == "N/A" or not iata:
            print(f"      ⚠️  Skipping — no IATA code.\n")
            continue

        flight = flight_search.search_flights(ORIGIN_IATA, iata)

        if flight is None:
            print(f"      😔 No flights found.\n")
            continue

        # Attach city name to flight dict for logging/emails
        flight["destination_city"] = city

        print(f"      💰 Cheapest: ₹{flight['price']:,} on {flight['out_date']} via {flight['airline']}")

        # ── Always log to price history ────────────────────────
        data_manager.log_price(flight)

        # ── Send alerts if below threshold ────────────────────
        if flight["price"] < threshold:
            saving = threshold - flight["price"]
            print(f"      🎉 DEAL! Saving ₹{saving:,} — alerting users...")

            for user in users:
                user_name = user.get("name", "Traveller")
                user_email = user.get("email", "")
                user_cities = [c.strip().lower() for c in user.get("cities", "").split(",")]

                # Only alert if user subscribed to this city
                if city.lower() in user_cities or "all" in user_cities:
                    notifier.send_alert(
                        flight=flight,
                        threshold=threshold,
                        recipient_email=user_email,
                        recipient_name=user_name,
                    )
                    deals_found += 1
        else:
            print(f"      📈 Above threshold — no alert sent.")

        print()

    # ── Step 4: Summary ───────────────────────────────────────
    print("=" * 55)
    if deals_found:
        print(f"  🎊 Done! {deals_found} alert(s) sent — check your inboxes!")
    else:
        print("  😴 No deals today. Prices logged. Run again tomorrow!")
    print("=" * 55)


if __name__ == "__main__":
    main()