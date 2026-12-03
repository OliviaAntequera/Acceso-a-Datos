
import csv
import json

# Paso 1 y 2: leer CSV y convertir a diccionarios
contactos = []

archivo_csv = open("datos.csv", "r")
lector = csv.reader(archivo_csv)

siguiente = False

for fila in lector:
    if not siguiente:  # Saltamos la cabecera
        siguiente = True
        continue

    contacto = {
        "nombre": fila[0],
        "apellidos": fila[1],
        "telefono": fila[2]
    }

    contactos.append(contacto)

archivo_csv.close()


# Paso 4: guardar en JSON
archivo_json = open("contactos.json", "w")

json.dump(contactos, archivo_json, indent=4)

archivo_json.close()


# Paso 5: escribir el log
archivo_log = open("log.txt", "w")

for c in contactos:
    archivo_log.write("Contacto añadido: " + c["nombre"] + " " + c["apellidos"] + "\n")

archivo_log.close()


# Paso 6: leer el log y contar
archivo_log = open("log.txt", "r")

lineas = archivo_log.readlines()

print("Total de contactos procesados:", len(lineas))

archivo_log.close()
