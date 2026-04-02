students = [
{"name": " Ana García ", "grade": "8", "status": "aprobado"},


{"name": "pedro lópez", "grade": "4", "status": "DESAPROBADO"},


{"name": "MARÍA FERNÁNDEZ", "grade": "10", "status": "Aprobado"},


{"name": "ana garcía", "grade": "9", "status": "aprobado"},


{"name": None, "grade": "7", "status": "aprobado"},


{"name": "Luis Martínez ", "grade": None, "status": "aprobado"},


{"name": " carlos RUIZ", "grade": "6", "status": "aprobado"},


{"name": "PEDRO LÓPEZ ", "grade": "3", "status":"desaprobado"},


{"name": " ", "grade": "5", "status": "aprobado"},


{"name": "María Fernández", "grade": "7", "status": "APROBADO"},


{"name": "Sofía Torres", "grade": "9", "status": "Aprobado"},


{"name": " sofía torres ", "grade": "8", "status": "aprobado"},


{"name": "Carlos Ruiz", "grade": "6", "status": "APROBADO"},


{"name": "Roberto Díaz", "grade": "absent", "status": "ausente"},


{"name": "roberto díaz", "grade": "", "status": "Ausente"},


{"name": None, "grade": None, "status": None},


{"name": "Laura Méndez", "grade": "7", "status": "aprobado"},


{"name": " laura méndez", "grade": "8", "status": "Aprobado"},


{"name": "GABRIELA RÍOS", "grade": "5", "status":  "aprobado"},


{"name": "gabriela ríos ", "grade": "4", "status": "Desaprobado"},
]
def ejercicio_9():
    lista = []
    lista2 = []
    for elem in students:
        if elem.get("name","")!=" " and elem.get("name"):#Eliminar registros con nombre nulo, vacío o solo espacios
            if elem.get("grade","")!=" " and elem.get("grade") and elem.get("grade") != "absent":#Eliminar registros con nota nula, vacía o no numérica (como "absent")
                elem["name"] = elem.get("name","").title().strip() #Normalizar nombres a formato título y estados a formato título.
                elem["status"] = elem.get("status","").title().strip()
                lista.append(elem)
    for elem in lista:
        cant = len(lista2)
        if cant==0:
            lista2.append(elem)
        else:
            agregar = True
            for i in range(0,cant):#Eliminar duplicados por nombre, quedándose con la nota más alta de cada alumno.
                if elem.get("name")==lista2[i].get("name"):
                    if(int(elem.get("grade"))>=int(lista2[i].get("grade"))):
                        lista2[i] = elem
                    agregar=False
            if(agregar):
                for i in range(0,cant):#Ordenar alfabéticamente por nombre
                    if(lista2[i].get("name")>elem.get("name")):
                        lista2.insert(i,elem)
                        break
                if not elem in lista2:
                    lista2.append(elem)
    print("Registros limpios de alumnos: ")
    print("Nombre Nota Estado")
    print("------------------------------------------")
    for elem in lista2:
        print(elem.get("name")," ",elem.get("grade")," ",elem.get("status"))
    print("------------------------------------------")
    print("Total de alumnos válidos: ",len(lista2))


