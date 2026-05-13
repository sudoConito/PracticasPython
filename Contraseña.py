import sys
intentos=5
contrasena=input(" Escribe una contraseña privada: ")
while True:
    contrasena1=input(" Por tu seguridad vuelve a escribir la misma contraseña:")
    if contrasena == contrasena1:
        print("Bienvenido a Python")
        break
    elif intentos==0:
        print("¡Se ha bloqueado el sistema no eres el propietario de esta cuenta!")
        sys.exit()
    else:
        print(f"Vuelve a intentarlo\nTe quedan {intentos} intentos.")
        intentos-=1
        continue
    #quizas falta mas por mejorar
    