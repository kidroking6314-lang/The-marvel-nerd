import os
import discord
from discord import app_commands
from discord.ext import commands

# Intents setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Your #the-avengers-news Channel ID
AVENGERS_CHANNEL_ID = 1582058858921066597


@bot.event
async def on_ready():
  print(f"Logged in as {bot.user}")
  try:
    synced = await bot.tree.sync()
    print(f"Synced {len(synced)} command(s)")
  except Exception as e:
    print(f"Sync error: {e}")


@bot.tree.command(
    name="marvel", description="Live breaking report from the Marvel Multiverse"
)
async def marvel(interaction: discord.Interaction):
  # Restrict to #the-avengers-news only
  if interaction.channel_id != AVENGERS_CHANNEL_ID:
    await interaction.response.send_message(
        "Hold up, True Believer! This desk only broadcasts in"
        f" <#{AVENGERS_CHANNEL_ID}>.",
        ephemeral=True,
    )
    return

  await interaction.response.send_message(
      "🚨 **BREAKING FROM EARTH-616:** Live on the scene and yeah… Marvel is"
      " **gutted**! Grab your vibranium shields, check the multiverse leaks,"
      " and brace for impact. Reporting live—True Believer out! 🎙️🕸️"
  )


# Run using your Render environment variable (change 'DISCORD_TOKEN' if yours is named differently)
bot.run(os.environ["DISCORD_TOKEN"])
