class Estudiante:
    def __init__(self, Nombre, Edad, Grado):
        self.nombre = Nombre
        self.edad = Edad
        self.grado = Grado
    def estudiar(self):
        print("Estudiando...")
nombre=input("Digame su nombre: ")
edad=int(input("Ahora su edad: "))
grado=int(input("Por ultimo, su grado: "))
estudiante=Estudiante(nombre,edad,grado)

print (f''
       'DATOS DEL ESTUDIANTE: \n\n' \
       f'Nombre: {estudiante.nombre}\n' \
       f'Edad: {estudiante.edad}\n' \
       f'Grado: {estudiante.grado}')

while True:
    estudiar= input()
    if(estudiar.lower()=="estudiar"):
        estudiante.estudiar()