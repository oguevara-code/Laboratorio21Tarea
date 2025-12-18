from geometria import Rectangulo, Triangulo, Circulo

# Crear objetos
r = Rectangulo(4, 6)
t = Triangulo(4, 3, 5, 5)
c = Circulo(5)

figuras = [r, t, c]

for f in figuras:
    print("Figura:", f.__class__.__name__)
    print("Área:", f.area())
    print("Perímetro:", f.perimetro())