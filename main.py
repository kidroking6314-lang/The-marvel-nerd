import os
from threading import Thread
import discord
from flask import Flask

app = Flask("")

@app.route("/")
def home():
    return "Marvel Nerd is alive!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.strip() == "!ping":
        await message.channel.send("Pong! Marvel Nerd is online.")

Thread(target=run_web, daemon=True).start()
client.run(os.environ["DISCORD_TOKEN"])
