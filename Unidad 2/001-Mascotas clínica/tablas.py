# Pasos 4, 5 y 6. Borrar y crear las tablas


def borrar_tablas(cursor):
    # Primero mascotas_vacunas, porque depende de mascotas
    cursor.execute("DROP TABLE IF EXISTS mascotas_vacunas")
    cursor.execute("DROP TABLE IF EXISTS mascotas")


def crear_tabla_mascotas(cursor):
    cursor.execute("""
    CREATE TABLE mascotas (
        Identificador INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(255),
        edad INT
    )""")


def crear_tabla_vacunas(cursor):
    cursor.execute("""
    CREATE TABLE mascotas_vacunas (
        Identificador INT AUTO_INCREMENT PRIMARY KEY,
        mascotas_id INT,
        valor VARCHAR(255),
        FOREIGN KEY (mascotas_id) REFERENCES mascotas(Identificador)
    )""")


def preparar_tablas(cursor):
    borrar_tablas(cursor)
    crear_tabla_mascotas(cursor)
    crear_tabla_vacunas(cursor)
