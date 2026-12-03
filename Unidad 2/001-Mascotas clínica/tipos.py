# Paso 2. El tipo de cada dato
# str  -> columna VARCHAR
# int  -> columna INT
# list -> tabla aparte


def mostrar_tipos(mascotas):
    muestra = mascotas[0]
    for clave in muestra.keys():
        print(clave, type(muestra[clave]))
