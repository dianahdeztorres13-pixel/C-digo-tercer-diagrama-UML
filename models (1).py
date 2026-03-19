class Material:
    def __init__(self, idMat, titulo, añoPubli, dispo=True):
        self.idMat=idMat
        self.titulo=titulo
        self.añoPubli=añoPubli
        self.dispo=dispo

class Libro(Material):
    def __init__(self, idMat, titulo, añoPubli, autor, isbn, genero):
        super().__init__(idMat, titulo, añoPubli)
        self.autor=autor
        self.isbn=isbn
        self.genero=genero

class Revista(Material):
    def __init__(self, idMat, titulo, añoPubli, edicion, periodicidad):
        super().__init__(idMat, titulo, añoPubli)
        self.edicion=edicion
        self.periodicidad=periodicidad

class MaterialDigital(Material):
    def __init__(self, idMat, titulo, añoPubli, tipoarchivo, urldescarga, tamanoMB):
        super().__init__(idMat, titulo, añoPubli)
        self.tipoArchivo=tipoarchivo
        self.urlDescarga=urldescarga
        self.tamanoMB=tamanoMB

class Persona:
    def __init__(self, nombre):
        self.nombre=nombre

class Usuario(Persona):
    def __init__(self, nombre, limitePrestamos):
        super().__init__(nombre)
        self.limitePrestamos=limitePrestamos
        self.listaActiva=[]   

class Bibliotecario(Persona):
    def gestionarPrestamo(self, prestamo):
        print("Préstamo gestionado")

    def transferirMaterial(self, sucursalDestino):
        print("Material transferido a", sucursalDestino.nombre)

class Sucursal:
    def __init__(self, idSucursal, nombre):
        self.idSucursal=idSucursal
        self.nombre=nombre
        self.catalogoLocal=[]  

class Prestamo:
    def __init__(self, idprestamo, fechainicio, fechadevolucion, usuario, material):
        self.idPrestamo=idprestamo
        self.fechaInicio=fechainicio
        self.fechaDevolucion=fechadevolucion
        self.usuario=usuario
        self.material=material

class Penalizacion:
    def __init__(self, monto, motivo, pagada=False):
        self.monto=monto
        self.motivo=motivo
        self.pagada=pagada

    def calcularMulta(self):
        return self.monto

    def bloquearUsuario(self):
        print("Usuario bloqueado por multa")

class Catalogo:
    def __init__(self):
        self.materiales=[]

    def buscarPorAutor(self, autor):
        for m in self.materiales:
            if hasattr(m, "autor") and m.autor == autor:
                print("Encontrado:", m.titulo)

    def buscarEnTodasSucursales(self, titulo):
        for m in self.materiales:
            if m.titulo == titulo:
                print("Disponible:", m.titulo)


