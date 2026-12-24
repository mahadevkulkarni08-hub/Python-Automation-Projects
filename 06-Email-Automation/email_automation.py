"""Send an email through Gmail SMTP using environment variables.

Set GMAIL_ADDRESS, GMAIL_APP_PASSWORD, and MAIL_RECEIVER before running.
Never hard-code credentials or commit them to GitHub.
"""

import os
import argparse
import smtplib
from email.message import EmailMessage


def send_email(sender: str, app_password: str, receiver: str,
               subject: str, body: str) -> None:
    message = EmailMessage()
    message["From"] = sender
    message["To"] = receiver
    message["Subject"] = subject
    message.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(message)


def main():
    parser = argparse.ArgumentParser(description="Send an email using Gmail SMTP")
    parser.add_argument("--subject", default="Test email from Python")
    parser.add_argument("--body", default="Hello, this email was sent using Python automation.")
    args = parser.parse_args()

    sender = os.getenv("GMAIL_ADDRESS")
    password = os.getenv("GMAIL_APP_PASSWORD")
    receiver = os.getenv("MAIL_RECEIVER")

    missing = [
        name for name, value in (
            ("GMAIL_ADDRESS", sender),
            ("GMAIL_APP_PASSWORD", password),
            ("MAIL_RECEIVER", receiver),
        ) if not value
    ]
    if missing:
        parser.error("Set these environment variables first: " + ", ".join(missing))

    try:
        send_email(sender, password, receiver, args.subject, args.body)
        print("Email sent successfully.")
    except (OSError, smtplib.SMTPException) as error:
        parser.error(f"Email could not be sent: {error}")


if __name__ == "__main__":
    main()
