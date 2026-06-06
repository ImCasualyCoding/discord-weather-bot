import discord
from discord.ext import commands
from weather_service import WeatherProvider

class WeatherCog(commands.Cog):
    """A Cog that handles weather-related Discord commands."""
    
    def __init__(self, bot: commands.Bot, weather_service: WeatherProvider):
        self.bot = bot
        self.weather_service = weather_service
        # Default coordinates for Boynton Beach
        self.default_lat = 26.5318
        self.default_lon = -80.0905
        self.default_city = "Boynton Beach"

    @commands.command(name='weather')
    async def weather(self, ctx):
        """Fetches the weather and pings the server."""
        weather_data = self.weather_service.get_current_weather(
            self.default_lat, self.default_lon
        )
        
        message = f"@everyone The weather in {self.default_city} is {weather_data}"
        await ctx.send(message)

async def setup(bot: commands.Bot, weather_service: WeatherProvider):
    """Helper function to add the cog to the bot."""
    await bot.add_cog(WeatherCog(bot, weather_service))