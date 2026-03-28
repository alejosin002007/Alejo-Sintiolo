#6. Análisis de hashtags
#Dadas las siguientes publicaciones de una red social, extraiga todos los
#hashtags (palabras que comienzan con #), cuente la frecuencia de cada uno, y
#muestre los hashtags trending (los que aparecen más de una vez).
posts = [
"Arrancando el lunes con energía #Motivación "
"#NuevaSemana",
"Terminé mi primer proyecto en Python #Python "
"#Programación #OrgullosoDeMi",
"No puedo creer el final de la serie #SinSpoilers "
"#SerieAdicta",
"Nuevo video en el canal sobre #InteligenciaArtificial y "
"#Python",
"Entrenamiento de hoy completado #Fitness #Motivación "
"#NoPainNoGain",
"Leyendo sobre #InteligenciaArtificial y el futuro del trabajo "
"#Tecnología",
"Arranqué a estudiar #Programación por mi cuenta #Python "
"#Autodidacta",
"Finde de lluvia, maratón de series #SerieAdicta #Relax ",
"Workshop de #InteligenciaArtificial en la universidad "
"#Tecnología #Programación"
]
#Salida esperada:
#Hashtags trending (más de una aparición):
 #Python: 3
 #Programación: 3
 #InteligenciaArtificial: 3
 #Motivación: 2
 #SerieAdicta: 2
 #Tecnología: 2
#Total de hashtags únicos: 13


dic = {}
cant = 0
lista = []
num = len(posts)


for i in range(0,num):
    oracion = posts[i]
    lista2 = oracion.split()
    for j in lista2:
        if(j.startswith("#")):
            if(j in lista):
                dic[j] += 1
            else:
                dic[j] = 1
                cant += 1
                lista.append(j)
print("Hashtags trending (más de una aparición): ")
num = len(lista)
lista3 = []
pal = ""
for i in range(0,num):
    max = -1
    for j in lista :
        num2 = dic.get(j)
        if(num2>max)and(not j in lista3):
            max = num2
            pal = j
    if(max>1):
        print(pal,": ",max)
    lista3.append(pal)        
print("Total de hashtags únicos: ",cant)
