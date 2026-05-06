"""
👥 User Signup Script
=====================
Run this to add a new user to the flight alert system.
They'll receive a welcome email + alerts for their chosen cities.

Run:  python signup.py
"""

from data_manager import DataManager
from notification_manager import NotificationManager


def signup():
    print("=" * 55)
    print("  👥  Flight Alert System — User Signup")
    print("=" * 55)
    print()

    name = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip()

    print("\nAvailable cities:")
    print("  Tokyo, Paris, London, Bangkok, Dubai, Singapore, New York, Bali")
    print("  (Type 'all' to subscribe to all cities)")
    print()
    cities = input("Enter cities (comma separated): ").strip()

    print()
    data_manager = DataManager()
    notifier = NotificationManager()

    data_manager.add_user(name, email, cities)
    notifier.send_welcome(name, email, cities)

    print()
    print(f"🎉 {name} is now signed up! Welcome email sent to {email}.")
    print("=" * 55)


if __name__ == "__main__":
    signup()