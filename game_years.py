import requests

url = 'https://www.freetogame.com/api/games'

year = input("Enter release year (or leave blank for all): ").strip()
genre = input("Enter genre (or All): ").lower().strip()

def search_game(year, genre):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        for game in data:
            game_year = game.get('release_date', '')[:4]
            game_genre = game.get('genre', '').lower()


            year_match = (not year) or (year == game_year)
            genre_match = (genre == 'all') or (genre in game_genre)

            if year_match and genre_match:
                yield game

    except requests.exceptions.RequestException:
        print("❌ Error: Could not connect to the internet or API failed.")

for idx, game in enumerate(search_game(year, genre)):
    print(f"🎮 {game['title']} - {game['genre']} - Released: {game['release_date']}")
    if idx >= 4:
        break
