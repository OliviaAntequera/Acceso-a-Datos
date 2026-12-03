import json

NOMBRE_FICHERO = "biblioteca.dat"


# Paso 1: crear la lista de libros
def crear_lista_libros():
    libros = [
        {
            "titulo": "El principito",
            "autor": "Antoine de Saint-Exupery",
            "anio": 1943,
            "paginas": 96
        },
        {
            "titulo": "Don Quijote de la Mancha",
            "autor": "Miguel de Cervantes",
            "anio": 1605,
            "paginas": 863
        },
        {
            "titulo": "1984",
            "autor": "George Orwell",
            "anio": 1949,
            "paginas": 328
        }
    ]
    return libros


# Paso 2: serializar los libros
def serializar_libros(libros):
    cadena = json.dumps(libros)

    print("Texto JSON:")
    print(cadena)

    print("Tipo de dato:")
    print(type(cadena))

    return cadena


# Paso 3: guardar la cadena en un fichero
def guardar_en_fichero(cadena):
    archivo = open(NOMBRE_FICHERO, "w")
    archivo.write(cadena)
    archivo.close()


# Paso 4: función principal
def main():
    libros = crear_lista_libros()

    print("Lista de libros:")
    print(libros)

    print("Tipo de dato:")
    print(type(libros))

    cadena = serializar_libros(libros)
    guardar_en_fichero(cadena)

if __name__ == "__main__":
    main()