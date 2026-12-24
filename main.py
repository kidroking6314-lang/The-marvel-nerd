import os
import threading
import discord
from flask import Flask

app = Flask(__name__)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@app.route("/")
def home():
    return "Bot is running", 200


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")


def run_bot():
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("Missing DISCORD_TOKEN environment variable")
    client.run(token)


threading.Thread(target=run_bot, daemon=True).start()
