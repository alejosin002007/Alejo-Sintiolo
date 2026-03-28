"""7. Sorteo de amigo invisible
Solicite al usuario una lista de nombres de participantes (separados por
coma). El programa debe asignar aleatoriamente a cada persona un amigo
invisible, cumpliendo que nadie se tenga a sí mismo.
Validaciones:
Debe haber al menos 3 participantes.
No debe haber nombres duplicados (comparar ignorando mayúsculas y
espacios extra).
Ejemplo de entrada y salida esperada:
Ingrese los participantes (separados por coma): Ana, Pedro, Lucía, Mateo, Sorteo de amigo invisible:
 Ana → Mateo
 Pedro → Sofía
 Lucía → Ana
 Mateo → Pedro
 Sofía → Lucía
•
Nota: Los resultados varían en cada ejecución por ser aleatorios,
pero ninguna persona debe tenerse a sí misma.
"""
import random
participantes = input("Ingrese los participantes(separados por comas): ")
lista = participantes.split(",")
num = len(lista)
cant = 0
if  num<3:
    print("Ingreso invalido1")
else:
    bool = True
    for i in range(0,num):
        pal = lista[i]
        cant += 1
        for j in range(cant,num):
            if(pal.lower().strip() == lista[j].lower().strip()):
                bool = False
                break
        if bool == False:
            break
    if bool == False:
        print("Ingreso no valido2")
    else:
        listaR = []
        listaE = []
        num = len(lista)
        print("Sorteo de amigo invisible: ")
        for elem in lista:
            parE = random.sample(lista,1)[0]
            while(elem==parE):
                parE = random.sample(lista,1)[0]
            print(elem.strip(),"-->",parE.strip())