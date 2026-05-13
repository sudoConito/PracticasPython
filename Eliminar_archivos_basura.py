import os
import shutil
import stat
import tempfile
import ctypes

def quitar_proteccion_y_borrar(path):
    """Quita atributos de solo lectura/oculto y elimina forzadamente."""
    try:
        # Quitar solo lectura
        os.chmod(path, stat.S_IWRITE)
        # Quitar atributo oculto (solo en Windows)
        FILE_ATTRIBUTE_NORMAL = 0x80
        ctypes.windll.kernel32.SetFileAttributesW(str(path), FILE_ATTRIBUTE_NORMAL)
        # Borrar archivo o carpeta
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path, onerror=lambda f, p, e: quitar_proteccion_y_borrar(p))
        return True
    except Exception as e:
        print(f"❌ No se pudo borrar: {path} ({e})")
        return False

def limpiar_carpeta_forzada(ruta):
    if not os.path.exists(ruta):
        print(f"⚠️ Carpeta no encontrada: {ruta}")
        return

    print(f"🧹 Limpiando: {ruta}")
    contador = 0
    for elemento in os.listdir(ruta):
        ruta_elemento = os.path.join(ruta, elemento)
        if quitar_proteccion_y_borrar(ruta_elemento):
            contador += 1

    print(f"✅ Limpieza completada: {contador} elementos eliminados.\n")

def main():
    carpeta_temp_sistema = tempfile.gettempdir()
    carpeta_temp_personal = r"C:\Users\CONITO\AppData\Local\Temp"

    print("🧾 Limpieza forzada de carpetas temporales...\n")
    limpiar_carpeta_forzada(carpeta_temp_sistema)
    limpiar_carpeta_forzada(carpeta_temp_personal)
    print("✨ Limpieza finalizada.")

if __name__ == "__main__":
    main()
