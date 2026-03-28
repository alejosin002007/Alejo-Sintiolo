"""8. Cifrado César
Implemente el cifrado César, que consiste en desplazar cada letra del alfabeto
una cantidad fija de posiciones. El programa debe:
Solicitar un mensaje al usuario.
Solicitar un valor de desplazamiento (número entero).
Mostrar el mensaje cifrado.
Mostrar el mensaje descifrado a partir del cifrado (para verificar que
funciona).
Las letras deben rotar (después de la Z viene la A). Los caracteres que no sean
letras (espacios, signos de puntuación, números) se mantienen sin cambios. Debe
funcionar tanto con mayúsculas como con minúsculas, preservando el formato
original.


Ejemplo de entrada y salida esperada:
Ingrese un mensaje: Hola Mundo!
Ingrese el desplazamiento: 3
Mensaje cifrado: Krod Pxqgr!
Mensaje descifrado: Hola Mundo!
"""  
import string


# Abecedario en minúsculas (a-z)
minsc = string.ascii_lowercase
# abcdefghijklmnopqrstuvwxyz


# Abecedario en mayúsculas (A-Z)
mayus = string.ascii_uppercase
# ABCDEFGHIJKLMNOPQRSTUVWXYZ


#mayúsculas (A-Z) van del 65 al 90, y las letras minúsculas (a-z) van del 97 al 122
frase = input("Ingrese un mensaje: ")
num = int(input("Ingrese el desplazamiento: "))


lista = list(frase)
tam = 0
for letter in lista:
    for j in range(0,num):
        if letter in minsc:
            code = ord(letter)
            if code==122:
                code = 97
                letter = chr(code)
            else:
                code += 1
                letter = chr(code)
        elif letter in mayus:
            code = ord(letter)
            if(code==90):
                code = 65
                letter = chr(code)
            else:
                code += 1
                letter = chr(code)
    lista[tam] = letter
    tam += 1


print("Mensaje cifrado: ","".join(lista))


tam = 0
for letter in lista:
    for j in range(0,num):
        if letter in minsc:
            code = ord(letter)
            if code==97:
                code = 122
                letter = chr(code)
            else:
                code -= 1
                letter = chr(code)
        elif letter in mayus:
            code = ord(letter)
            if(code==65):
                code = 90
                letter = chr(code)
            else:
                code -= 1
                letter = chr(code)
    lista[tam] = letter
    tam +=1
print("Mensaje descifrado: ","".join(lista))
