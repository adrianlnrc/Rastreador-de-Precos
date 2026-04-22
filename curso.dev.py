import requests
from bs4 import BeautifulSoup

pagina = requests.get("https://curso.dev/")
dados_pagina = BeautifulSoup(pagina.text,'html.parser')

print(dados_pagina.prettify())

comentarios = dados_pagina.find_all('p')

for p in comentarios:
    texto = p.find()
    print(p)