import os
from storage import cargar, guardar


def agregar_ingreso():
    monto = float(input("Ingrese el monto del ingreso: "))
    categoria = input("Ingrese la categoria del ingreso: ")

    datos = cargar()
    datos["ingresos"].append({"monto": monto, "categoria": categoria})
    guardar(datos)

def agregar_gasto():
    monto = float(input("Ingrese el monto del gasto: "))
    categoria = input("Ingrese la categoria del gasto: ")

    datos = cargar()
    datos["gastos"].append({"monto": monto, "categoria": categoria})
    guardar(datos)

def mostrar_ingresos():
    datos = cargar()
    print("\n---Ingresos---")
    for ingreso in datos["ingresos"]:
        print(f"Monto: {ingreso['monto']:,.0f}, Categoria: {ingreso['categoria']}")

def mostrar_gastos():
    datos = cargar()
    print("\n---Gastos---")
    for gasto in datos["gastos"]:
        print(f"Monto: {gasto['monto']}, Categoria: {gasto ['categoria']}")        