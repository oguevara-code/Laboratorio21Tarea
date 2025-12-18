origen = open("origen.txt", "r")

destino = open("destino.txt", "w")

contenido = origen.read()

destino.write(contenido)

origen.close()
destino.close()

print("Archivo de texto copiado correctamente")