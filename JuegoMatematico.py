import time 
import random
puntos=0
tiempo_total=3
while tiempo_total>0:
    print(tiempo_total)
    tiempo_total-=1
    time.sleep(1)
    if tiempo_total==0:
        print("==========\n¡Vamos!\n==========")

while True:
    num1=random.randint(1,100)
    num2=random.randint(1,100)
    print("="*30)
    pregunta = print(f"Numero a sumar: \n¿Cuanto es la suma de {num1} + {num2}?")
    resultado= int(input("Escribe resultado: "))
    print("="*30)
    if resultado==num1+num2:
        print("¡Correcto!")
        puntos+=1
    else:
        print(f"Incorrecto. La respuesta era: {num1+num2}.")
        break
print("|__Perdiste__|")
print(f"Obtuviste {puntos} puntos.")