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

def ejercicio_3():
    num = input("Ingrese cantidad de palabras consideradas spoilers separadas por comas: ")
    lista = []
    lista = num.split(",")#DIVIDO LAS PALABRAS INGRESADAS POR COMAS
    texto = review.split()
    long = len(lista)#TAMANO DE LAS PALABRAS INGRESADAS
    tam = len(texto)#TAMANO DE REVIEW
    for pal in lista:
        for j in range(0,tam):
            if pal.lower().strip() in texto[j].lower().strip():#BUSCO SI LA PALABRA ESTA EN EL TEXTO
                long2 = len(pal)
                texto[j] = "*"*long2
    print(" ".join(texto))#UNE LOS ELEMENTOS DEL TEXTO SEPARANDOLOS CON ESPACIOS, TEXTO SEGUIRA SIENDO DE TIPO LISTA
