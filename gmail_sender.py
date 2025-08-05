import os
import pickle
import base64
import re
from email.mime.text import MIMEText
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.send']
token_path = "token.pickle"
credentials = None
client_secret_file = "client_secret.json"

def gmail_login():
    creds = None

    if os.path.exists(token_path):
        with open(token_path, "rb") as token_file:
            creds = pickle.load(token_file)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            credentials.refresh(Request())
        else:
             flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES)
             creds = flow.run_local_server(port=0)

        with open(token_path, "wb") as token_file:
            pickle.dump(creds, token_file) 

    service = build('gmail', 'v1', credentials=creds)
    return service

service = gmail_login()

def send_mail(service, to_mail, subject, message_text):
    
    message = MIMEText(message_text)
    message["to"] = to_mail
    message["from"] = "me"
    message["subject"] = subject


    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    body = {"raw": raw}

    sent_messsage = service .users().messages().send(userId="me", body=body).execute()
    print("Email sent! Message ID:", sent_messsage["id"])


def is_valid_email(email):
    pattern = r"^[^@]+@[^@]+\.[^@]+$"
    return re.match(pattern, email) is not None


to_email = input("Enter recipient email: ")

if not is_valid_email(to_email):
    print("❌ Invalid email format. Please try again.")
else:
    subject = input("Enter subject: ")
    message = input("Enter message: ")
    send_mail(service, to_email, subject, message)
