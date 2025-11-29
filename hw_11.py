import requests
import json


country = "albania" # перше шо в голову прийшло ахахаха
url_countries = f"https://restcountries.com/v3.1/name/{country}"

data = requests.get(url_countries)

print(f"""
*** ІНФОРМАЦІЯ ПРО КРАЇНУ ({data.json()[0]["name"]["common"]}) ***
Офіційна назва: {data.json()[0]["name"]["official"]}
Столиця: {data.json()[0]["capital"][0]}
Прапор: {data.json()[0]["flag"]}
Населення: {data.json()[0]["population"]:,} осіб

Географічне положення: {data.json()[0]["name"]["official"]} розташована приблизно на широті {data.json()[0]["latlng"][0]} та довготі {data.json()[0]["latlng"][1]}.
""")


# 2

url_fact_1 = "https://catfact.ninja/fact"
url_fact_2 = "https://zenquotes.io/api/random"


fact_1 = requests.get(url_fact_1).json()["fact"]
fact_2 = requests.get(url_fact_2).json()[0]["q"]

print(f"""
=== ВИПАДКОВИЙ ФАКТ ДЛЯ РОЗВАГИ ===
{fact_1}
{fact_2}
""")

# не дуже старався, бо робив з ліжечка з телефона
