#3. Filtro de spoilers
#Dada la siguiente reseña de una película:


review = """La película sigue a un grupo de astronautas que
viajan a Marte
en una misión de rescate. El capitán Torres lidera al equipo
a través
de tormentas solares y fallos en el sistema de navegación. Al
llegar
a Marte descubren que la base está abandonada y los
suministros
destruidos. Torres decide sacrificar la nave nodriza para
salvar
al equipo y logran volver a la Tierra en una cápsula de
emergencia.
El final revela que Torres sobrevivió gracias a un pasaje
secreto."""


"""Solicite al usuario una lista de palabras consideradas spoilers (separadas por
coma). El programa debe reemplazar todas las apariciones de esas palabras en el
texto por asteriscos (*) de la misma longitud, sin distinguir mayúsculas de
minúsculas.
Ejemplo de entrada y salida esperada:
Ingrese las palabras spoiler (separadas por coma): Marte, Torres, sacrific


La película sigue a un grupo de astronautas que viajan a *****
en una misión de rescate. El capitán ****** lidera al equipo a través
de tormentas solares y fallos en el sistema de navegación. Al llegar
a ***** descubren que la base está abandonada y los suministros
destruidos. ****** decide ********** la nave nodriza para salvar
al equipo y logran volver a la Tierra en una cápsula de emergencia.
El final revela que ****** ********** gracias a un pasaje secreto"""


num = input("Ingrese cantidad de palabras consideradas spoilers separadas por comas: ")
lista = []
lista = num.split(",")
print(lista)
texto = review.split()
long = len(lista)
tam = len(texto)
for i in range(0,long):
    for j in range(0,tam):
        if(lista[i].lower() in texto[j].lower()):
            long2 = len(lista[i])
            texto[j] = "*"*long2
print(" ".join(texto))