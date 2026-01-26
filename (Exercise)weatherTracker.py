import random

class City:
    def __init__(self, cityName, cityCountry):
        self.cityName = cityName
        self.cityCountry = cityCountry

    def __str__(self):
        return f"{self.cityName}, {self.cityCountry}"

class WeatherRecord:
    def __init__(self, temp, condition, humidity):
        self.temp = temp
        self.condition = condition
        self.humidity = humidity

    def __str__(self):
        return f"Temp: {self.temp}, Condition: {self.condition}, Humidity: {self.humidity}"
    
class WeatherTracker:
    def __init__(self):
        self.weather_records = {}

    def update_weather(self, city):
        conditions = ["Clear", "Cloudy", "Sunny", "Rain", "Hail", "Snow"]    
        self.weather_records[city] = WeatherRecord(
            temp=random.randint(0, 35),
            condition=random.choice(conditions),
            humidity=random.randint(10,100),
        )

    def add_cities(self, *cities):
        for city in cities:
            self.update_weather(city)

    def list_cities(self):
        for city, WeatherRecord in self.weather_records.items():
            print(f"{city}: {WeatherRecord}")

    
vienna = City('Vienna', 'Austria')
london = City('London', 'UK')


tracker = WeatherTracker()
tracker.add_cities(vienna, london)
tracker.list_cities()
