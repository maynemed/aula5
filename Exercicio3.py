"""
dadas as informações dos produtos de uma loja, crie uma lista dicionarizada para guardar os elementos fornecidos e em
seguida crie uma função que receba a lista imprimida.

dados:
produto: tv 50 polegadas - marca samsung,
produto: micro-ondas 10 litros - marca: panasonic,
produto: iphone 15 pro max - narca: aple,
produto: smartphone redmi note 13 - marca: xiaomi
produto: lavadora 10kg - marca: brastemp
"""


produtos = [
    {"produto": "TV 50 polegadas", "marca": "Samsung"},
    {"produto": "Micro-ondas 10 litros", "marca": "Panasonic"},
    {"produto": "iPhone 15 Pro Max", "marca": "Apple"},
    {"produto": "Smartphone Redmi Note 13", "marca": "Xiaomi"},
    {"produto": "Lavadora 10kg", "marca": "Brastemp"}
]

def imprimir_produtos(lista):
    for item in lista:
        print(f"Produto: {item['produto']} - Marca: {item['marca']}")

imprimir_produtos(produtos)