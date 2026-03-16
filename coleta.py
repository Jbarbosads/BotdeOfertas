from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# lista de links
links = "https://produto.mercadolivre.com.br/MLB-3404772173-kit-4-cueca-boxer-algodo-sem-costura-zorba-adulto-masculina-_JM?searchVariation=179370850435#polycard_client=affiliates"

# inicia navegador
driver = webdriver.Chrome()

driver.get(links)

# nome_produto = driver.find_element(By.XPATH,"//h1[@class='ui-pdp-title']").text
inteiro_antigo = driver.find_element(By.XPATH,"//s//span[@class='andes-money-amount__fraction']").text
centavos_antigo = driver.find_element(By.XPATH,"//s//span[@class='andes-money-amount__cents']").text
preco_novo = driver.find_element(By.XPATH,"//meta[@itemprop='price']").get_attribute("content")


preco_antigo = f"{inteiro_antigo},{centavos_antigo}"

print(preco_antigo)
# print(preco_novo)

input('')

driver.quit()
