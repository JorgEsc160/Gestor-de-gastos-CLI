import os
import json

ARCHIVO = "datos.json"

def cargar_datos():
    if not os.path.exists(ARCHIVO):
        return {"Ingresos": {}, "Gastos" :{}}
    try:
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Archivo corrupto, creando nuevo.")
        return {"Ingresos": {}, "Gastos" :{}}

def guardar_datos(datos):
    with open(ARCHIVO, "w") as f:
        json.dump(datos, f, indent=4)


def agregar_ingreso(user):
    pass

def agregar_gasto(user):
    pass