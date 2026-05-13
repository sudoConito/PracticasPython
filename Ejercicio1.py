class Estudiante:
    def __init__(self, Nombre, Edad, Grado):
        self.nombre = Nombre
        self.edad = Edad
        self.grado = Grado
    def estudiar(self):
        print(f"el estudiante {self.nombre} está estudiando.")
Estudiante1 = Estudiante("Juan", 20, 3)
print(Estudiante1.nombre)