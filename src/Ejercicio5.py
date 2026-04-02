dic = {
    "local" :[500,1000,2000],
    "regional" :[1000,2500,5000],
    "nacional" :[2000,4500,8000]
}

def ejercicio_5():
    peso = float(input("Ingrese el peso del paquete (Kg): "))
    clave = input("Ingrese la zona de destino (local/regional/nacional): ")
    if not clave in dic.keys():
        print("Zona no válida. Las zonas disponibles son: local, regional, nacional.")
    else:
        if peso<1:
            print("Costo de envio: $",dic.get(clave)[0])
        elif peso>=1 and peso<=5:
            print("Costo de envio: $",dic.get(clave)[1])
        else:
            print("Costo de envio: $",dic.get(clave)[2])
