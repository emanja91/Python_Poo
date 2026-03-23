class Estudiante:
    def __init__(self, documento, nombre, edad, programa):
        self.documento = documento
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def __str__(self):
        return (
            f"Documento: {self.documento} | "
            f"Nombre: {self.nombre} | "
            f"Edad: {self.edad} | "
            f"Programa: {self.programa}"
        )
