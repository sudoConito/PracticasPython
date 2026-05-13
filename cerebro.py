print("¡Hola!, ¿como te llamas?")
nombre=str(input("escribe tu nombre: "))
print("Estas seguro que quieres ese nombre: s/n")


while True:
    confirmacion= str(input("Decide: "))
    if confirmacion=="s":
        confirmacion=confirmacion
        break
    elif confirmacion=="n":
        nombre=str(input("escribe tu nombre: "))
        confirmacion="s"
        break
    
    
if confirmacion == "s":
    print(f"mucho gusto {nombre.title()}. Quiero conocerte un poco más, ¿cual es tu edad?")


while True:
    try:
        edad=int(input("Ingresa tu edad: "))
        break   # salimos del bucle porque todo salió bien
    except ValueError:
        print("Escribe tu edad no un texto")
        
        
if edad>=18:
    print(f"muy bien te conozco mucho mejor tienes {edad} años, FELICIDADES eres mayor de edad!!.")
elif edad<18:
    print(f"muy bien te conozco mucho mejor tienes {edad} años, eres un WAWITA!!.")
    
