from abc import ABC, abstractmethod
import requests

class WeatherProvider(ABC):
    """Abstract interface for any weather service."""
    
    @abstractmethod
    def get_current_weather(self, latitude: float, longitude: float) -> str:
        pass

class OpenMeteoProvider(WeatherProvider):
    """Concrete implementation of WeatherProvider using Open-Meteo."""
    
    def __init__(self):
        # WMO Weather interpretation codes
        self.weather_codes = {
            0: "Clear sky ☀️", 1: "Mainly clear 🌤️", 2: "Partly cloudy ⛅", 3: "Overcast ☁️",
            45: "Fog 🌫️", 48: "Depositing rime fog 🌫️", 51: "Light drizzle 🌧️", 
            53: "Moderate drizzle 🌧️", 55: "Dense drizzle 🌧️", 61: "Light rain 🌦️", 
            63: "Moderate rain 🌧️", 65: "Heavy rain 🌧️", 71: "Light snow 🌨️", 
            73: "Moderate snow ❄️", 75: "Heavy snow ❄️", 95: "Thunderstorm ⛈️"
        }

    def get_current_weather(self, latitude: float, longitude: float) -> str:
        url = (f"https://api.open-meteo.com/v1/forecast?"
               f"latitude={latitude}&longitude={longitude}&"
               f"current=temperature_2m,weather_code&"
               f"temperature_unit=fahrenheit&timezone=America%2FNew_York")
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            temp = data['current']['temperature_2m']
            code = data['current']['weather_code']
            condition = self.weather_codes.get(code, "Unknown conditions")
            
            return f"currently {temp}°F with {condition}."
            
        except requests.exceptions.RequestException as e:
            return "unavailable at the moment due to a service error."