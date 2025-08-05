# 📧 Terminal Gmail Email Sender

This is a **terminal-based Python app** that allows you to send emails using your Gmail account via the **Gmail API**.  
Just enter the recipient's email address, subject, and message – and the email is sent straight from your terminal! 🚀

## ⚙️ Features
- ✅ Gmail API Authentication (OAuth2)
- ✅ Terminal input for recipient, subject, and message
- ✅ Email format validation using regex
- ✅ Saves token for future runs (no need to log in again)
- ✅ Simple, clean, and effective

## 🔐 Requirements
- Python 3.x
- Google Cloud Project with Gmail API enabled
- A `client_secret.json` file downloaded from your Google Cloud Console

## How It Works
1. On first run, the script opens a browser to authenticate your Gmail account.
2. It stores credentials in a file called token.pickle so you don’t have to authenticate again.
3. You enter the recipient's email, subject, and message in the terminal.
4. The app sends the email using the Gmail API and shows the Message ID when successful.

### Install dependencies:
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib

## Notes
- If your token.pickle gets deleted, you'll need to log in again.
- This project uses the drive.file scope, meaning it can only see/edit files created by this app.
- Do not rename client_secret.json unless you also change the name in main.py.

## What I Learned
- How Gmail OAuth2 login works
- Managing tokens with pickle
- Encoding and sending messages via Gmail API
- Regex for validating email format
- Working with external APIs in Python

## Author's Note
This project is part of my journey to learn APIs, automation, and functional Python apps.
I was guided by ChatGPT (Luna) who explained and walked me through the Gmail API step-by-step.

I did not create this alone, and I’m proud of what I’ve learned and built.

## License
This project is licensed for educational and personal use. You may fork or modify it freely for learning purposes.

---
Made by Iyendo Daniel Okeoghene