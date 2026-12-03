# Guardar las mascotas de una clínica: ejecuta todos los pasos en orden
from datos import mascotas
from tipos import mostrar_tipos
from conexion import conectar
from tablas import preparar_tablas
from guardar import guardar
from recuperar import recuperar

mostrar_tipos(mascotas)            # Paso 2

conn, cursor = conectar()          # Paso 3
preparar_tablas(cursor)            # Pasos 4, 5 y 6
guardar(conn, cursor, mascotas)    # Paso 7

recuperadas = recuperar(cursor)    # Paso 8
print(recuperadas)

conn.close()
