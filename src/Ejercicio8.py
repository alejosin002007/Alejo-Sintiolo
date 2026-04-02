import string
def ejercicio_8():
    # MINUSCULAS
    minsc = string.ascii_lowercase
    # MAYUSCULAS
    mayus = string.ascii_uppercase
    #MAYUSCULAS (A-Z) VAN DEL 65 al 90, Y LAS LETRAS MINUSCULAS (a-z) VAN DEL 97 AL 122
    frase = input("Ingrese un mensaje: ")
    num = int(input("Ingrese el desplazamiento: "))
    lista = list(frase)
    tam = 0
    #ACA SE REALIZAN LOS DESPLAZAMIENTOS EN CADA LETRA
    for letter in lista:
        for j in range(0,num):
            if letter in minsc:
                code = ord(letter)#SE PASA LA LETRA A CODIGO ASCII
                if code==122:
                    code = 97
                    letter = chr(code)#SE PASA EL CODIGO ASCII A LETRA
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
    #SE HACE LO MISMO QUE EL ANTERIOR SOLO QUE SE RESTAN LOS DE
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
