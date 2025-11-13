# 🕸️ Web Scraping com Python

Este é um projeto simples de **Web Scraping** feito com Python, usando as bibliotecas `requests`, `BeautifulSoup` e `pandas`.

O script acessa o site [quotes.toscrape.com](https://quotes.toscrape.com/), coleta citações e autores, e salva tudo num arquivo `citacoes.csv`.

Como executar:

```bash
git clone https://github.com/teu-usuario/webscraping-news.git
cd webscraping-news
python -m venv venv
venv\Scripts\activate   # (no Windows)
pip install -r requirements.txt
python scraper.py

📦 Bibliotecas instaladas

conferir no arquivo "requirements.txt"

📦 Bibliotecas usadas

requests

beautifulsoup4

pandas

💾 Resultado

O script cria um arquivo citacoes.csv contendo as citações e autores do site.