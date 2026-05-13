#||||||||||||||||||||||||||||TIPOS DE DATOS SIMPLES|||||||||||||||||||||||||||||||||||||
#ejercicio 1
# print(((3+2)/(2*5))**2)
# ejercicio 2
# nro=float(input("Numero de horas trabajadas: "))
# costexh=float(input("Introduce lo que cobras por hora: "))
# print("Tu paga es: ",nro*costexh)
#ejercicio 3
# n=int(input("Introduce un numero: "))
# suma=n*(n+1)/2
# print(suma)
#ejercicio 4
# round redondea el numero en 2 decimales
# peso=input("Peso en kg: ")
# estatura=input("Estatura en metros: ")
# imc= round(float(peso)/float(estatura)**2,2)
# print(f"Tu indice de masa corporal es "+ str(imc))
#ejercicio 5
# n = input("Introduce el dividendo (entero): ")
# m = input("Introduce el divisor (entero): ")
# print(n + " entre " +  m + " da un cociente " + str(int(n) // int(m)) + " y un resto " + str(int(n) % int(m)))
# Ejercicio 6
# cantidad=float(input("¿Cantidad a invertir? "))
# interes=float(input("¿Interes porcentual anual? "))
# años=int(input("¿Años?"))
# print("Capital final: "+str(round(cantidad*(interes/100+1)**años,2)))
# Ejercicio 7
# peso_payasos=112
# peso_muñecas=75
# payasos=int(input("Introduce el número de payasos a enviar:"))
# muñecas=int(input("Introduce el número de muñecas a enviar"))
# peso_total= peso_payasos*payasos+peso_muñecas*muñecas
# print("El peso total del paquete es "+str(peso_total))
#Ejercicio 8
# inversion = float(input("Introduce la inversión inicial: "))
# interes = 0.04
# balance1 = inversion * (1 + interes)
# print("Balance tras el primer año:" + str(round(balance1, 2)))
# balance2 = balance1 * (1 + interes)
# print("Balance tras el segundo año:" + str(round(balance2, 2)))
# balance3 = balance2 * (1 + interes)
# print("Balance tras el tercer año:" + str(round(balance3, 2)))
# Ejercicio 12
# barras = int(input("Introduce el número de barras vendidas que no son frescas: "))
# precio = 3.49 
# descuento = 0.6
# coste = barras * precio * (1 - descuento)
# print("El coste de una barra fresca es " + str(precio) + "€")
# print("El descuento sobre una barra no fresca es " + str(descuento * 100) + "%")
# print("El coste final a pagar es " + str(round(coste, 2)) + "€")
#|||||||||||||||||||||||||||||||CADENAS DE TEXTO|||||||||||||||||||||||||||||||
# ejercicio 1
# nombre=input("¿Cual es su nombre? ")
# numero=int(input("Escribe un numero entero: "))
# print((nombre+"\n")*numero)
# Ejercicio 2
# nombreCompleto=input("Escribe tu nombre completo: ")
# print(nombreCompleto.lower(),"\n",nombreCompleto.upper(),"\n",nombreCompleto.title())
# Ejercicio 3
# name=input("¿nombre? ").upper()
# print(name," tiene ", len(name), " letras.")
# Ejercicio 4
# numero=input("Introduce tu numero telefonico: ")
# print(f"Tu numero telefonico es: ",numero[4:-3])
#Ejercicio 5
# invert=input("Escribe una frase: ")
# print(invert[::-1])#buen codigo para invertir textos
#Ejercicio 6
# frase=input("Introduce una frase: ")
# vocal=input("Introduce una vocal: ")
#codigo para reemplazar texto a remplazar y a que se desea convertir in replace
# print(frase.replace(vocal,vocal.upper()))
# Ejercicio 7 
# email = input("Introduce tu correo electrónico: ")
# print(email[:email.find('@')] + '@ceu.es')#buen codigo para buscar lo que se necesita y agregarlo
# Ejercicio 8
# precio=input("precio del producto: ")
# print(precio[:precio.find(".")]," euros y ", precio[precio.find(".")+1:],"céntimos.")
#Ejercicio 9
# fecha=input("introduce tu fecha de nacimiento en formato dd/mm/aaaa: ")
# #[aparece:no aparece] el dos puntos se lee como "hasta", un espacio vacio se lee como 0
# print("Dia",fecha[:2])
# print("Mes",fecha[3:5])
# print("Año",fecha[6:])
# #otra forma de hacerlo
# fecha = input("Introduce la fecha de tu nacimiento en formato día/mes/año: ")
# dia = fecha[:fecha.find('/')]
# mesaño = fecha[fecha.find('/')+1:]
# mes = mesaño[:mesaño.find('/')]
# año = mesaño[mesaño.find('/')+1:]
# print('Día', dia)
# print('Mes', mes)
# print('Año', año)
#||||||||||||||||||||||||||||||||CONDICIONALES||||||||||||||||||||||||||
# #ejercicio 1
# edad=int(input("Cual es su edad? "))
# if edad>=18:
#     print("Eres mayor de edad")
# else:
#     print("Eres menor de edad")
# #ejercicio 2
# contra="contraseña"
# contraseña=input("cual es la contraseña? ")
# if contra==contraseña.lower():
#     print("Correcto")
# else:
#     print("Algo salió mal")
# #ejercicio 3
# uno=float(input("dividendo numero: "))
# dos=float(input("divisor numero: "))
# if uno or dos==0:
#     print("¡ERROR!")
# else:
#     print(uno/dos)
# ejercicio 4
# numero=int(input("ingrese número: "))
# if numero%2==0:
#     print(f"El número {numero} es par")
# else:
#     print(f"El número {numero} es impar")
# ejercicio 5
# edad=int(input("Cual es tu edad? "))
# ingreso=float(input("De cuanto es tu ingreso mensual? "))
# if edad>16 and ingreso>=1000:
#     print("Puede tributar")
# else:
#     print("No puede tributar")
#ejercicio 6
# name=input("cual es su nombre?")
# genero= input("cual es tu sexo (M o H)?")
# if genero=="M":
#     if name.lower()<"m":
#         group="A"
#     else:
#         group="B"
# else:
#     if name.lower()>"n":
#         group="A"
#     else:
#         group="B"
# print("Tu grupo es "+group)
#|||||||||||||||||||||||||||||||||||BUCLES|||||||||||||||||||||||||||
#ejercicio 1
# palabra=input("escribe algo: ")
# for i in range(10):
#     print(palabra)
#ejercicio 2
# edad=int(input("cual es su edad?"))
# for i in range(edad+1):
#     print(f"haz cumplido {i+1} años.")
#ejercicio 3
# numeroEnt=int(input("Escribe numero entero positivo: "))
# for i in range(numeroEnt):
#     if i%2!=0:   
#         print(i,end=",")
# # ejercicio 4
# num=int(input("digite un numero entero: "))
# for i in range(num,-1,-1):
#     print(i,end=", ")
#ejercicio 5
# capital=float(input("introduce cantidad a invertir: "))
# interes=float(input("interes anual: "))
# años=int(input("numero de años: "))
# for i in range(años):
#     capital*=1+interes/100
#     print(f"año {i+1} de inversion, capital obtenida {capital}")
#ejercicio 6
# numInt=int(input("Escribe un numero entero: "))
# for i in range(numInt):
#     print(i*"*")
#ejercicio 7
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(i*j, end="\t")
#     print("")
# #ejercicio 8
# num=int(input("escribe un numero entero: "))
# for i in range(1,num+1,2):
#     for j in range(i,0,-2):
#         print(j,end=" ")
#     print("")
#ejercicio 9
# while True:
#     try:
#         var="contraseña"
#         intro=input("Cual es la contraseña: ").lower()
#         if intro==var:
#             print("CORRECTO")
#             break
#     finally:
#         if intro==var:
#             break
#         print("Vuelve a intentarlo")
# otra forma de hacer lo mismo    
# key = "contraseña"
# password =""
# while password != key:
#     password = input("Introduce la contraseña: ")
# print("Contraseña correcta")


#||||||||||||||||||como usar el try and except|||||||||||||||||
# try:
#     num1 = int(input("Enter a number: "))
#     num2 = int(input("Enter another number: "))
#     result = num1 / num2
#     print(f"The result of the division is: {result}")
# except ValueError:
#     print("Invalid input. Please enter valid integers.")
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")
# except Exception as e:
#     print(f"An unexpected error occurred: {e}")
# else:
#     print("Division performed successfully.")
# finally:
#     print("Execution of the try-except block is complete.")



#ejercicio 10
# n = int(input("Introduce un número entero positivo mayor que 2: "))
# i = 2
# while n % i != 0:
#     i += 1
# if i == n:
#     print(str(n) + " es primo")
# else:
#     print(str(n) + " no es primo")
#ejercicio 11
# palabra=input("escribe una palabra: ")
# # range(inicio, fin, paso)
# for i in range(len(palabra)-1,-1,-1):
#     print(palabra[i])
#ejercicio 12
# frase=input("Frase del dia: ").lower()
# letra=input("buscar la letra en la frase: ").lower()
# contador=0
# for i in frase:
#     if letra == i:
#         contador+=1
        
# print(f"\n\nEn la frase: {frase} \nExisten: {contador} del caracter {letra}")
#ejercicio 13
# while True:
#     decir=input("Decir: ").lower()
#     if decir=="salir":
#         break
#     print(decir)
#||||||||||||||||||||||||||||||||||||||LISTAS Y TUPLAS|||||||||||||||||||||||||||||
# Ejercicio 1
# asignaturas=["Matemáticas","Física","Química","Historia","Lengua"]
# scores=[]
# for o in asignaturas:
#     score=input(f"¿Que nota has sacado en {o}?")#crear una variable nueva con un input solo para hacer el trabajo de añadir
#     scores.append(score)#append sirve para agregar al ultimo elemento
# for i in range(len(asignaturas)):
#     print(f"En {asignaturas[i]} has sacado: {scores[i]}")
# ejercicio 2 
# loteria=[]
# count=0
# while count<=6:
#     count+=1
#     nro=int(input("Introduce numero ganador:"))
#     loteria.append(nro)
#     loteria.sort(reverse=True)#ordenar los datos de la lista de menor a mayor pero como esta en reversa pues se hace de mayor a menor
# print(loteria)
#ejercicio 3
# list1=[1,2,3,4,5,6,7,8,9,10]
# list1.sort(reverse=True)
# print(list1)
# #existen diferentes formas de hacerlo
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in range(1, 11):
#     print(numbers[-i], end=", ")
#ejercicio 4
# subjects = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
# passed = []
# for subject in subjects:
#     score = float(input("¿Qué nota has sacado en " + subject + "? "))
#     if score >= 13:
#         passed.append(subject)
# for gaa in passed:
#     subjects.remove(gaa)
# print("Tienes que repetir ", subjects)
#OTRO EJEMPLO QUE HICE YO MISMO QUE SOLO APARECERAN LOS NUMERO NO PERMITIDOS
# list1=[1,2,3,4,5,6]
# no_permitido=[]
# for i in list1:
#     permitir=input(f"desea permitir el numero {i}: ").lower()
#     if permitir=="si":
#         no_permitido.append(i)
# for o in no_permitido:
#     list1.remove(o)
# print(f"aqui se encuentran los numero que no han sido permitidos {list1}")
#EJERCICIO 5
# una=1
# while True: #una<=5:
#     # una+=1
#     palindromo=input("ingresa una palabra: ")
#     obj=[palindromo]
    
#     for i in obj:
#         if i == palindromo[::-1] :
#             print("Palindromo")
#         else:
#             print("No es palindromo")
#EJERCICIO 6
# palabra=input("Escribe una palabra: ").lower()
# vocales=["a","e","i","o","u"]
# for vocal in vocales:  
#     count=0
#     for letra in palabra:
#         if letra==vocal:
#             count+=1
#     print(f"La vocal {vocal} aparece {count} veces")
#ejercicio 7
# precios=[50,75,46,22,80,65,8]
# precios.sort()
# print(precios)
# print(f"precio mínimo es {min(precios)}")
# print(f"precio máximo es {max(precios)}")
#||||||||||||||||||||||||||||DICCIONARIOS|||||||||||||||||||||||||
# monedas = {'Euro':'€', 'Dollar':'$', 'Yen':'¥'}
# moneda = input("Introduce una divisa: ")
# print(monedas.get(moneda.title(), "La divisa no está."))


# ppt={1:"piedra",2:"papel",3:"tijera"}
# eleccion=int(input("elige: "))

# if eleccion in ppt:
#     print(f"elegiste {ppt.get(eleccion)}")
    
# while True:
#     vender={"polo":35,"minifalda":35,"botas":75,"pantalon":45,"casaca":60}
#     buscar=input("¿Que ropa deseas averiguar el precio?  ").lower()
#     if buscar in vender:
#         print(f"{buscar} el precio es de S/.{vender.get(buscar)}")
#     else:
#         print("Ese articulo no está disponible")

# noAsig=input("introduce: ")

# if noAsig is not None:
#     print("vuelve a introducir")
# else:
#     print("muy bien")
# frutas["manzana"]
# print(frutas.get("manzana"))
#############get se usa para acceder al diccionario################
#ejercicio 2
# nombre=input("¿Cual es tu nombre? ").title()
# edad= str(input("¿Cual es tu edad? ")).title()
# direccion= str(input("¿Cual es tu dirección? ")).title()
# telefono=str(input("¿Cual es tu numero telefónico? ")).title()
# diccionario={"nombre":nombre,"edad":edad,"direccion":direccion,"telefono":telefono}
# print(f"{diccionario["nombre"]} tiene {diccionario["edad"]} años, vive en {diccionario["direccion"]} y su número de teléfono es {diccionario["telefono"]}")
# for i in info:
#     info={"nombre": i,"edad": i,"direccion": i,"telefono":i }
#     añadir=input(f"ingrese su {info.get}: ")
#     info.append(añadir)
# print(i)
#ejercicio 3
# frutas={"Plátano":1.35,"Manzana":0.80,"Pera":0.85,"Naranja":0.70}
# fruta=input("¿Que fruta deseas comprar?  ").title()
# kilo=float(input("¿Cuantos kilos deseas comprar?  "))

# for i in frutas:
#     if fruta in i:
#         print(f"{kilo}kg. de {fruta} cuesta en total S/.{frutas.get(fruta)*kilo}")
#ejercicio 5
# asignaturas={'Matemáticas':6,'Física':4,'Química':5}
# total=0
# for i in asignaturas:
#     print(f"{i} tiene {asignaturas.get(i)} créditos")
#     total=asignaturas.get(i)+total
# print(f"Total: {total} créditos")
#otra forma de hacerlo
# curso = {'Matemáticas': 6, 'Física': 4, 'Química': 5}
# total_creditos = 0
# for asignatura, creditos in curso.items():#items() integra el diccionario al bucle
#     print(asignatura, 'tiene', creditos, 'créditos')
#     total_creditos += creditos
# print('Número total de créditos del curso: ', total_creditos)
# vacio={}
# continuar=True
# while True:
#     dato1=input("Que información desea llenar: ").title()
#     dato2=input(f"{dato1}: ").title()
#     vacio[dato1]=dato2
#     print(vacio)
#     continuar=input("¿Quieres añadir más información (Si/No)? ").lower()
#     if continuar=="si":
#         continuar
#     else:
#         break
# articulo={}
# total=0
# while True:
#     cosa=input("¿Que articulo desea adquirir?  ").title()
#     precio=float(input("¿Cual es su precio?  "))
#     articulo[cosa]=precio
#     continuar=input("¿Seguir adquiriendo articulos (Si/No)?  ").lower()
#     total=precio+total
#     if continuar=="si"or"s":
#         continue
#     else:
#         break
# print("====Lista de la compra====")
# for i,o in articulo.items():
#     print(i ,":",o)
# print("Total:  ",total)
#######
#10 espacios de alto y 17 de ancho
# diecisiete= "#"*17
# cuatro="#"*4
# a=f"\n      #####\n     #######\n    #########\n   ####   ####\n  ####     ####\n ####       ####\n{diecisiete}\n{diecisiete}\n####         ####\n####         ####"
# b="\n##############\n####        ####\n####        ####\n####      ####\n###############\n####        ####\n####         ####\n####        ####\n####        ####\n###############"
# c="\n    ######### \n  #############\n ####        #####\n####         ##### \n####\n####\n####         ##### \n####        #####\n  ##############\n   ##########"
# d="\n#############\n####       #### \n####         ###\n####           ###\n####           ###\n####           ###\n####           ###\n####          ###\n####       ####\n#############"
# e=f"\n{diecisiete}\n################\n####\n####\n{diecisiete}\n################\n####\n####\n{diecisiete}\n################"
# f=f"\n{diecisiete}\n################\n#####\n#####\n################\n###############\n#####\n#####\n#####\n#####"
# g="\n     ######### \n   #############\n #### \n####      \n####\n####      #########\n####        ##### \n####        #####\n  ##############\n   ##########"
# h=f"\n####         ####\n####         ####\n####         ####\n{diecisiete}\n{diecisiete}\n{diecisiete}\n{diecisiete}\n####         ####\n####         ####\n####         ####"
# i="\n#########\n  #####\n  #####\n  #####\n  #####\n  #####\n  #####\n  #####\n  #####\n#########"
# j=f"\n{diecisiete}\n{diecisiete}\n           ######\n           ######\n           ######\n           ######\n####       ######\n####       ######\n################\n###############"
# k="\n####           #####\n####         #####\n####       #####\n####     #####\n############\n############\n####     #####\n####       #####\n####         #####\n####           #####"
# l=f"\n####\n####\n####\n####\n####\n####\n####\n####\n{diecisiete}\n{diecisiete}"
# m="\n######      #####\n#######    ######\n###  ###  ### ###\n###    ####   ###\n###     ##    ###\n###           ###\n###           ###\n###           ###\n###           ###\n###           ###"
# n="\n#####        ####\n######       ####\n########     ####\n#### ####    ####\n####  ####   ####\n####   ####  ####\n####    #### ####\n####     ########\n####       ######\n####        #####"
# ñ="\n   #####    #####\n####    #####\n\n#####        ####\n######       ####\n########     ####\n#### ####    ####\n####  ####   ####\n####   ####  ####\n####    #### ####\n####     ########\n####       ######\n####        #####"
# o="\n    ######### \n  #############\n####        ####\n###          ####\n###          ####\n###          ####\n###          #### \n ###        ####\n  ############\n    #########"
# p="\n############\n####       #####\n####         ####\n####         ####\n####        ####\n####     #####\n############\n####\n####\n####"
# q="\n    ##########  #\n  #############\n ###         ###\n###           ###\n###           ###\n###           ###\n###           ###\n ###   ####  ###\n  ###     #####  \n   ########   ####"
# r="\n###############\n####        ####\n####         ####\n####        ####\n####        ####\n###############\n####       #####\n####        #####\n####         #####\n####          #####"
# s=f"\n{diecisiete}\n{diecisiete}\n########   \n########\n{diecisiete}\n{diecisiete}\n        #########\n        #########\n{diecisiete}\n{diecisiete}"
# t=f"\n{diecisiete}\n{diecisiete}\n      #####\n      #####\n      #####\n      #####             \n      #####\n      #####\n      #####\n      #####"
# u="\n#####       ##### \n#####       #####\n#####       #####\n#####       ##### \n#####       #####\n#####       #####\n#####       #####\n #####     #####\n  #############\n    #########"
# v="\n#####          ######\n#####         ######\n#####        ######\n#####       ######\n#####      ######\n######    ######\n######  ######\n############\n ##########\n ########\n  ######"
# wi="\n#####             #####\n###                ###\n###               ###\n###              ###\n###             ###\n###      ##    ###\n###    ####   ###  \n###  ######  ###\n######  ### ###\n###    ######"
# x="\n####          ####\n ####        ####\n  ####      ####\n   ####    ####\n    ########## \n    ##########\n   ####    ####\n  ####      ####\n ####        ####\n####          ####"
# y="\n####        ####\n ####      ####\n  ####    ####\n   ####  ####\n    ########\n     ######\n      ####\n      ####\n      ####\n      ####"
# z=f"\n{diecisiete}\n           ######\n         ######\n       ######\n     ######\n   ######\n ######\n#####\n{diecisiete}"
# espacio="\n\n\n\n\n"
# palito=f"\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}\n{cuatro}"

# lista_letras={"a":a,"b":b,"c":c,"d":d,"e":e,"f":f,"g":g,"h":h,"i":i,"j":j,"j":j,"k":k,"l":l,"m":m,"n":n,"ñ":ñ,"o":o,"p":p,"q":q,"r":r,"s":s,"t":t,"u":u,"v":v,"w":wi,"x":x,"y":y,"z":z,"|":palito," ":espacio}
# mostrar=[]
# escribe=input("escribe algo: ").lower()
# for i in escribe:
#     print(lista_letras.get(i),end="\n")
# diccionario={}
# palabras=input("Introduce palabras y traducciones en formato (palabra en español:traduccion al ingles) separadas por comas: ")
# for i in palabras.split(","):
#     clave,valor=i.split(":")
#     diccionario[clave]=valor
# frase=input("Introduce una frase en español: ")
# for i in frase.split():
#     if i in diccionario:
#         print(diccionario[i],end=" ")
#     else:
#         print(i,end=" ")
#ejemplo de in en for 
# for fruta in "manzana":
#     print(fruta)
# ejemplo de in en if
# colores = {"rojo": "red", "azul": "blue"}
# busqueda=input("busca algo en el diccionario: ")
# if busqueda in colores:
#     print("Sí está.", colores.get(busqueda))
# else:
#     print("No está.")
# for i in [1, 2, 3]:
#     print(i)
# for i in (10, 20, 30):
#     print(i)
# for i in "hola":
#     print(i)

# ejemplos del uso de not, not invierte el valor booleano si es True el resultado es False y viceversa
# while True:
#     nombre=input("Ingresa tu nombre: ")
    
#     if not nombre:
#         print("No escribiste nada.")
#     else:
#         print(f"Hola, {nombre}")
#         break
# nombre=input("introduce tu nombre: ")
# while not nombre:
#     nom=input("No haz introducido nada vuelve a intentarlo: ")
#     if not nom:
#         print("vuelve a intentarlo.")
#     else:
#         print("lo haz hecho bien.")
#         nombre=nom
#         break
# print(f"Hola, {nombre} Bienvenido.")
# for i in "manzana":
#     if i not in "aeiou":   # Si la letra no es vocal #por el for es que las vocales se separan cada una como un elemento uno por uno
        
#         #se lee i esta en "aeiou" y luego inviertes el valor es la formula que yo conozco
#         print(i)
# el uso de is
# a = [1, 2, 3]
# b = a  # b apunta al mismo objeto que a
# print(a is b)   # ✅ True

# x=None
# if x is None:
#     print("x no tiene valor todavia")
# def bucle(nombre):
    
#     print(f"Bienvenido {nombre}")
# saludo=input("Escribe tu nombre: ")
# bucle(saludo)

# for i in "hola":
#     print(i)
# for o in i:
#     print(o)
#censurar palabras
# texto=input("Escribe algo: ")
# prohibido="qzx"
# for letra in texto:
#     if letra in prohibido:
#         print("*",end="")
#     else:
#         print(letra,end="")
#transformar texto letra por letra(cifrado simple)
# import random
# texto = input("Texto a codificar: ")
# resultado = ""

# for letra in texto:
#     resultado += chr(ord(letra) + random.randint(1,10))  # cambia cada letra por la siguiente en el código ASCII

# print("Texto cifrado:", resultado)

# print(ord("a"))
# print(chr(97))
# print("hola",end="!")
# |||||||||||||||||||||||||||||||||FUNCIONES|||||||||||||||||||||||||||||||||||
# ejercicio 1
# def saludo(hola):
#     print(hola)
#     return    
# saludo("Hola amiga")
# def nombre(name):
#     print(f"¡Hola, {name}!")
# name1=input("Escribe tu nombre: ")
# nombre(name1)
# def factorial(numero):
#     tmp=1
#     for i in range(numero):
#         tmp*=i+1
#     print(tmp)
#     return tmp

# num=int(input("Escribe número: "))
# factorial(num)
# def x(xd):
#     if xd==1:
#         print("hola mundo")
#         return  #return hace que devuelva la impresion de arriba y corte funcion es como un break fusionado con print
#     print("no")
# x(1)
# def porcentaje(cantidad):
#     total=cantidad*21/100
#     print(total)
# cant=float(input("Introduce la cantidad: "))
# # porcent=float(input("Introduce el porcentaje IVA: "))
# total(cant)
#ejercicio 5
# def circle_area(radius):
#     """Función que calcula el area de un círculo.
#     Parámetros
#     radius: Es el radio del círculo.
#     Devuelve el área del círculo de radio radius. 
#     """
#     pi = 3.1415
#     return pi*radius**2

# def cilinder_volume(radius, high):
#     """Función que calcula el volumen de un cilindro.
#     Parámetros
#     radius: Es el radio de la base del cilindro.
#     high: Es la altura del cilindro.
#     Devuelve el volumen del clindro de radio radius y altura high.
#     """
#     return circle_area(radius)*high

# print(cilinder_volume(3,5))
#ejercicio 6
# def lista(sample):
#     return round(sum(sample)/len(sample),2)

# print(lista([12,3,2,4,20,15]))
# mi_lista=[1,10,2,20,3,30]
# mi_lista.sort(reverse=True)
# print(mi_lista)
# ejercicio 10
# def to_decimal(n):
#     """Función que convierte un número binario en decimal.
#     Parámetros:
#         - n: Es una cadena de ceros y unos.
#     Devuelve:
#         El número decimal correspondiente a n.
#     """
#     n = list(n)
#     n.reverse()
#     decimal = 0
#     for i in range(len(n)):
#         decimal += int(n[i]) * 2 ** i
#     return decimal

# def to_binary(n):
#     """Función que convierte un número decimal en binario.
#     Parámetros:
#         - n: Es un número entero.
#     Devuelve:
#         El número binario correspondiente a n.
#     """
#     binary = []
#     while n > 0:
#         binary.append(str(n % 2))
#         n //= 2
#     binary.reverse()
#     return ''.join(binary)

# print(to_decimal('10110'))
# print(to_binary(22))
# print(to_decimal(to_binary(22)))
# print(to_binary(to_decimal('10110')))
###########################DEPURACION CORRECCION DE ERRORES####################
# ejercicio 1
# contraseña = input("Introduce la contraseña: ")
# if contraseña in ['sesamo']:
#   print('Pasa')
# else:
#   print('No pasa')
# ejercicio 2
# base = float(input('Introduce la base imponible de la factura: '))

# def aplica_iva(base, iva = 21):
#     base += base * iva / 100
#     return base 
# print(aplica_iva(base))
# ejercicio 3
# u = [1, 2, 3]
# v = [4, 5, 6]

# def producto_escalar(u, v):
#     for i in range(len(u)):
#         u[i] *= v[i]
#     return sum(u)

# print(producto_escalar(u, v))
###########################Libreria pandas##############################
# ejercicio 1
# import pandas as pd
# inicio = int(input("introduce el año inicial: "))
# fin = int(input("introduce el año final: "))
# ventas={}
# for i in range(inicio,fin+1):
#     ventas[i]=float(input("introduce las ventas del año"+ str(i)+": "))
# ventas= pd.Series(ventas)
# print(f"Ventas\n{ventas}")
# print(f"Ventas con descuento\n{ventas*0.9}")
############################Libreria _matplotlib###########################
# ejercicio 1
# import matplotlib.pyplot as plt
# # Preguntamos por el año inicial
# inicio = int(input('Introduce el año inicial: '))
# # Preguntamos por el año final
# fin = int(input('Introduce el año final: '))
# # Definimos un diccionario vacío para guardar las ventas de cada año
# ventas = {}
# # Bucle iterativo para preguntar las ventas de cada año y guardarlas en el diccionario
# # i toma como valores los años desde el año de inicio hasta el año final
# for i in range(inicio, fin+1):
#     # Preguntamos por las ventas del año i y las guardamos en el diccionario con la clave el año y el valor las ventas
#     ventas[i] = float(input('Introduce las ventas del año ' + str(i) +': '))
# # Definimos la figura y los ejes del gráfico con Matplotlib
# fig, ax = plt.subplots()
# # Dibujamos la línea con las ventas a partir del diccionario
# ax.plot(ventas.keys(), ventas.values())
# # Mostarmos el gráfico por pantalla
# plt.show()