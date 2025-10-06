from moneyAdvicer import pegar_cotacao

if __name__ == "__main__":
    moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()
    cotacao = pegar_cotacao(moeda)
    print(f"Cotação de {moeda}: R$ {cotacao}")

