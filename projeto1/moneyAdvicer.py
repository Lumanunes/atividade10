import requests

def pegar_cotacao(cod_moeda):
    """
    Retorna a cotação atual da moeda em relação ao Real (BRL).
    Exemplo: pegar_cotacao("USD") -> "5.43"
    """
    cod_moeda = cod_moeda.strip().upper()
    if len(cod_moeda) != 3:
        return "Código inválido! Use 3 letras (ex: USD)."
    try:
        url = f"https://economia.awesomeapi.com.br/json/last/{cod_moeda}-BRL"
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        data = r.json()
        return data[f"{cod_moeda}BRL"]["bid"]
    except Exception:
        return "Erro ao buscar cotação!"