def crear_Estu(legajo, nombre, curso):
    dic = {
        "legajo": legajo,
        "nombre": nombre,
        "curso": curso,
        "notas": [] ,
        "materias": []}

    print("dic ingresado")
    mostrar_dic(dic)
    return dic

def mostrar_dic(dic:dict):
    print("-----------------------------------")
    print("Legajo:", dic["legajo"])
    print("Nombre:", dic["nombre"])
    print("Curso:", dic["curso"])
    print("Materias:", dic["materias"])
    if len(dic["notas"]) == 0:
        print("No hay notas cargadas")
    else:
        cont = 1
        for nota in dic["notas"]:
            print("Notas:", cont,": ", nota)
            cont += 1
    print("------------------------------------")
    print("")

def mostrar_lista(lista_bd:list):
    if len(lista_bd) == 0:
        print("No hay estudiantes cargados")
    else:
        cont = 0
        for elem in lista_bd:
            print("id: ", cont, "Nombre: ", elem["nombre"])
            cont +=1
            mostrar_dic(elem)

def ingresar_materia(lista_bd:list):
    mostrar_lista(lista_bd)
    id=int(input("Ingrese id correspondiente: "))
    lista_bd[id]["materias"].append(input("Ingrese materia: "))

def calcular_promedio(lista_bd:list):
    suma = 0
    cont = 0
    if len(lista_bd) > 0:
        for elem in lista_bd:
            suma += elem
            cont +=1
        promedio = suma / cont
    return promedio

def mostrar_materias(lista_bd:list):
    if len(lista_bd) == 0:
        print("No hay materias cargadas")
    else:
        cont = 0
        for elem in lista_bd:
            print("id: ", cont, "Nombre: ", elem["nombre"])
            cont +=1
            print("Materias:", elem["materias"])