import os
import resend

resend.api_key = os.environ["RESEND_API_KEY"]


def send_email():
    params: resend.Emails.SendParams = {
        "from": "MythCoders <onboarding@resend.dev>",
        "to": ["connect.mythcoders@gmail.com"],
        "subject": "Hello from MythCoders",
        "html": "<strong>It works! Welcome to MythCoders</strong>",
    }

    email = resend.Emails.send(params)
    print(email)


if __name__ == "__main__":
    send_email()
