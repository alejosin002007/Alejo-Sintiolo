posts = [
"Arrancando el lunes con energía #Motivación "
"#NuevaSemana",
"Terminé mi primer proyecto en Python #Python "
"#Programación #OrgullosoDeMi",
"No puedo creer el final de la serie #SinSpoilers "
"#SerieAdicta",
"Nuevo video en el canal sobre #InteligenciaArtificial y "
" #Python  ",
"Entrenamiento de hoy completado #Fitness #Motivación "
"#NoPainNoGain",
"Leyendo sobre #InteligenciaArtificial y el futuro del trabajo "
"#Tecnología",
"Arranqué a estudiar #Programación por mi cuenta #Python "
"#Autodidacta",
"Finde de lluvia, maratón de series #SerieAdicta #Relax ",
"Workshop de #InteligenciaArtificial en la universidad "
"#Tecnología #Programación   "
]

def ejercicio_6():
    dic = {}
    #ACA VOY AGREGANDO A UNA LISTA Y  A UN DICCIONARIO TODOS LOS HASHTAG Y SI YA ESTAN EN LA LISTA SUMO UNO EN EL DICCIONARIO
    for oracion in posts:
        lista = oracion.split()
        for pal in lista:
            pal = pal.strip()
            if(pal.startswith("#")):
                if(pal in dic):
                    dic[pal] += 1
                else:
                    dic[pal] = 1
    print("Hashtags trending (más de una aparición): ")
    lista2 = dic.keys()
    num = len(lista2)
    lista3 = []
    pal = ""
    #ACA IMPRIMO LOS HASHTAG, DE MAYOR A MENOR, QUE TENGAN MAS DE UNA APARICION
    for i in range(0,num): 
        max = -1
        for j in lista2 :
            num2 = dic.get(j)
            if(num2>max)and(not j in lista3):
                max = num2
                pal = j
        if(max>1):
            print(pal,": ",max)
        lista3.append(pal)        
    print("Total de hashtags únicos: ",len(lista2))
