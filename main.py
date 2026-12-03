from funciones import *
from utils import menu
from storage import cargar, guardar

def main():

    print("----------GESTOR DE GASTOS----------")

    opcion = ""
   


    while True:
        print("\n---MENU---")
        print("1. Agregar Ingreso.")
        print("2. Agregar Gasto.")
        print("3. Mostrar Ingresos.")
        print("4. Mostrar Gastos.")
        print("5. Salir.")
        opcion = input("Ingrese una opcion: ")
        if menu(opcion) == False:
            break

if __name__=='__main__':
    main()   