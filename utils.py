from funciones import agregar_ingreso, agregar_gasto, mostrar_ingresos, mostrar_gastos

def menu(opciones):
    match opciones:
        case "1":
            agregar_ingreso()
        case "2":
            agregar_gasto()
        case "3":
            mostrar_ingresos()
        case "4":
            mostrar_gastos()
        case "5":
            print("Saliendo del programa...")
            return False
        case _:
            print("Ingrese una opcion valida")
    return True