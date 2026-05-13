import random
from getpass import getpass
punto1=0
punto2=0
Jugar= int(input("Quieres jugar con:\n1.ordenador\n2.amigo\n"))
opciones={
    1: "Piedra",
    2: "Papel",
    3: "Tijera"
}
if Jugar==1:
    while True:
        jugador = int(input("Jugador \n1.Piedra\n2.Papel\n3.Tijera\nElije cualquiera con el número del índice: "))
        computadora = random.choice(list(opciones.keys()))
        # Reglas del juego
        if jugador == computadora:
            print("¡Empate! 😐")
        elif (jugador == 1 and computadora == 3)or\
         (jugador == 2 and computadora == 1)or\
         (jugador == 3 and computadora == 2):
             print("¡Ganaste! 🎉")
             punto1+=1
             print("Ganaste 1 punto")
             print("Puntaje: ",punto1)
             print("="*40)
             print("Jugador 1: ", opciones[jugador],"🎉")
             print("Bot: ", opciones[computadora])
             print("="*40)
             continue
        else:
            print("=" * 40)
            print("Perdiste 😢")
            print(f"Hiciste {punto1} puntos.\n Gracias por jugar")
            print("=" * 40)  # separador bonito
            break
elif Jugar==2:
    while True:
        Jugador1=int(getpass("Jugador 1\n1.Piedra\n2.Papel\n3.Tijera\nElije cualquiera con el número del índice: "))
        Jugador2=int(getpass("Jugador 2\n1.Piedra\n2.Papel\n3.Tijera\nElije cualquiera con el número del índice: "))
        if Jugador1==Jugador2:
            print("Empate 😐")
        elif (Jugador1 == 1 and Jugador2 == 3) or \
             (Jugador1 == 2 and Jugador2 == 1) or \
             (Jugador1 == 3 and Jugador2 == 2):
                print("Ganó el Jugador 1 🎉")
                print("Jugador 1: ", opciones[Jugador1],"🎉")
                print("Jugador 2: ", opciones[Jugador2])
                punto1+=1
                print("Puntaje de Jugador 1: ",punto1,"🎉")
                print("Puntaje de Jugador 2: ",punto2)
                continue
        else:
                print("="*40)
                print("Ganó el Jugador 2 🎉")
                print("Jugador 1: ", opciones[Jugador1])
                print("Jugador 2: ", opciones[Jugador2],"🎉")
                punto2+=1
                print("Puntaje de Jugador 1: ",punto1)
                print("Puntaje de Jugador 2: ",punto2,"🎉")
                print("="*40)
                continue