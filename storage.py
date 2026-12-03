import json
from pathlib import Path

ARCHIVO = Path("datos.json")

def cargar():
    if not ARCHIVO.exists():
        return {"ingresos": [], "gastos": []}
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar(datos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)