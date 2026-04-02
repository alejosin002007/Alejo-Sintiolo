import random
def ejercicio_7():
    participantes = input("Ingrese los participantes(separados por comas): ")
    lista = participantes.split(",")
    num = len(lista)
    if  num<3:
        print("Ingreso invalido1")
    else:
        cant = 0
        bools = True
        for pal in lista:
            cant += 1
            for j in range(cant,num):#BUSCO QUE NO HAYA NINGUN NOMBRE REPETIDO
                if(pal.lower().strip() == lista[j].lower().strip()):
                    bools = False
                    break#SALGO DEL PRIMER FOR
            if bools == False:
                break#SALGO DEL SEGUNDO FOR
        if bools == False:
            print("Ingreso no valido2")
        else:
            num = len(lista)
            print("Sorteo de amigo invisible: ")
            listaE = lista.copy()
            random.shuffle(listaE)#DESORDENO LOS ELEMENTOS
            for elem in lista: #ACA IMPRIMO LOS PARTICIPANTES 
                parE = listaE[0]
                while(elem==parE):
                    parE = random.sample(listaE,1)[0]
                print(elem.strip(),"-->",parE.strip()) 
                listaE.remove(parE)