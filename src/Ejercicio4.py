def ejercicio_4():
    email = input("Ingrese un email: ")
    if(email.count("@")>1)or(email.count("@")==0):#NO PUEDE HABER MAS Y MENOS DE UN ARROBA
        print("Email no valido1")
    else:
        lista = email.split("@")#ACCEDO A LA PARTE SIGUENTE DEL ARROBA
        punto = email.split(".")
        if email.startswith(("@","."))or email.endswith(("@",".")):#NO PUEDE EMPEZAR O TERMINAR CON DOS PUNTOS Y ARROBA
            print("Email no valido2")
        elif len(lista[0])<1: #REVISO SI HAY AL MENOS UN CHAR ANTES DEL ARROBA
            print("Email no valido3")
        elif not "." in lista[1]: #DEBE TENER AL MENOS UN PUNTO DESPUES DEL ARROBA
            print("Email no valido4")
        elif len(punto[-1])<2:#REVISO SI ANTES DEL ULTIMO PUNTO HAY AL MENOS DOS CHAR
            print("Email no valido5")
        else:
            print("Email es valido")


