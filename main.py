import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio

# Import our custom classes
from weather_service import OpenMeteoProvider
from bot_cogs import setup as setup_weather_cog

def main():
    # 1. Load Configuration
    load_dotenv()
    token = os.getenv('DISCORD_TOKEN')
    
    if not token:
        raise ValueError("No DISCORD_TOKEN found in .env file")

    # 2. Configure Discord Intents
    intents = discord.Intents.default()
    intents.message_content = True
    
    # 3. Instantiate the Bot
    bot = commands.Bot(command_prefix='!', intents=intents)

    @bot.event
    async def on_ready():
        print(f'System Online: Logged in as {bot.user.name}')

    # 4. Dependency Injection & Cog Setup
    async def load_cogs():
        # We can easily swap out OpenMeteoProvider for another class later
        weather_provider = OpenMeteoProvider() 
        await setup_weather_cog(bot, weather_provider)

    # Run the setup and start the bot
    asyncio.run(load_cogs())
    bot.run(token)

if __name__ == '__main__':
    main()