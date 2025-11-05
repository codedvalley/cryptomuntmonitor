import requests
import os
from dotenv import load_dotenv


def get_top50_data(api_key):
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 50, "page": 1}
    headers = {"x-cg-demo-api-key": api_key}
    result = requests.get(url, headers=headers, params=params)
    if result.ok:
        return result.json()
    else:
        print("Error: data niet opgehaald")
        return None


def display_top50_info(data):
    if data is None:
        print("Geen data beschikbaar")
        return
    for coin in data:
        print(coin["name"], coin["current_price"], "USD", coin["price_change_percentage_24h"], "%")


def get_trending(api_key):
    url = "https://api.coingecko.com/api/v3/search/trending"
    headers = {"x-cg-demo-api-key": api_key}
    result = requests.get(url, headers=headers)
    if result.ok:
        return result.json()
    else:
        print("Error: trending niet opgehaald")
        return None


def display_trending(data):
    if data is None:
        print("Geen data beschikbaar")
        return
    for coin in data.get("coins", []):
        item = coin.get("item", {})
        print(item.get("name", "Onbekend"), "-", item.get("symbol", ""))


def get_global_data(api_key):
    url = "https://api.coingecko.com/api/v3/global"
    headers = {"x-cg-demo-api-key": api_key}
    result = requests.get(url, headers=headers)
    if result.ok:
        return result.json()
    else:
        print("Error: globale data niet opgehaald")
        return None


def display_global_data(data):
    if data is None:
        print("Geen data beschikbaar")
        return
    info = data.get("data", {})
    print("Marktkapitalisatie:", info.get("total_market_cap", {}).get("usd", "Onbekend"), "USD")
    print("24u Volume:", info.get("total_volume", {}).get("usd", "Onbekend"), "USD")
    print("BTC dominantie:", info.get("market_cap_percentage", {}).get("btc", "Onbekend"), "%")


def main():
    load_dotenv()
    api_key = os.getenv("COINGECKO_API_KEY")

    while True:
        print("\nWat wil je doen?")
        print("1. Top 50 cryptomunten")
        print("2. Trending munten")
        print("3. Globale marktdata")
        print("4. Stoppen")

        keuze = input("Maak een keuze (1-4): ")

        if keuze == "1":
            data = get_top50_data(api_key)
            display_top50_info(data)
        elif keuze == "2":
            data = get_trending(api_key)
            display_trending(data)
        elif keuze == "3":
            data = get_global_data(api_key)
            display_global_data(data)
        elif keuze == "4":
            print("Programma gestopt.")
            break
        else:
            print("Foute keuze")


main()
