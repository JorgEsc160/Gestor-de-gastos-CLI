from storage import insertar, listar

def agregar_ingreso():
    monto = float(input("Ingrese el monto del ingreso: "))
    categoria = input("Ingrese la categoria del ingreso: ")
    insertar("ingresos", monto, categoria)

def agregar_gasto():
    monto = float(input("Ingrese el monto del gasto: "))
    categoria = input("Ingrese la categoria del gasto: ")
    insertar("gastos", monto, categoria)

def mostrar_ingresos():
    print("\n---Ingresos---")
    for ingreso in listar("ingresos"):
        print(f"Monto: {ingreso['monto']:,.0f}, Categoria: {ingreso['categoria']}")

def mostrar_gastos():
    print("\n---Gastos---")
    for gasto in listar("gastos"):
        print(f"Monto: {gasto['monto']:,.0f}, Categoria: {gasto['categoria']}")