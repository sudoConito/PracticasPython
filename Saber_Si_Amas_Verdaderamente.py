print("#" * 60)
print("💘 TEST DEL AMOR VERDADERO 💘")
print("Responde con sinceridad: 's' para sí y 'n' para no")
print("#" * 60)
eleccion = input("Prefieres la version (1)corta o (2)extendida: ")
puntos = 0
if eleccion == "1":
    # 1️⃣ Felicidad general
    feliz = input("¿Eres feliz con esa persona? (s/n): ").lower()
    if feliz == "s":
        puntos += 2
    else:
        puntos -= 1

    # 2️⃣ Pensamientos
    piensas = input("¿Piensas seguido en esa persona? (s/n): ").lower()
    if piensas == "s":
        puntos += 2
    else:
        puntos -= 1

    # 3️⃣ Comunicación
    hablan = input("¿Hablan casi todos los días? (s/n): ").lower()
    if hablan == "s":
        puntos += 1
    else:
        puntos -= 1

    # 4️⃣ Sentimientos
    celos = input(
        "¿Te pones celoso/a si habla con alguien más? (s/n): ").lower()
    if celos == "s":
        puntos += 1

    # 5️⃣ Tiempo juntos
    extrañas = input("¿La extrañas cuando no la ves? (s/n): ").lower()
    if extrañas == "s":
        puntos += 2
    else:
        puntos -= 1

    # 6️⃣ Motivación
    motivacion = input(
        "¿Te motiva ser mejor persona por ella? (s/n): ").lower()
    if motivacion == "s":
        puntos += 2

    # 7️⃣ Compromiso
    futuro = input("¿Te imaginas un futuro con ella? (s/n): ").lower()
    if futuro == "s":
        puntos += 3
    else:
        puntos -= 1

    # 8️⃣ Honestidad
    mentiras = input("¿Le ocultas cosas importantes? (s/n): ").lower()
    if mentiras == "s":
        puntos -= 3
    else:
        puntos += 1

    # 9️⃣ Apoyo
    apoyo = input("¿Te apoya en momentos difíciles? (s/n): ").lower()
    if apoyo == "s":
        puntos += 2
    else:
        puntos -= 1

    # 🔟 Detalles
    detalles = input(
        "¿Aún haces cosas para sorprenderla o hacerla sonreír? (s/n): "
    ).lower()
    if detalles == "s":
        puntos += 2
    else:
        puntos -= 1

    print("\n💌 RESULTADO FINAL 💌")
    print("-" * 40)

    if puntos >= 12:
        print("❤️ Estás muy enamorado/a, eso es amor verdadero ❤️")
    elif 6 <= puntos < 12:
        print("💞 Hay cariño y atracción, pero podrías confundirte 💞")
    elif 0 <= puntos < 6:
        print("💔 Quizá te gusta, pero no estás tan enamorado/a 💔")
    else:
        print("😢 No parece que haya amor, al menos no de verdad 😢")

    print("-" * 40)
    print(f"Puntuación total: {puntos}")
else:
    # 1
    if input("¿Eres feliz con esa persona? (s/n): ").lower() == "s":
        puntos += 2
    else:
        puntos -= 1

# 2
    if input("¿Piensas en ella al despertar o antes de dormir? (s/n): ").lower() == "s":
        puntos += 2

# 3
    if input("¿Hablan casi todos los días? (s/n): ").lower() == "s":
        puntos += 1
    else:
        puntos -= 1

# 4
    if input("¿Te pone nervioso/a cuando la ves? (s/n): ").lower() == "s":
        puntos += 1

# 5
    if input("¿La extrañas cuando no la ves? (s/n): ").lower() == "s":
        puntos += 2
    else:
        puntos -= 1

# 6
    if input("¿Te pones celoso/a si habla con alguien más? (s/n): ").lower() == "s":
        puntos += 1

# 7
    if input("¿Te motiva ser mejor persona por ella? (s/n): ").lower() == "s":
        puntos += 2

# 8
    if input("¿Te imaginas un futuro a su lado? (s/n): ").lower() == "s":
        puntos += 3
    else:
        puntos -= 1

# 9
    if input("¿Le cuentas tus cosas importantes? (s/n): ").lower() == "s":
        puntos += 2
    else:
        puntos -= 1

# 10
    if input("¿Te duele cuando discuten o se pelean? (s/n): ").lower() == "s":
        puntos += 1

# 11
    if input("¿Harías sacrificios por verla feliz? (s/n): ").lower() == "s":
        puntos += 2

# 12
    if input("¿Te gustaría que tus amigos o familia la conocieran? (s/n): ").lower() == "s":
        puntos += 1
    else:
        puntos -= 1

# 13
    if input("¿Has pensado en casarte o vivir con ella algún día? (s/n): ").lower() == "s":
        puntos += 3

# 14
    if input("¿A veces te pones triste por miedo a perderla? (s/n): ").lower() == "s":
        puntos += 2

# 15
    if input("¿Sientes paz cuando estás con ella? (s/n): ").lower() == "s":
        puntos += 3
    else:
        puntos -= 1

# 16
    if input("¿Sientes que podrías confiarle cualquier cosa? (s/n): ").lower() == "s":
        puntos += 2
    else:
        puntos -= 1

# 17
    if input("¿Te ha cambiado para bien conocerla? (s/n): ").lower() == "s":
        puntos += 3

# 18
    if input("¿Te imaginas tu vida sin ella? (s/n): ").lower() == "s":
        puntos -= 3
    else:
        puntos += 3

# 19
    if input("¿Te hace reír o sentir tranquilo/a? (s/n): ").lower() == "s":
        puntos += 2

# 20
    if input("¿Aun cuando se equivocan, quieres seguir a su lado? (s/n): ").lower() == "s":
        puntos += 3
    else:
        puntos -= 2

    print("\n💌 RESULTADO FINAL 💌")
    print("-" * 50)

    if puntos >= 30:
        print("💖 Estás completamente enamorado/a. Eso es amor verdadero 💖")
    elif 20 <= puntos < 30:
        print("💞 Sientes un amor fuerte y sincero, pero aún hay cosas por madurar 💞")
    elif 10 <= puntos < 20:
        print("💔 Puede que te guste, pero no estás tan enamorado/a como crees 💔")
    elif 0 <= puntos < 10:
        print("😢 Tal vez hay cariño, pero no amor real 😢")
    else:
        print("❌ No sientes amor, quizás solo costumbre o apego ❌")

    print("-" * 50)
    print(f"Puntuación total: {puntos}")
