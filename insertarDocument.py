# abrir el archivo (o crearlo) y leer lo que ya existe

try:
    with open("datos.txt", "r") as f:
            todo = f.read().splitlines()
except FileNotFoundError:
            todo = []

# pedir nuevo dato
while True:
    print("Lista actual:", todo)
    nuevo = input("introduce algo: ")
    todo.insert(0, nuevo)
    # guardar lista actualizada
    with open("datos.txt", "w") as f:
        for item in todo:
            f.write(item + "\n")
