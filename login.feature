Feature: Fluxo de compra no SauceDemo

  Como usuário do site SauceDemo
  Eu quero fazer login, adicionar um item ao carrinho e finalizar a compra
  Para completar uma compra com sucesso

  Scenario: Compra completa do produto "Sauce Labs Backpack"
    Given o usuário acessa a página de login
    When faz login com usuário e senha válidos
    And adiciona o item "Sauce Labs Backpack" ao carrinho
    And acessa o carrinho
    And inicia o checkout preenchendo os dados necessários
    And finaliza a compra
    Then vê a confirmação "Thank you for your order!"
