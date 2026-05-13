print("elige cualquier opción por número\n 1. Suma\n 2. Resta \n 3. Multiplicacion \n 4. Division\n 5. Cociente")
elegir =int(input("Elegido: "))
num1 = float(input("Introduce el PRIMER número: "))
num2 = float(input("Introduce el SEGUNDO número: "))


if elegir==1:
    suma=num1+num2
    print(suma)
elif elegir==2:
    resta=num1-num2
    print(resta)
elif elegir==3:
    multiplicar=num1*num2
    print(multiplicar)
elif elegir==4:
    dividir=num1/num2
    print(dividir)
elif elegir==5:
    cociente=num1%num2
    print(cociente)
    
#i=1
#while i <= 10:
#    print("numero: ",i)
#    i+=1


#for i in range(1,10):
#   print("numero1: ",i)

#recorrer lista
#for letra in "Python":
#    print(letra)
    
    
#Listas, tuplas y diccionarios 
#frutas= ["manzana","pera","uva"]
#frutas.append("naranja")#agregar
#print(frutas[0])

#Tupla (inmatable)
#punto = (10,20)

#diccionario
#persona={"nombre":"Ana","edad":25}
#print(persona["nombre"])

#def saludar(nombre):
#    return f"Hola, {nombre}"
#print(saludar("Carlos"))