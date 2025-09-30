import os
import discord
from discord.ext import commands
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

# Discord bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # If you want to use commands too
    await bot.process_commands(message)

    user_text = message.content.strip()

    try:
        response = model.generate_content(user_text)
        reply_text = response.text
    except Exception as e:
        reply_text = f"⚠️ Error: {e}"

    await message.channel.send(reply_text)

# Example command
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

if __name__ == "__main__":
    DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")  # Use the variable name, not the token itself
    if not DISCORD_TOKEN:
        raise ValueError("DISCORD_TOKEN environment variable not set.")
    bot.run(DISCORD_TOKEN)
