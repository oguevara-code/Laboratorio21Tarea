origen = open("imagen.jpg", "rb")

destino = open("copia_imagen.jpg", "wb")

contenido = origen.read()

destino.write(contenido)

origen.close()
destino.close()

print("Archivo binario copiado correctamente")