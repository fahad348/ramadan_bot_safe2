import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from datetime import date
from flask import Flask
from threading import Thread

# Load token
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Ramadan date
RAMADAN_DATE = date(2026, 2, 18)

# Intents (CRITICAL)
intents = discord.Intents.default()
intents.message_content = True
client = commands.Bot(command_prefix="!", intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if "رمضان" in message.content:
        today = date.today()
        days_left = (RAMADAN_DATE - today).days

        if days_left > 0:
            reply = f"🌙 باقي **{days_left}** يوم على رمضان 2026"
        elif days_left == 0:
            reply = "🌙 اليوم أول يوم رمضان! رمضان مبارك 🤍"
        else:
            reply = "🌙 رمضان 2026 قد انتهى، تقبل الله منا ومنكم"

        await message.channel.send(reply)

    await client.process_commands(message)

# Keep-alive for Railway
app = Flask("")

@app.route("/")
def home():
    return "Bot is alive"

def run():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

Thread(target=run).start()

client.run(TOKEN)
