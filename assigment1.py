import requests

url = 'https://www.freetogame.com/api/games'

title = input("Enter name of the game: ").lower() 

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status() 
    data = response.json()

    matching_games = [game for game in data if title in game['title'].lower()]

    if matching_games:
        for game in matching_games:
            print(f"🎮 {game['title']} - {game['platform']} - {game['genre']}")
    else:
        print("No games found with that title.")

except requests.exceptions.RequestException:
    print("❌ Error: Could not connect to the internet or API failed.")
