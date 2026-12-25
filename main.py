import os
import threading
import discord
from discord.ext import commands
from flask import Flask

# 1. Flask keep-alive server so Render's free Web Service sees an open port
app = Flask(__name__)


@app.route("/")
def home():
    return "Bot is running and alive!"


def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


# 2. Discord bot setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
synced_once = False


@bot.event
async def on_ready():
    global synced_once
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    if not synced_once:
        try:
            synced = await bot.tree.sync()
            synced_once = True
            print(f"Synced {len(synced)} slash command(s).")
        except Exception as e:
            print(f"Failed to sync slash commands: {e}")


@bot.tree.command(name="marvel", description="Get Marvel updates and theory discussions!")
async def marvel(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Welcome to the Marvel channel! Check out the latest Avengers: Doomsday and Secret Wars theories here."
    )


if __name__ == "__main__":
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise ValueError("DISCORD_TOKEN environment variable not set!")

    bot.run(token)
