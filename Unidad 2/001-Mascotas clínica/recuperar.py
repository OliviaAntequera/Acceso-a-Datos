# Paso 8. Recuperar los datos


def recuperar(cursor):
    cursor.execute("SELECT Identificador, nombre, edad FROM mascotas")
    filas = cursor.fetchall()

    recuperadas = []
    for (id_mascota, nombre, edad) in filas:
        cursor.execute(
            "SELECT valor FROM mascotas_vacunas WHERE mascotas_id = %s",
            (id_mascota,))
        vacunas = [fila[0] for fila in cursor.fetchall()]
        recuperadas.append({"nombre": nombre, "edad": edad, "vacunas": vacunas})

    return recuperadas
