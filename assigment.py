import requests

def get_game_deals(game_name, max_price):
    url = "https://www.cheapshark.com/api/1.0/deals"
    params = {
        "title": game_name,
        "upperPrice": max_price,
        "pageSize": 5,
        "sortBy": "Price"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if not data:
                print("No deals found for this game.")
                return []
            return data
        elif response.status_code == 404:
            print("Error: Game not found.")
            return []
        else:
            print(f"Server Error: {response.status_code}")
            return []

    except requests.exceptions.RequestException:
        print("❌ Error: Could not connect to the internet or API failed.")
        return []

def process_deals(deals):
    for deal in deals:
        if float(deal["savings"]) > 0:
            yield deal

def display_deals(deals):
    deals = list(deals)

    if not deals:
        print("No deals available to display.")
        return

    print("\n🎮 Steam Game Deals")
    print("------------------")

    for deal in deals:
        title = deal.get('title', 'Unknown Title')
        sale_price = deal.get('salePrice', 'N/A')
        normal_price = deal.get('normalPrice', 'N/A')
        savings = deal.get('savings', '0')
        print(f"{title}")
        print(f"Sale Price : ${sale_price}")
        print(f"Normal     : ${normal_price}")
        print(f"Savings    : {savings}%")
        print("-" * 25)

def main():
    game = input("Enter game name: ").strip()
    price = input("Enter maximum price ($): ").strip()

    try:
        max_price = float(price)
    except ValueError:
        print("❌ Invalid price.")
        return

    deals = get_game_deals(game, max_price)
    filtered_deals = process_deals(deals)
    display_deals(filtered_deals)

main()
