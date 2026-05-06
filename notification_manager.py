import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")


class NotificationManager:

    def _build_html(self, flight: dict, threshold: int, recipient_name: str) -> str:
        city = flight.get("destination_city", flight["destination"])
        return f"""
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f4f6f8; padding: 30px;">
            <div style="max-width: 600px; margin: auto; background: white; border-radius: 12px;
                        box-shadow: 0 4px 12px rgba(0,0,0,0.1); overflow: hidden;">

                <!-- Header -->
                <div style="background: linear-gradient(135deg, #1a73e8, #0d47a1); padding: 30px; text-align: center;">
                    <h1 style="color: white; margin: 0; font-size: 28px;">✈️ Flight Deal Found!</h1>
                    <p style="color: #cce0ff; margin: 8px 0 0;">Hey {recipient_name}, your price alert has been triggered!</p>
                </div>

                <!-- Main content -->
                <div style="padding: 30px;">
                    <div style="text-align: center; margin-bottom: 24px;">
                        <span style="font-size: 48px; font-weight: bold; color: #1a73e8;">
                            ₹{flight['price']:,}
                        </span>
                        <p style="color: #888; margin: 4px 0;">Round Trip · Per Person</p>
                        <p style="color: #43a047; font-weight: bold; margin: 4px 0;">
                            🎉 ₹{threshold - flight['price']:,} below your target price!
                        </p>
                    </div>

                    <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">

                    <table style="width: 100%; border-collapse: collapse;">
                        <tr>
                            <td style="padding: 10px; color: #555;">🛫 From</td>
                            <td style="padding: 10px; font-weight: bold;">{flight['origin']} (Delhi)</td>
                        </tr>
                        <tr style="background: #f9f9f9;">
                            <td style="padding: 10px; color: #555;">🛬 To</td>
                            <td style="padding: 10px; font-weight: bold;">{city} ({flight['destination']})</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; color: #555;">📅 Departure</td>
                            <td style="padding: 10px; font-weight: bold;">{flight['out_date']}</td>
                        </tr>
                        <tr style="background: #f9f9f9;">
                            <td style="padding: 10px; color: #555;">📅 Return</td>
                            <td style="padding: 10px; font-weight: bold;">{flight['return_date']}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; color: #555;">🏢 Airline</td>
                            <td style="padding: 10px; font-weight: bold;">{flight['airline']}</td>
                        </tr>
                        <tr style="background: #f9f9f9;">
                            <td style="padding: 10px; color: #555;">⏱️ Duration</td>
                            <td style="padding: 10px; font-weight: bold;">{flight['duration']} mins</td>
                        </tr>
                    </table>

                    <div style="text-align: center; margin-top: 28px;">
                        <a href="https://www.google.com/flights"
                           style="background: #1a73e8; color: white; padding: 14px 32px;
                                  border-radius: 8px; text-decoration: none; font-size: 16px;
                                  font-weight: bold; display: inline-block;">
                            🔍 Search on Google Flights
                        </a>
                    </div>
                </div>

                <!-- Footer -->
                <div style="background: #f4f6f8; padding: 16px; text-align: center; color: #aaa; font-size: 12px;">
                    Sent by your Intelligent Flight Price Alert System 🤖
                </div>
            </div>
        </body>
        </html>
        """

    def send_alert(self, flight: dict, threshold: int, recipient_email: str = None, recipient_name: str = "Traveller"):
        """Send a beautifully formatted HTML email alert for a cheap flight."""
        city = flight.get("destination_city", flight["destination"])
        to_email = recipient_email or SMTP_EMAIL
        subject = f"✈️ Deal Alert! Delhi → {city} for ₹{flight['price']:,}"
        html_body = self._build_html(flight, threshold, recipient_name)

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = SMTP_EMAIL
        msg["To"] = to_email
        msg.attach(MIMEText(html_body, "html"))

        try:
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as connection:
                connection.ehlo()
                connection.starttls()
                connection.login(SMTP_EMAIL, SMTP_PASSWORD)
                connection.sendmail(SMTP_EMAIL, to_email, msg.as_string())
            print(f"  📧 Email sent to {recipient_name} ({to_email}) for {city}!")
        except Exception as e:
            print(f"  ❌ Failed to send email to {to_email}: {e}")

    def send_welcome(self, name: str, email: str, cities: str):
        """Send a welcome email to a newly signed up user."""
        subject = "✈️ You're signed up for Flight Price Alerts!"
        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f4f6f8; padding: 30px;">
            <div style="max-width: 600px; margin: auto; background: white; border-radius: 12px;
                        box-shadow: 0 4px 12px rgba(0,0,0,0.1); overflow: hidden;">
                <div style="background: linear-gradient(135deg, #1a73e8, #0d47a1); padding: 30px; text-align: center;">
                    <h1 style="color: white; margin: 0;">✈️ Welcome aboard, {name}!</h1>
                    <p style="color: #cce0ff; margin: 8px 0 0;">You're now signed up for flight price alerts</p>
                </div>
                <div style="padding: 30px;">
                    <p style="font-size: 16px; color: #333;">Hi <strong>{name}</strong>,</p>
                    <p style="color: #555;">You'll now receive alerts whenever we find cheap flights from <strong>Delhi</strong> to your chosen destinations:</p>
                    <div style="background: #f0f7ff; border-left: 4px solid #1a73e8; padding: 16px; border-radius: 4px; margin: 20px 0;">
                        <strong>Your destinations:</strong><br>
                        {cities.replace(',', ' · ')}
                    </div>
                    <p style="color: #888; font-size: 14px;">We check prices daily and only alert you when we find a genuine deal below your threshold. Happy travels! 🌍</p>
                </div>
                <div style="background: #f4f6f8; padding: 16px; text-align: center; color: #aaa; font-size: 12px;">
                    Sent by your Intelligent Flight Price Alert System 🤖
                </div>
            </div>
        </body>
        </html>
        """
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = SMTP_EMAIL
        msg["To"] = email
        msg.attach(MIMEText(html_body, "html"))

        try:
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as connection:
                connection.ehlo()
                connection.starttls()
                connection.login(SMTP_EMAIL, SMTP_PASSWORD)
                connection.sendmail(SMTP_EMAIL, email, msg.as_string())
            print(f"  📧 Welcome email sent to {name} ({email})!")
        except Exception as e:
            print(f"  ❌ Failed to send welcome email: {e}")