import os
import qrcode

# Texto o enlace del QR
data = "https://www.youtube.com/@CONITO_69"

# Crear el QR
img = qrcode.make(data)

# Ruta completa donde lo quieres guardar
ruta_carpeta = r"E:\QR"
os.makedirs(ruta_carpeta, exist_ok=True)  # crea la carpeta si no existe

# Guardar el archivo dentro de esa carpeta
ruta_archivo = os.path.join(ruta_carpeta, "mi_codigo_qr.png")
img.save(ruta_archivo)

print("✅ Código QR guardado en:", ruta_archivo)