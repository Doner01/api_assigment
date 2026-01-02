import requests

url = 'https://www.freetogame.com/api/games'

response = requests.get('https://www.freetogame.com/api/games')

data = response.json()

print(data)