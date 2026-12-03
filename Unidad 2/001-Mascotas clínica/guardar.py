# Paso 7. Guardar los datos


def guardar(conn, cursor, mascotas):
    for mascota in mascotas:
        cursor.execute(
            "INSERT INTO mascotas (nombre, edad) VALUES (%s, %s)",
            (mascota["nombre"], mascota["edad"]))
        id_mascota = cursor.lastrowid  # Toby recibe el 1 y Luna el 2

        for vacuna in mascota["vacunas"]:
            cursor.execute(
                "INSERT INTO mascotas_vacunas (mascotas_id, valor) "
                "VALUES (%s, %s)",
                (id_mascota, vacuna))

    conn.commit()  # confirma todos los cambios
