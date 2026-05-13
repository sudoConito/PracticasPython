#las librerias tambien son mis archivos que hago cotidianamente y los puedo usar si existen clases, funciones o variables
# import sys as s
# import pygame as p
# import os as o
# import sqlite3 as sql
# se lee a si. De la libreria "sys" importar tal funciones o clases en este caso yo importe todos con *
# from sys import *
# print(dir(o))#package,spec,acos,floor

# creando una lista
txt="que tal"
lista=["lista",123,txt,True]
tupla=("tupla",12)
diccionario= {1:"piedra",
              2:"papel",
              3:"tijera"}
combinado= [("Stefano",21,"Lima"),
            ("Norka",22,"Lima"),
            ("Otilio",20,"Lima")]#la combinacion de lista con tupla el resultado es mas organizado

# for i in txt:
#     print(i)

# while len(txt)==7:
#     print(txt)
#     break
   
#Problematica
# con ctrl y } se puede comentar lineas automaticamente
# 1. si la contraseña tiene menor de 5 letras o digitos no permitir, el limite es 20 letras asi que si pasa tampoco porque excede el limite
# 2. no permitir contraseñas inseguras, faciles de descifrar como 1234 o pablito, etc
# 3. cifrar la contraseña (avanzado)
# 4. mandar la clave cifrada y entrar con eso con copia y pega(nuevo modo de contraseña) 
#funcion con contraseña con limite de letras
def clasico(numero):
    while True:
        try:
            break
        except ValueError:
            if len(numero)>5:
                print("")
            elif len(numero)<20:
                print("")
#hacer una funcion con bucle
num=input("escribe una contraseña segura: ")
clasico(num)