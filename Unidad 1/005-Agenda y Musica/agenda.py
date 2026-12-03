class Agenda:

    # Constructor
    def __init__(self, archivo):
        self.archivo = archivo

    # Guardar un amigo
    def guardar(self, nombre, telefono):
        archivo = open(self.archivo, "a")
        archivo.write(nombre + "," + telefono + "\n")
        archivo.close()

    # Leer los amigos
    def leer(self):
        archivo = open(self.archivo, "r")

        for linea in archivo:
            datos = linea.strip().split(",")
            print("Nombre:", datos[0], "- Telefono:", datos[1])

        archivo.close()

    # Reto opcional: contar amigos
    def contar(self):
        total = 0

        archivo = open(self.archivo, "r")

        for linea in archivo:
            total = total + 1

        archivo.close()

        return total


# PROGRAMA PRINCIPAL

print("--- MI AGENDA ---")

agenda = Agenda("agenda.csv")

agenda.guardar("Marta", "611222333")
agenda.guardar("Pablo", "622333444")
agenda.guardar("Lucia", "633444555")

agenda.leer()

print("Tengo", agenda.contar(), "amigos")
