from dotenv import load_dotenv
from pprint import pprint
import requests
import os



load_dotenv()

def get_current_weather(city="New Delhi"):
    request_url = f'http://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=imperial'

    weather_data = requests.get(request_url).json()

    return weather_data

if __name__ == "__main__":
    print('\n*** Get Current Weather Condition ***\n')

    city = input("\nPlease enter a City Name: ")

    if not bool(city.strip()):
        city = "New Delhi"

    weather_data = get_current_weather(city)

    print("\n")
    pprint(weather_data)













#     {'base': 'stations',
#  'clouds': {'all': 40},
#  'cod': 200,
#  'coord': {'lat': 28.6128, 'lon': 77.2311},
#  'dt': 1757960888,
#  'id': 1261481,
#  'main': {'feels_like': 95.47,
#           'grnd_level': 979,
#           'humidity': 70,
#           'pressure': 1005,
#           'sea_level': 1005,
#           'temp': 86.16,
#           'temp_max': 86.16,
#           'temp_min': 86.16},
#  'name': 'New Delhi',
#  'sys': {'country': 'IN',
#          'id': 9165,
#          'sunrise': 1757982991,
#          'sunset': 1758027342,
#          'type': 1},
#  'timezone': 19800,
#  'visibility': 4500,
#  'weather': [{'description': 'haze', 'icon': '50n', 'id': 721, 'main': 'Haze'}],
#  'wind': {'deg': 110, 'speed': 3.44}}
