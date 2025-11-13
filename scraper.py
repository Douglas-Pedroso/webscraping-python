import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extrai as citações e autores
quotes = []
for quote in soup.select(".quote"):
    texto = quote.select_one(".text").get_text(strip=True)
    autor = quote.select_one(".author").get_text(strip=True)
    quotes.append({"Citação": texto, "Autor": autor})

df = pd.DataFrame(quotes)
df.to_csv("citacoes.csv", index=False, encoding="utf-8-sig")

print(f"{len(df)} citações salvas em 'citacoes.csv' com sucesso!")
