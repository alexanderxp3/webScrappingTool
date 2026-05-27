import requests
import sqlite3

connection = sqlite3.connect("cards.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS cards (
    id TEXT PRIMARY KEY,
    name TEXT,
    mana_cost TEXT,
    type_line TEXT,
    oracle_text TEXT,
    usd_price TEXT
)
""")


def dataInfo(cardName):
    url = f"https://api.scryfall.com/cards/named?exact={cardName}"

    response = requests.get(url)
    data = response.json()

    print(data["name"])
    print(data["mana_cost"])
    print(data["type_line"])
    print(data["oracle_text"])
    print(data["prices"]["usd"])

    return data

def saveCardInDb(data):
    cursor.execute("""
        INSERT OR REPLACE INTO cards
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
        data["id"],
        data["name"],
        data["mana_cost"],
        data["type_line"],
        data["oracle_text"],
        data["prices"]["usd"]
    ))

    connection.commit()

def consultAndSave():
    card = dataInfo(input("enter card name:"))
    saveCardInDb(card)

consultAndSave()