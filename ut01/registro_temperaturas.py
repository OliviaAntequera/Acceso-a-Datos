FICHERO_TXT = "temperaturas.txt"
FICHERO_BIN = "temperaturas.bin"

def escribir_temperaturas():
    flujo = open(FICHERO_TXT, "w")
    flujo.write("20\n")
    flujo.write("22.5\n")
    flujo.write("19.7\n")
    flujo.close()

def leer_temperaturas():
    flujo = open(FICHERO_TXT, "r")
    contenido = flujo.read()
    flujo.close()
    print(contenido)

def saltar_primera_temperatura():
    flujo = open(FICHERO_TXT, "r")
    primera_ln = flujo.readline()
    posicion = flujo.tell()
    flujo.seek(0)
    flujo.seek(posicion)
    resto = flujo.read()
    flujo.close()
    print(resto)

def comprobar_fichero_configuracion():
    try:
        fichero = open("configuracion.txt", "r")
        fichero.close()
    except FileNotFoundError:
        print("ERROR -> el fichero no existe")

def guardar_numero_registros():
    datos = bytes([3])
 
    flujo_salida = open(FICHERO_BIN, "wb")
    flujo_salida.write(datos)
    flujo_salida.close()
 
    flujo_entrada = open(FICHERO_BIN, "rb")
    leido = flujo_entrada.read()
    flujo_entrada.close()
 
    print(f"Bytes escritos:  {list(datos)}")
    print(f"Bytes leídos:    {list(leido)}")
    print(f"Como número:     {leido[0]}")
 
def main():
    escribir_temperaturas()
    leer_temperaturas()
    saltar_primera_temperatura()
    comprobar_fichero_configuracion()
    guardar_numero_registros()


if __name__ == "__main__":
    main()