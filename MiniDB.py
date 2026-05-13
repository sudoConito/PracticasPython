import json
import os

# Nombre del archivo de la base de datos
DB_FILE = "datos.json"

# Cargar base de datos (si existe)
def cargar_datos():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []  # si no existe, devuelve lista vacía

# Guardar base de datos
def guardar_datos(datos):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

# Añadir un nuevo dato
def agregar_dato():
    datos = cargar_datos()
    nuevo = input("Ingresa un dato nuevo: ")
    datos.append(nuevo)
    guardar_datos(datos)
    print("✅ Dato guardado con éxito.")

# Buscar datos
def buscar_dato():
    datos = cargar_datos()
    if not datos:
        print("⚠️ No hay datos guardados todavía.")
        return

    buscar = input("Ingresa lo que quieres buscar: ").lower()
    encontrados = [d for d in datos if buscar in d.lower()]

    if encontrados:
        print("🔎 Resultados encontrados:")
        for d in encontrados:
            print("-", d)
    else:
        print("❌ No se encontró nada con ese término.")

# Mostrar todos los datos
def mostrar_datos():
    datos = cargar_datos()
    if datos:
        print("📋 Datos guardados:")
        for i, d in enumerate(datos, start=1):
            print(f"{i}. {d}")
    else:
        print("⚠️ No hay datos todavía.")

# Menú principal
def menu():
    while True:
        print("\n=== MINI BASE DE DATOS ===")
        print("1. Agregar dato")
        print("2. Buscar dato")
        print("3. Mostrar todos")
        print("4. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            agregar_dato()
        elif opcion == "2":
            buscar_dato()
        elif opcion == "3":
            mostrar_datos()
        elif opcion == "4":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción no válida, intenta de nuevo.")

# Ejecutar
menu()
