text = """Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way
to do it.
Although that way may not be obvious at first unless you're
Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good
idea.
Namespaces are one honking great idea -- let's do more of
those!."""
def ejercicio_1():
    elem=""
    cantL=text.count(".") #CUENTO LA CANTIDAD DE LINEAS SEPARADAS POR PUNTOS
    cantP=len(text.split())#PALABRAS 
    lista = text.split(".")
    prom = cantP/cantL
    print("Total de líneas: ",cantL)
    print("Total de palabras: ",cantP)
    print("Promedio de palabras por línea: ",round(prom,2))
    cant=0
    for i in lista:
        if len(i.split())>prom:#CALCULO LA CANTIDAD DE LINEAS QUE SUPERAN EL PROMEDIO
            print(lista[cant]," (",len(i.split())," palabras)")#IMPRIMO 
        cant += 1
    
    #HAGO EL LEN(I.SPLIT()) PORQUE SINO CUENTA TODAS LAS LETRAS Y NO LAS PALABRAS