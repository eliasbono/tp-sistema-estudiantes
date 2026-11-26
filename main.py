from funciones.gestor_estudiantes import*

lista_bd=[]

def menu():
    while True:
        print("1. Cargar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Ingresar nota")
        print("4. Ingresar materia")
        print("5. Calcular promedio")
        print("6. Mostrar materias")
        print("7. Salir")
        op=int(input("Ingrese una opción: "))
        if op==1 or op==2 or op==3 or op==4 or op==5 or op==6 or op==7:
            break
    return op

while True:
    op = menu()
    if op == 1:
        estudiante = crear_Estu(len(lista_bd) + 10000,
                                input("Ingrese nombre: "),
                                input("Ingrese curso: "))
        lista_bd.append(estudiante.copy())
    elif op == 2:
        mostrar_lista(lista_bd)
    elif op == 3:
        mostrar_lista(lista_bd)
        id=int(input("Ingrese id correspondiente: "))
        lista_bd[id]["notas"].append(int(input("Ingrese nota: ")))
    elif op == 4:
        ingresar_materia(lista_bd)
    elif op == 5:
        promedio = calcular_promedio(lista_bd)
        print("Promedio general: ", promedio)
    elif op == 6:
        mostrar_materias(lista_bd)
    else:
        break