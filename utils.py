def menu(opciones, datos):
    match opciones:
        case "1":
            print("Prubea")
        case "2":
            pass
        case "3":
            print("Gracias por usarnos")
            return False
        case _:
            print("Ingrese una opcion valida")
    return True