from models import *

libro1 = Libro(1, "El principito", 1943, "Antoine", "111", "Ficción")
libro2 = Libro(2, "Cien años de soledad", 1967, "García Márquez", "222", "Realismo")
libro3 = Libro(3, "Don Quijote", 1605, "Cervantes", "333", "Clásico")
libro4 = Libro(4, "Harry Potter", 1997, "Rowling", "444", "Fantasía")
libro5 = Libro(5, "It", 1986, "Stephen King", "555", "Terror")
revista1 = Revista(6, "National Geographic", 2022, 10, "Mensual")
revista2 = Revista(7, "Muy Interesante", 2023, 5, "Mensual")
digital1 = MaterialDigital(8, "Python PDF", 2021, "PDF", "link1", 2.5)
digital2 = MaterialDigital(9, "Java Ebook", 2020, "PDF", "link2", 3.0)
digital3 = MaterialDigital(10, "Historia Video", 2019, "MP4", "link3", 50.0)

usuario1 = Usuario("Diana", 3)

sucursal1 = Sucursal(1, "Sucursal Sonata")

sucursal1.catalogoLocal.append(libro1)
sucursal1.catalogoLocal.append(libro2)
sucursal1.catalogoLocal.append(libro3)
sucursal1.catalogoLocal.append(libro4)
sucursal1.catalogoLocal.append(libro5)
sucursal1.catalogoLocal.append(revista1)
sucursal1.catalogoLocal.append(revista2)
sucursal1.catalogoLocal.append(digital1)
sucursal1.catalogoLocal.append(digital2)
sucursal1.catalogoLocal.append(digital3)

prestamos = []

prestamos.append(Prestamo(1, "2026-03-01", "2026-03-10", usuario1, libro1))
prestamos.append(Prestamo(2, "2026-03-02", "2026-03-11", usuario1, libro2))
prestamos.append(Prestamo(3, "2026-03-03", "2026-03-12", usuario1, revista1))
prestamos.append(Prestamo(4, "2026-03-04", "2026-03-13", usuario1, digital1))
prestamos.append(Prestamo(5, "2026-03-05", "2026-03-14", usuario1, libro3))
prestamos.append(Prestamo(6, "2026-03-06", "2026-03-15", usuario1, revista2))
prestamos.append(Prestamo(7, "2026-03-07", "2026-03-16", usuario1, digital2))
prestamos.append(Prestamo(8, "2026-03-08", "2026-03-17", usuario1, libro4))
prestamos.append(Prestamo(9, "2026-03-09", "2026-03-18", usuario1, digital3))
prestamos.append(Prestamo(10, "2026-03-10", "2026-03-19", usuario1, libro5))

for p in prestamos:
    usuario1.listaActiva.append(p)

catalogo = Catalogo()

catalogo.materiales.append(libro1)
catalogo.materiales.append(libro2)
catalogo.materiales.append(libro3)
catalogo.materiales.append(libro4)
catalogo.materiales.append(libro5)
catalogo.materiales.append(revista1)
catalogo.materiales.append(revista2)
catalogo.materiales.append(digital1)
catalogo.materiales.append(digital2)
catalogo.materiales.append(digital3)

print("Buscar por autor Antoine:")
catalogo.buscarPorAutor("Antoine")

print("Buscar material Harry Potter:")
catalogo.buscarEnTodasSucursales("Harry Potter")