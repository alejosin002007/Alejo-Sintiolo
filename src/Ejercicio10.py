def ejercicio_10():
    rounds = [
    {
    'theme': 'Entrada',
    'scores': {
    'Valentina': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
    'Mateo': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
    'Camila': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
    'Santiago': {'judge_1': 6, 'judge_2': 7,
    'judge_3': 6},
    'Lucía': {'judge_1': 8, 'judge_2': 8,
    'judge_3': 8},
    }
    },
    {
    'theme': 'Plato principal',
    'scores': {
    'Valentina': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
    'Mateo': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
    'Camila': {'judge_1': 7, 'judge_2': 6,
    'judge_3': 7},
    'Santiago': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 8},
    'Lucía': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
    }
    },
    {
    'theme': 'Postre',
    'scores': {
    'Valentina': {'judge_1': 7, 'judge_2': 8,
    'judge_3': 7},
    'Mateo': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 8},
    'Camila': {'judge_1': 8, 'judge_2': 7,
    'judge_3': 9},
    'Santiago': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 6},
    'Lucía': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 9},
    }
    },
    {
    'theme': 'Cocina internacional',
    'scores': {
    'Valentina': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 9},
    'Mateo': {'judge_1': 7, 'judge_2': 6,
    'judge_3': 7},
    'Camila': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 8},
    'Santiago': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 7},
    'Lucía': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 8},
    }
    },
    {
    'theme': 'Final libre',
    'scores': {
    'Valentina': {'judge_1': 9, 'judge_2': 8,
    'judge_3': 9},
    'Mateo': {'judge_1': 8, 'judge_2': 9,
    'judge_3': 8},
    'Camila': {'judge_1': 7, 'judge_2': 7,
    'judge_3': 7},
    'Santiago': {'judge_1': 9, 'judge_2': 9,
    'judge_3': 9},
    'Lucía': {'judge_1': 8, 'judge_2': 8,
    'judge_3': 7},
    }
    }
    ]

    dicPar ={"Valentina" : {"Puntaje": 0, "Rondas Ganadas":0,"Mejor Ronda":0 ,"Promedio": 0},
            "Lucía" : {"Puntaje": 0, "Rondas Ganadas":0,"Mejor Ronda":0 ,"Promedio": 0},
            "Mateo" : {"Puntaje": 0, "Rondas Ganadas":0,"Mejor Ronda":0 ,"Promedio": 0},
            "Camila" : {"Puntaje": 0, "Rondas Ganadas":0,"Mejor Ronda":0 ,"Promedio": 0},
            "Santiago" : {"Puntaje": 0, "Rondas Ganadas":0,"Mejor Ronda":0 ,"Promedio": 0},
    }
    lista2 = dicPar.keys()
    tam = len(rounds)
    for i in range(0,tam):
        max  = -1#MAX GUARDA EL MAXIMO PUNTAJE
        dic = rounds[i]["scores"]#ACCEDO AL DICCIONARIO DENTRO DE SCORES
        lista = dic.keys()#personas
        for j in lista: #RECORRO TODAS LAS PERSONAS Y SUMO SUS PUNATJES 
            res = dic[j].get("judge_1") + 0 + dic[j].get("judge_2")+dic[j].get("judge_3")
            dicPar[j]["Puntaje"] +=  res 
            dicPar[j]["Promedio"] +=  res 
            if dicPar[j]["Mejor Ronda"]<res:#CALCULO SI ESTA RONDA FUE MEJOR QUE ALGUNA ANTEIOR
                dicPar[j]["Mejor Ronda"] = res 
            if res>max:# ACA CALCULO LA PERSONA QUE SACO MAYOR PUNTAJE 
                max = res
                persona = j  
        dicPar[persona]["Rondas Ganadas"] += 1
        print("Ronda ",i+1," - ",rounds[i].get("theme"),":")
        print("Ganador:" ,persona ," (",max," pts)")
        if i+1==tam:
            print("Tabla de posiciones Final: ")
        else:
            print("Tabla de posiciones: ")
        print("Cocinero Puntaje RondasGanadas MejorRonda Promedio")
        print("--------------------------------------------------------------")
        tam = len(lista2)
        lista3 = []#CREO ESTA LISTA PARA QUE NO TOME SIMEPRE EL MAXIMO QUE PUNTEO
        for k in lista2:
            max = -1#VAR PARA IR VIENDO QUIEN FUE EL MAXIMO ENTRE LOS RESTANTES 
            for j in lista2:
                if(dicPar[j]["Puntaje"]>max)and(not dicPar[j] in lista3):#
                    max = dicPar[j]["Puntaje"]
                    per = j
            lista3.append(dicPar[per])#AGREGO AL MAXIMO DE ESTA PASADA
            print(per,"",dicPar[per]["Puntaje"]," ",dicPar[per]["Rondas Ganadas"]," ",dicPar[per]["Mejor Ronda"]," ",dicPar[per]["Promedio"]/(i+1))
        print("--------------------------------------------------------------")

