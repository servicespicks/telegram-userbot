# Telegram Userbot

A Telethon-based Telegram userbot with a lightweight HTTP health-check endpoint and a Bangladesh-time message schedule.

## Keep credentials private

The application reads these values from environment variables:

- `API_ID`
- `API_HASH`
- `SESSION_STRING`

Optional:
- `CHAT_ID` (defaults to the existing group ID configured for this project)
- `PORT` (defaults to `8080`)

**Never paste real credentials into `main.py`, `.env.example`, README files, or public GitHub commits.**

## Configure on Render

1. Open the Render Dashboard and select this Web Service.
2. Open **Environment**.
3. Add the variables `API_ID`, `API_HASH`, and `SESSION_STRING`, using the values from your newly generated Telegram credentials/session.
4. Optionally add `CHAT_ID` if you want to override the default group.
5. Save changes and redeploy/restart the service.

Render Environment variables are runtime secrets for this application. GitHub Actions Secrets are different: they are only exposed to GitHub Actions workflows, and this repository currently has no workflow that deploys or runs the userbot.

## Local development

Copy `.env.example` to `.env`, fill in your own values, and load them into your shell or use a dotenv loader. The real `.env` file is ignored by Git.

## Important security action

If a real Telegram session string or API hash was ever committed to a public repository, treat it as exposed. Revoke the exposed Telegram session from **Telegram → Settings → Devices**, then generate a fresh session and place only the new value in your hosting provider's Environment settings. Removing a secret from the latest file does not erase it from old Git history.
