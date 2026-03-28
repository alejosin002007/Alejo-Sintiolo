"""5. Calculadora de costo de envío
Calcule el costo de envío de un paquete según su peso (en kg) y la zona de
destino. El usuario debe ingresar ambos valores.
Las zonas válidas son: local, regional, nacional.
Peso / Zona Local Regional Nacional
Hasta 1 kg $500 $1000 $2000
Entre 1 y 5 kg $1000 $2500 $4500
Más de 5 kg $2000 $5000 $8000
Si la zona no es válida, debe indicar el error.


Ejemplo de salida esperada:
Ingrese el peso del paquete (kg): 3.5
Ingrese la zona de destino (local/regional/nacional): regional
Costo de envío: $2500
Ingrese el peso del paquete (kg): 0.5
Ingrese la zona de destino (local/regional/nacional): internacional
Zona no válida. Las zonas disponibles son: local, regional, nacional."""


dic = {
    "local" :[500,1000,2000],
    "regional" :[1000,2500,5000],
    "nacional" :[2000,4500,8000]
}


peso = float(input("Ingrese el peso del paquete (Kg): "))
clave = input("Ingrese la zona de destino (local/regional/nacional): ")
if not (clave in dic.keys()):
    print("Zona no válida. Las zonas disponibles son: local, regional, nacional.")
else:
    if(peso<1):
        print("Costo de envio: $",dic.get(clave)[0])
    elif(peso>=1)and(peso<=5):
        print("Costo de envio: $",dic.get(clave)[1])
    else:
        print("Costo de envio: $",dic.get(clave)[2])
