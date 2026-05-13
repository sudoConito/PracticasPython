import requests

URL= "https://pokeapi.co/api/v2/pokemon/ditto"

pokemon = input("Escribe un pokemon: ")
print(f"{"-"*10}Movimientos de {pokemon}{"-"*10}")
respuesta=requests.get(URL)
datos=respuesta.json()
print(datos)
for move in datos["moves"]:
    print(move["move"]["name"])
    
for type in datos["types"]:
    print(type["type"]["name"])