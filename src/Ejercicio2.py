playlist = [
{"title": "Bohemian Rhapsody", "duration": "5:55"},
{"title": "Hotel California", "duration": "6:30"},
{"title": "Stairway to Heaven", "duration": "8:02"},
{"title": "Imagine", "duration": "3:07"},
{"title": "Smells Like Teen Spirit", "duration": "5:01"},
{"title": "Billie Jean", "duration": "4:54"},
{"title": "Hey Jude", "duration": "7:11"},
{"title": "Like a Rolling Stone", "duration": "6:13"},
]
def ejercicio_2():
    min2 = -1
    seg2 = -1
    min3 = 10000
    seg3 = 10000
    minTotal=0
    segTotal=0
    for i in range(0,8):
        num = playlist[i].get("duration")
        min = int(num[0]) #GUARDO MINUTOS
        seg = int(num[2:]) #GUARDO SEGUNDOS
        if min>min2:#CALCULO LA CANCION MAS LARGA
            pos = i
            min2 = min
            seg2 = seg
        elif min==min2:
            if seg>seg2:
                pos = i
                min2 = min
                seg2 = seg
        if min<min3:#CALCULO LA CANCION MAS CORTA
            pos2 = i
            min3 = min
            seg3 = seg
        elif min==min3:
            if seg<seg3:
                pos2 = i
                min3 = min
                seg3 = seg
        minTotal = minTotal + min
        segTotal = segTotal + seg
    hora = segTotal // 3600
    min = minTotal+segTotal // 60
    seg = segTotal % 60
    print("Duracion total: ",hora,"H, ",min,"M, ",seg,"S")
    print("Cancion mas larga: ",playlist[pos].get("title"), "(",playlist[pos].get("duration"),")")
    print("Cancion mas corta: ",playlist[pos2].get("title"), "(",playlist[pos2].get("duration"),")")
