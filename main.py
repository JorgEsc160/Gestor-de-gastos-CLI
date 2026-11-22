import json
from funciones import *
from utils import menu

def main():

    print("----------GESTOR DE GASTOS----------")

opcion = ""
ingresos = {

}
gastos = {

}


while True:
    print("\n---MENU---")
    print("1. Agregar Ingreso.")
    print("2. Agregar Gasto.")
    print("3. Salir.")
    opcion = input("Ingrese una opcion: ")
    if menu(opcion) == False:
         break

if __name__=='__main__':
    main()   