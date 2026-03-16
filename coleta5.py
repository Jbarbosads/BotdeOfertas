from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import os
import re
import requests


def coletar_dados(link, driver, wait):

    driver.get(link)

    titulo = driver.title.replace(" | MercadoLivre", "")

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

    return {
        "titulo": titulo,
        "preco_antigo": preco_antigo,
        "preco_novo": preco_novo,
        "desconto": desconto,
        "link": link,
    }


def gerar_template(dados):

    texto = f"""
🔥 OFERTA DO DIA – Ecotrade Ofertas

📌 {dados['titulo']}

❌ De: R$ {dados['preco_antigo']}
✅ Por: R$ {dados['preco_novo']} ({dados['desconto']})

🛒 Comprar agora 👇
{dados['link']}

🚨 Essa é sua chance antes que o preço volte ao normal.

🏪 Vendido por: Mercado Livre
"""

    return texto


def salvar_template_txt(texto, titulo):

     # cria pasta se não existir
    pasta = "Ofertas"
    os.makedirs(pasta, exist_ok=True)

    # limpa o titulo para virar nome de arquivo
    titulo_limpo = titulo

    # reduz tamanho do nome
    titulo_limpo = titulo_limpo[:40]

    # timestamp para evitar duplicação
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    nome_arquivo = f"{timestamp}_{titulo_limpo}.txt"

    caminho = os.path.join(pasta, nome_arquivo)

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)

    print(f"Arquivo salvo em: {caminho}")

# =====================

link = input("Cole o link: ")

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

dados = coletar_dados(link, driver, wait)

mensagem = gerar_template(dados)

print(mensagem)

# salvar arquivos
salvar_template_txt(mensagem, dados["titulo"])

print("\nArquivos salvos com sucesso!")

input()
driver.quit()