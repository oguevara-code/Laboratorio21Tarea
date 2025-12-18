import math

class Figura:
    def area(self):
        pass

    def perimetro(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2*(self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, lado1, lado2, lado3):
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def area(self):
        s = (self.lado1 + self.lado2 + self.lado3)/2
        return math.sqrt((s * (s - self.lado1) * (s - self.lado2) * (s - self.lado3)))

    def perimetro(self):
        return self.lado1 + self.lado2 + self.lado3

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio


# Creacion de las figuras y mostrarlas

figuras = [Rectangulo(5, 10), Triangulo(3, 4, 5), Circulo(5)]

for figura in figuras:
    print("Figura: ", figura.__class__.__name__)
    print("Àrea:", figura.area())
    print("Perimetro:", figura.perimetro())