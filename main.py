import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")
VC_ID = 1582731114676617226

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot {bot.user} ON")
    for guild in bot.guilds:
        channel = guild.get_channel(VC_ID)
        if channel:
            try:
                await channel.connect()
                print(f"Masuk VC {channel.name}")
            except Exception as e:
                print(e)

bot.run(TOKEN)
