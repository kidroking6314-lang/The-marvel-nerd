import os
from threading import Thread
import discord
from flask import Flask

app = Flask("")
@app.route("/")
def home():
    return "Marvel Nerd is alive!"

Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000))), daemon=True).start()

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content == "!ping":
        await message.channel.send("Pong!")

client.run(os.environ["DISCORD_TOKEN"])
