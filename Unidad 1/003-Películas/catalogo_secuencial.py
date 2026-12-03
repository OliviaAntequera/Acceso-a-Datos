# Paso 1: escribir varias películas
def escribir_varias_peliculas():
    peliculas = [
        "Matrix,148\n",
        "Titanic,195\n",
        "Avatar,162\n"
    ]
    archivo = open("peliculas_secuencial.txt", "w")
    archivo.writelines(peliculas)
    archivo.close()


# Paso 2: añadir una película
def anadir_una_pelicula():
    archivo = open("peliculas_secuencial.txt", "a")
    archivo.write("Gladiator,155\n")
    archivo.close()


# Paso 3: leer todo el contenido de golpe
def leer_todo_de_golpe():
    archivo = open("peliculas_secuencial.txt", "r")
    contenido = archivo.read()
    archivo.close()
    print("Contenido completo del catálogo:")
    print(contenido)


# Paso 4: leer línea a línea
def leer_linea_a_linea():
    archivo = open("peliculas_secuencial.txt", "r")
    print("Películas una a una:")
    linea = archivo.readline()

    while linea != "":
        print(linea.strip())
        linea = archivo.readline()

    archivo.close()


# Paso 5: función principal
def main():
    escribir_varias_peliculas()
    anadir_una_pelicula()
    leer_todo_de_golpe()
    leer_linea_a_linea()

if __name__ == "__main__":
    main()