
import json

NOMBRE_FICHERO = "biblioteca.dat"


# Paso 1: leer el fichero
def leer_fichero():
    archivo = open(NOMBRE_FICHERO, "r")

    lineas = archivo.readlines()

    linea = lineas[0]

    archivo.close()

    return linea


# Paso 2: deserializar los libros
def deserializar_libros(linea):
    libros = json.loads(linea)

    return libros


# Paso 3: función principal
def main():
    linea = leer_fichero()

    print("Contenido del fichero:")
    print(linea)

    print("Tipo de dato:")
    print(type(linea))

    libros = deserializar_libros(linea)

    print("Lista de libros reconstruida:")
    print(libros)

    print("Tipo de dato:")
    print(type(libros))


if __name__ == "__main__":
    main()
