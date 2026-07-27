import os

nombres = ["Juan", "Pedro", "Ana"]

def Ver(): 
    print("La lista de estudiantes actualmente esta formada por: ", nombres)
    input("Presione enter para volver...")
    
def Agregar():
    print("Cual es su nombre?")
    nombre = input("> ")
    nombres.append(nombre)

def Eliminar():
    print("Cual estudiante desea eliminar del listado?")
    print(nombres)
    a_eliminar = int(input("> "))
    indice = a_eliminar - 1
    
    del nombres[indice]
    
while True:
    
    os.system("cls") 

    print("Bienvenido al sistema estudiantil, que accion desea realizar?")
    print("|1|Ver estudiantes    |2|Agregar estudiante     |3|Eliminar estudiante    |4|Salir")   
    
    opcion = int(input("> "))
    
    if opcion == 1:
        Ver()
    elif opcion == 2:
        Agregar()
    elif opcion == 3:
        Eliminar()
    elif opcion == 4:
        quit()
