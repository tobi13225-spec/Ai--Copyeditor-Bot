# Telegram Rewrite Bot

A bot that takes any English text and replies with 3 rewritten versions:
clearer, more professional, and polished.

## 1. Get a Telegram Bot Token (if you don't have one)

1. Open Telegram and search for **@BotFather**
2. Send `/newbot`
3. Choose a name (e.g. "Rewrite Helper") and a username ending in `bot` (e.g. `my_rewrite_bot`)
4. BotFather will reply with a token that looks like:
   `123456789:AAExampleTokenXXXXXXXXXXXXXXXXXXXXX`
5. Save that token — this is your `TELEGRAM_BOT_TOKEN`

## 2. Get an Anthropic API Key (if you don't have one)

1. Go to https://console.anthropic.com
2. Sign up / log in
3. Go to **API Keys** in the settings and create a new key
4. Save it — this is your `ANTHROPIC_API_KEY`
   (Note: this requires API credits/billing set up on your Anthropic account —
   separate from a claude.ai subscription)

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Set your environment variables

On Mac/Linux:
```bash
export TELEGRAM_BOT_TOKEN="your_telegram_token_here"
export ANTHROPIC_API_KEY="your_anthropic_key_here"
```

On Windows (PowerShell):
```powershell
$env:TELEGRAM_BOT_TOKEN="your_telegram_token_here"
$env:ANTHROPIC_API_KEY="your_anthropic_key_here"
```

## 5. Run the bot

```bash
python bot.py
```

Then open Telegram, find your bot by its username, and send it any text.
It will reply with 3 rewritten versions.

## Notes

- This uses "long polling," so the bot only responds while `bot.py` is running
  on your machine or a server. For 24/7 uptime, deploy it to a small server or
  a host like Railway, Render, or a VPS, and keep the process running
  (e.g. with `pm2`, `systemd`, or `screen`).
- You can tweak the rewrite styles by editing the `SYSTEM_PROMPT` in `bot.py`.
