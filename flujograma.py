print("Tienes algun problema en tu vida?")
respuesta=input("responde (s/n): ")
if respuesta=="s":
    print("Puedes hacer algo para resolverlo?")
    respuesta=input("responde (s/n): ")
    if respuesta=="s":
        print("Hazlo.\nProblema resuelto.")
    else:
        print("Entonces no te preocupes")
else:
    print("Entonces no te preocupes")