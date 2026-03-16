from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

links = input(str("Cole o link: "))

driver = webdriver.Chrome()
driver.get(links)

wait = WebDriverWait(driver, 10)

titulo = driver.title

inteiro_antigo = wait.until(
    EC.presence_of_element_located((By.XPATH,'//*[@id="price"]/div/div[1]//s//span[@class="andes-money-amount__fraction"]'))
).text

centavos_antigo = wait.until(
    EC.presence_of_element_located((By.XPATH,'//*[@id="price"]/div/div[1]//s//span[@class="andes-money-amount__cents andes-money-amount__cents--superscript-16"]'))
).text

inteiro_novo = wait.until(
    EC.presence_of_element_located((By.XPATH,'//*[@id="price"]/div/div[1]/div[1]/span[1]/span/span[2]'))
).text

centavos_novo = wait.until(
    EC.presence_of_element_located((By.XPATH,'//*[@id="price"]/div/div[1]/div[1]/span[1]/span/span[4]'))
).text

desconto = wait.until(
    EC.presence_of_element_located((By.XPATH,'//*[@id="price"]/div/div[1]/div[1]/span[2]/span'))
).text


preco_antigo = f"{inteiro_antigo},{centavos_antigo}"
preco_novo = f"{inteiro_novo},{centavos_novo}"

print("Titulo: ", titulo)
print("Preço antigo:", preco_antigo)
print("Preço novo:", preco_novo)
print("Desconto:", desconto)

input()
driver.quit()