print("¿Que necesitas calcular?")
print("1. Velocidad")
print("2. Tiempo")
print("3. Distancia")
opcion = input("Selecciona una opción en número: ")
if opcion == "1":
    distancia=float(input("Ingresa la distancia (en metros): "))
    tiempo=float(input("Ingresa el tiempo (en segundos): "))
    velocidad=distancia/tiempo
    print(f"La velocidad es {velocidad} m/s")
elif opcion =="2":
    distancia =float(input("Ingresa la distancia (en metros):"))
    velocidad =float(input("Ingresa la velocidad (en m/s):"))
    tiempo = distancia / velocidad
    print(f"El tiempo es {tiempo} segundos")
elif opcion == "3":
    velocidad = float(input("Ingresa la velocidad (en m/s):"))
    tiempo = float(input("Ingresa el tiempo (en segundos):"))
    distancia = velocidad * tiempo
    print(f"La distancia es {distancia} metros")