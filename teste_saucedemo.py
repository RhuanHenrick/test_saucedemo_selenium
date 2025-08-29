# importando bibliotecas necessárias
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium import webdriver

options = webdriver.ChromeOptions()

# Desativa serviços de senha
prefs = {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
}
options.add_experimental_option("prefs", prefs)

# Desativa automação visível
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# Rodar em anônimo e sem PasswordCheck
options.add_argument("--incognito")
options.add_argument("--disable-features=PasswordCheck")
options.add_argument("--disable-extensions")

# Justificativa:
# Durante a automação no site SauceDemo, o Chrome exibia um popup de
# "vazamento de senha", pois as credenciais de teste (standard_user / secret_sauce)
# são públicas e já constam em vazamentos conhecidos.
#
# Problema:
# Esse popup bloqueava a execução dos testes automatizados, causando falhas no fluxo.
#
# Solução aplicada:
# Adicionei flags no ChromeOptions para desativar a verificação de senhas comprometidas
# (--disable-features=PasswordCheck) e executar em modo anônimo (--incognito),
# garantindo que o popup não apareça e os testes rodem de forma estável.

# Inicia o navegador
browser = webdriver.Chrome(options=options)

# definindo tempo de espera padrão
wait = WebDriverWait(browser, 40)

try:
    browser.maximize_window()
    # acessando o site
    browser.get("https://www.saucedemo.com/")
    print("✔ Acessei o site SauceDemo")

    # login no sistema
    username = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    username.send_keys("standard_user")
    print("✔ Digitei o usuário")

    password = wait.until(EC.presence_of_element_located((By.ID, "password")))
    password.send_keys("secret_sauce")
    print("✔ Digitei a senha")

    browser.find_element(By.ID, "login-button").click()
    print("✔ Cliquei no botão de login")

    browser.refresh()

    # validação se entrou na página de produtos
    products_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[@class='title']")))
    print("✔ Página atual:", products_title.text)
    assert products_title.text == "Products", " Não entrou na página de produtos"

    # adicionando item ao carrinho (Sauce Labs Backpack)
    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    print("✔ Item 'Sauce Labs Backpack' adicionado ao carrinho")

    # validação: botão "Remove" deve aparecer após adicionar o item
    validacao_item = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "button[data-test='remove-sauce-labs-backpack']"))
    )
    print("✔ Botão encontrado após adicionar:", validacao_item.text)
    assert validacao_item.text == "Remove", " O item não foi adicionado corretamente ao carrinho"

    # entrando no carrinho
    browser.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
    print("✔ Entrei no carrinho")

    # validação se o item está visível no carrinho
    validacao_item_carrinho = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='inventory_item_name']")))
    print("✔ Item encontrado no carrinho:", validacao_item_carrinho.text)

    # validação da quantidade do item no carrinho
    quantidade_item_unico_carrinho = browser.find_element(By.XPATH, "//div[@class='cart_quantity']")
    print("✔ Quantidade de itens no carrinho:", quantidade_item_unico_carrinho.text)
    assert quantidade_item_unico_carrinho.text == "1", " A quantidade no carrinho não está correta"

    # clicando no botão de checkout
    browser.find_element(By.ID, "checkout").click()
    print("✔ Cliquei no botão de checkout")

    # preenchendo dados de compra
    first_name_compra = wait.until(EC.presence_of_element_located((By.ID, "first-name")))
    first_name_compra.send_keys("Rhuan")
    print("✔ Digitei o primeiro nome")

    last_name_compra = wait.until(EC.presence_of_element_located((By.ID, "last-name")))
    last_name_compra.send_keys("QA")
    print("✔ Digitei o sobrenome")

    zip_code_compra = wait.until(EC.presence_of_element_located((By.ID, "postal-code")))
    zip_code_compra.send_keys("12345-678")
    print("✔ Digitei o CEP")

    # clicando no botão continue
    browser.find_element(By.ID, "continue").click()
    print("✔ Cliquei no botão Continue")

    # validação se o resumo da compra apareceu
    resumo = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[@class='title']")))
    print("✔ Página atual:", resumo.text)
    assert resumo.text == "Checkout: Overview", " Não chegou na página de overview da compra"

    # clicando no botão Finish
    browser.find_element(By.ID, "finish").click()
    print("✔ Cliquei no botão Finish")

    # validação final de compra concluída
    mensagem_final = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header")))
    print("✔ Mensagem final da compra:", mensagem_final.text)
    assert mensagem_final.text == "Thank you for your order!", " A compra não foi finalizada com sucesso"

    print("🎉 Fluxo de compra executado com sucesso até o fim!")

    # aguardando um pouco antes de fechar
    time.sleep(3)

finally:
    browser.quit()
    print("✔ Navegador fechado com segurança")
