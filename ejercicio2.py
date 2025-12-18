class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"'{self.titulo}' prestado")
        else:
            print(f"'{self.titulo}' ya está prestado")

    def devolver(self):
        self.disponible = True
        print(f"'{self.titulo}' devuelto")

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanioMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanioMB = tamanioMB

    def prestar(self):
        print(f"'{self.titulo}' (digital) prestado - siempre disponible")

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        print("\nLista de libros:")
        for libro in self.libros:
            estado = "Disponible" if libro.disponible else "Prestado"
            print(f"- {libro.titulo} | {libro.autor} | {estado}")

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                libro.prestar()
                return
        print("Libro no encontrado")

    def buscar_por_autor(self, autor):
        print(f"\nLibros de {autor}:")
        for libro in self.libros:
            if libro.autor == autor:
                print(f"- {libro.titulo}")


# Libros físicos
l1 = Libro("El principito", "Saint-Exupéry", 1943)
l2 = Libro("Don Quijote", "Cervantes", 1605)
l3 = Libro("Cien años de soledad", "García Márquez", 1967)

# Libros digitales
d1 = LibroDigital("Python básico", "Juan Perez", 2020, "PDF", 5)
d2 = LibroDigital("POO fácil", "Juan Perez", 2021, "EPUB", 3)


biblio = Biblioteca()

biblio.agregar_libro(l1)
biblio.agregar_libro(l2)
biblio.agregar_libro(l3)
biblio.agregar_libro(d1)
biblio.agregar_libro(d2)

# Listar todos los libros
biblio.listar_libros()

# Prestar un libro físico
print("\nPrestando libro físico:")
biblio.prestar_libro("El principito")

# Prestar un libro digital 5 veces
print("\nPrestando libro digital 5 veces:")
for i in range(5):
    biblio.prestar_libro("Python básico")

# Intentar prestar un libro ya prestado
print("\nIntentando prestar libro ya prestado:")
biblio.prestar_libro("El principito")

# Buscar libros por autor
biblio.buscar_por_autor("Juan Perez")