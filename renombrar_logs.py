import os

# Ruta donde están los logs (carpeta en el escritorio)
ruta = "logs"

nombre = "maria_victorica"
contador = 1

for archivo in os.listdir(ruta):
    if archivo.endswith(".log"):
        nuevo_nombre = f"{nombre}_{contador}.log"

        ruta_actual = os.path.join(ruta, archivo)
        ruta_nueva = os.path.join(ruta, nuevo_nombre)

        os.rename(ruta_actual, ruta_nueva)

        print(f"{archivo} -> {nuevo_nombre}")

        contador += 1