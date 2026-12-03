# Paso 3. La conexión
import mysql.connector


def conectar():
    conn = mysql.connector.connect(
        host="localhost",
        user="desfase",
        password="desfase",
        database="desfase"
    )
    cursor = conn.cursor()  # el mensajero de nuestras órdenes
    return conn, cursor
