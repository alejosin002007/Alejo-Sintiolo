"""4. Validación de email
Valide una dirección de email ingresada por el usuario con los siguientes
criterios:
Contiene exactamente un @. L
Tiene al menos un carácter antes del @. L
Tiene al menos un punto (.) después del @. L
No empieza ni termina con @ ni con .. L
La parte después del último punto tiene al menos 2 caracteres (el dominio).


Ejemplo de entrada y salida esperada:
Ingrese un email: usuario@ejemplo.com
El email es válido.
Ingrese un email: @ejemplo.com
El email no es válido.
Ingrese un email: usuario@ejemplo
El email no es válido.
"""
email = input("Ingrese un email: ")
if(email.count("@")>1)or(email.count("@")==0):
    print("Email no valido1")
else:
    punto = email.split("@")
    punto = punto[1]
    pos = email.find("@")
    pos3 = email.split(".")
    if (email.startswith((("@","..")))or(email.endswith(("@","..")))):
        print("Email no valido2")
    elif(pos==0):
        print("Email no valido3")
    elif not ("." in punto):
        print("Email no valido4")
    elif(len(pos3[-1])<2):
        print("Email no valido5")
    else:
        print("Email es valido")


