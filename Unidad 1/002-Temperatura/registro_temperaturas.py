NOMBRE_FICHERO_TEMPERATURAS = "temperaturas.txt"
NOMBRE_FICHERO_CONTADOR = "contador.bin"


# Paso 1: escribir las temperaturas
def escribir_temperaturas():
    archivo = open(NOMBRE_FICHERO_TEMPERATURAS, "w")

    archivo.write("18.5\n")
    archivo.write("21.0\n")
    archivo.write("19.2\n")

    archivo.close()


# Paso 2: leer todas las temperaturas
def leer_temperaturas():
    archivo = open(NOMBRE_FICHERO_TEMPERATURAS, "r")

    contenido = archivo.read()

    archivo.close()

    print("Contenido del fichero:")
    print(contenido)


# Paso 3: saltar la primera temperatura usando seek() y tell()
def saltar_primera_temperatura():
    archivo = open(NOMBRE_FICHERO_TEMPERATURAS, "r")

    primera_linea = archivo.readline()

    posicion = archivo.tell()

    archivo.seek(0)

    archivo.seek(posicion)

    resto = archivo.read()

    print("Las dos últimas temperaturas:")
    print(resto)

    archivo.close()


# Paso 4: comprobar si existe el fichero de configuración
def comprobar_fichero_configuracion():
    try:
        archivo = open("configuracion.txt", "r")
        archivo.close()

    except FileNotFoundError:
        print("El fichero de configuración no existe.")


# Paso 5: guardar y leer el número de registros en binario
def guardar_numero_registros():
    numero = bytes([3])

    archivo = open(NOMBRE_FICHERO_CONTADOR, "wb")

    archivo.write(numero)

    archivo.close()

    archivo = open(NOMBRE_FICHERO_CONTADOR, "rb")

    dato = archivo.read()

    archivo.close()

    print("Número de registros guardados:", dato[0])


# Paso 6: función principal
def main():
    escribir_temperaturas()

    leer_temperaturas()

    saltar_primera_temperatura()

    comprobar_fichero_configuracion()

    guardar_numero_registros()

if __name__ == "__main__":
    main()
