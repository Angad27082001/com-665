#pip install request
import requests

def get_w(city):
    api_key = "7ce940b206f728770efb75704e78726f"
    base_url= "https://api.openweathermap.org/data/2.5/weather"
    params = {'q':city, "appid": api_key, 'units':'metric'}
    response = requests.get(base_url,params=params)

    if response.status_code==200:
        data = response.json()
        print(f"city: {data['name']}")
        print(f"temp: {data['main'] ['temp']}")
        print(f"weather:{data['weather'][0]['description']}")
    else:
        print("404")
city = input("Enter city name:")
get_w(city)        
