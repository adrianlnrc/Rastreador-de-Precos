import requests 
from bs4 import BeautifulSoup

print("Fazendo a busca no Mercado Livre")

url = 'https://lista.mercadolivre.com.br/macbook?sb=all_mercadolibre#D[A:macbook]'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

resposta = requests.get(url,headers=headers)

if resposta.status_code == 200:
    print("Conexao estabelecida")

    sopa = BeautifulSoup(resposta.text,'html.parser')

    blocos_produtos = sopa.find_all('div', class_='ui-search-result__wrapper')

    lista_de_precos = []

    for bloco in blocos_produtos[:5]:
        
        # Encontrando o título (h2)
        titulo_tag = bloco.find('h2', class_='ui-search-item__title')
        titulo = titulo_tag.text if titulo_tag else 'Produto sem nome'
        
        # Encontrando o preço (span com a fração do valor)
        preco_tag = bloco.find('span', class_='andes-money-amount__fraction')
        
        if preco_tag:
            # Pegamos o texto (ex: "5.499") e tiramos o ponto para o Python entender como número
            preco_str = preco_tag.text.replace('.', '') 
            preco_float = float(preco_str)
        else:
            preco_float = 0.0

        print(f"💻 Produto: {titulo}")
        print(f"💰 Preço: R$ {preco_float:.2f}")
        print("-" * 40)
        
else:
    print(f"❌ O site bloqueou nosso acesso ou está fora do ar. Código: {resposta.status_code}")
