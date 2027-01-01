import os
import time
from datetime import datetime, timezone, timedelta
from telethon import TelegramClient
from telethon.sessions import StringSession
from threading import Thread
from flask import Flask

# Runtime credentials are read from the hosting provider's environment.
# Never place real credentials in this file or commit them to GitHub.
def required_env(name):
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

API_ID = int(required_env("API_ID"))
API_HASH = required_env("API_HASH")
SESSION_STRING = required_env("SESSION_STRING")
CHAT_ID = int(os.getenv("CHAT_ID", "-1004447970911"))

# Keep the existing Bangladesh-time schedule.
BD_OFFSET = timezone(timedelta(hours=6))
MESSAGES_SCHEDULE = [
    {"time": "12:10", "text": "/like bd 9724180089"},
    {"time": "14:12", "text": "/like bd 2247436479"},
    {"time": "14:14", "text": "/like bd 10291533820"},
    {"time": "14:16", "text": "/like bd 7266770972"},
    {"time": "14:18", "text": "/likes 7266770972"},
    {"time": "14:20", "text": "/likes 10291533820"}
]

# Lightweight health-check web server (for hosting platforms).
app = Flask(__name__)

@app.route("/")
def home():
    return "Telegram Userbot is running."

def run_flask():
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

async def telegram_main():
    await client.start()
    print("Telegram userbot connected.")
    await client.send_message(CHAT_ID, "Userbot is online.")

    last_checked_minute = ""
    while True:
        current_minute = datetime.now(BD_OFFSET).strftime("%H:%M")

        if current_minute != last_checked_minute:
            for item in MESSAGES_SCHEDULE:
                if item["time"] == current_minute:
                    await client.send_message(CHAT_ID, item["text"])
                    now_bd = datetime.now(BD_OFFSET).strftime("%H:%M:%S")
                    print(f"[{now_bd} BD] Message sent: {item['text']}")
            last_checked_minute = current_minute

        await asyncio.sleep(10)

if __name__ == "__main__":
    import asyncio

    # Keep the health server in the background.
    web_thread = Thread(target=run_flask, daemon=True)
    web_thread.start()

    with client:
        client.loop.run_until_complete(telegram_main())
