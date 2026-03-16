import requests

url = "https://api.mercadolibre.com/items/MLB3404772173"

dados = requests.get(url).json()

print(dados["title"])
print(dados["price"])
print(dados["original_price"])