import random
print("Elige el modo de juego\n 1. modo normal \n 2. multijugador")
modo=int(input("elige el modo: "))
if modo == 1:
# Lista de palabras para adivinar
    palabras = [  # 🐾 Animales
    "gato", "perro", "tigre", "leon", "elefante", "jirafa", "oso", "conejo", "zorro", "lobo",
    "caballo", "vaca", "oveja", "cerdo", "pato", "gallina", "raton", "puma", "mono", "delfin",
    
    # 🍎 Comidas
    "pizza", "hamburguesa", "arroz", "pollo", "ensalada", "manzana", "banana", "naranja",
    "sandia", "fresa", "pescado", "pan", "queso", "huevo", "tallarines", "chocolate",
    
    # 🌎 Países
    "peru", "mexico", "argentina", "chile", "brasil", "colombia", "venezuela", "ecuador",
    "bolivia", "uruguay", "paraguay", "españa", "francia", "alemania", "italia", "japon",
    "china", "canada", "estadosunidos", "portugal",

    # 💻 Tecnología
    "python", "programacion", "teclado", "monitor", "raton", "computadora", "internet",
    "servidor", "red", "codigo", "inteligencia", "robot", "base", "dato", "algoritmo", "variable",

    # ⚽ Deportes
    "futbol", "basket", "tenis", "voley", "natacion", "surf", "gimnasia", "karate", "boxeo",
    "ciclismo", "skate", "balon", "portero", "gol", "cancha",

    # 🎬 Películas y cultura
    "batman", "spiderman", "superman", "avatar", "harry", "potter", "matrix", "terminator",
    "starwars", "jurassic", "parque", "anillo", "rey", "frozen", "toy", "story",

    # 🌳 Naturaleza
    "arbol", "flor", "rio", "mar", "montaña", "desierto", "bosque", "lluvia", "viento",
    "sol", "nube", "estrella", "tierra", "lago", "volcan", "isla",

    # 💬 Misceláneas
    "amistad", "familia", "escuela", "universidad", "trabajo", "dinero", "viaje", "cielo",
    "sueño", "aventura", "musica", "arte", "pintura", "bailar", "leer", "escribir"]

# Elegir una palabra al azar
    palabra = random.choice(palabras)
    palabra_oculta = ["-"] * len(palabra)  # _ _ _ _ _
    intentos = 5  # cantidad de intentos

    print("🎮 Bienvenido al juego del Ahorcado 🎮")
    print("    Adivina la palabra:")
    print(" ".join(palabra_oculta))

# Bucle principal del juego
    while intentos > 0 and "-" in palabra_oculta:
        letra = input("\nIngresa una letra: ").lower()

        if letra in palabra:
            print("✅ ¡Letra correcta!")
            for i, l in enumerate(palabra):
                if l == letra:
                    palabra_oculta[i] = letra
        else:
            intentos -= 1
            print(f"❌ Letra incorrecta. Te quedan {intentos} intentos.")

            print(" ".join(palabra_oculta))

# Resultado
        if "_" not in palabra_oculta:
            print("\n🎉 ¡Ganaste! La palabra era:", palabra)
        else:
            print("\n💀 Perdiste. La palabra era:", palabra)
elif modo ==2:
    palabra=input("Introduce palabra a adivinar: ")
    palabra_oculta= ["-"] * len(palabra)
    intentos=5
    print("🎮 Bienvenido al juego del Ahorcado 🎮")
    print("    Adivina la palabra:")
    print(" ".join(palabra_oculta))
    
    while intentos > 0 and "-" in palabra_oculta:
        letra = input("\nIngresa una letra: ").lower()

        if letra in palabra:
            print("✅ ¡Letra correcta!")
            for i, l in enumerate(palabra):
                if l == letra:
                    palabra_oculta[i] = letra
        else:
            intentos -= 1
            print(f"❌ Letra incorrecta. Te quedan {intentos} intentos.")

            print(" ".join(palabra_oculta))

# Resultado
        if "_" not in palabra_oculta:
            print("\n🎉 ¡Ganaste! La palabra era:", palabra)
        else:
            print("\n💀 Perdiste. La palabra era:", palabra)