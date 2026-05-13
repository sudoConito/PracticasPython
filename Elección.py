from getpass import getpass
#\033[ → inicio del código ANSI
#31m → rojo (cada número es un color)
#0m → reset, para volver al color normal.
uno=0
dos=0
#30 = negro
#31 = rojo
#32 = verde
#33 = amarillo
#34 = azul
#35 = magenta
#36 = cyan
#37 = blanco
while True:
    try:
        personas=int(input("\033[33mCuantas personas tendran que dar su eleccion: \033[33m"))
        if personas>=3:
            break
    except ValueError:
        print("\033[31mIngresa un valor númerico no un texto.\033[0m")
          
while personas:
    try:
        eleccion=int(getpass("\033[33mElije entre 1 o 2: \033[0m"))
        if eleccion ==1:
            uno+=1
            personas-=1
        elif eleccion==2:
            dos+=1
            personas-=1
        else:
            print("\033[31m="*40)
            print("\033[31mNúmero invalido")
            print("\033[31m="*40)
    except ValueError:
        print("Ingresa un valor númerico no un texto.\033[0m")
                        
print(f"\033[36mVotos totales: {uno+dos}\033[0m")
print(f"Votos a favor de UNO: {uno}")
print(f"Votos a favor de DOS: {dos}")
if uno>dos:
    print("\033[32m¡Ganaron los que eligieron 1!.\033[0m")
if dos>uno:
    print("\033[32m¡Ganaron los que eligieron 2!.\033[0m")
else:
    print("\033[33m¡Empate!\033[0m")