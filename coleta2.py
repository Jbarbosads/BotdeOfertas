from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

links = "https://www.mercadolivre.com.br/creatina-monohidratada-250g-growth-supplements-sem-sabor-em-po/p/MLB19603205?pdp_filters=item_id%3AMLB5872060016#polycard_client=affiliates&wid=MLB5872060016&sid=affiliates"

driver = webdriver.Chrome()
driver.get(links)

wait = WebDriverWait(driver, 10)

# nome = wait.until(EC.presence_of_element_located((By.XPATH,"//meta[@name='twitter:title']"))).get_attribute("content")
inteiro_antigo = wait.until(EC.presence_of_element_located((By.XPATH,"//s//span[@class='andes-money-amount__fraction']"))).text
centavos_antigo = wait.until(EC.presence_of_element_located((By.XPATH,"//s//span[@class='andes-money-amount__cents']"))).text
preco_novo = wait.until(EC.presence_of_element_located((By.XPATH,"//meta[@itemprop='price']"))).get_attribute("content")

preco_antigo = f"{inteiro_antigo},{centavos_antigo}"

# print("Nome do produto", nome)
print("Preço antigo:", preco_antigo)
# print("Preço novo:", preco_novo)

input()
driver.quit()