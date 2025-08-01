
mi_diccionario = {
    'nombre': 'Juan',
    'edad': 25,
    'ciudad': 'Madrid',
    'moto' : 'Yamaha MT-07',
    'color': 'Azul'
}

    
#$$$--- menu ---$$$#
while True:
    print("Menu")
    print("1. Obtener el valor del item y devuelve mensaje")
    print("2. Eliminar todos los items del diccionario")
    print("3. Realizar la copia de un diccionario")
    print("4. Devuelve una vista de los items del diccionario")
    print("5. Devuelve una vista de las claves del diccionario")
    print("6. Devuelve una vista de los valores del diccionario")
    print("7. Elimina un item del diccionario y devuelve su valor")
    print("8. Actualiza un item de un diccionario")
    print("9. Salir")

    opcion = int(input("Selecciona una opción: "))


    match opcion:
        case 1:
            clave = input("Ingresa la clave del item: ")
            print(mi_diccionario.get(clave, f"La clave '{clave}' no existe en el diccionario."))
        case 2:
            mi_diccionario.clear()
            print("Todos los items del diccionario han sido eliminados.")
        case 3:
            copia_diccionario = mi_diccionario.copy()
            print("Copia del diccionario realizada:", copia_diccionario)
        case 4:
            vista_items = mi_diccionario.items()
            print("Vista de los items del diccionario:", vista_items)
        case 5:
            vista_claves = mi_diccionario.keys()
            print("Vista de las claves del diccionario:", vista_claves)
        case 6:
            vista_valores = mi_diccionario.values()
            print("Vista de los valores del diccionario:", vista_valores)
        case 7:
            clave = input("Ingresa la clave del item a eliminar: ")
            if clave in mi_diccionario:
                valor_eliminado = mi_diccionario.pop(clave)
                print(f"Item eliminado: {clave} con valor {valor_eliminado}")
            else:
                print(f"La clave '{clave}' no existe en el diccionario.")
        case 8:
            clave = input("Ingresa la clave del item a actualizar: ")
            nuevo_valor = input("Ingresa el nuevo valor: ")
            if clave in mi_diccionario:
                mi_diccionario[clave] = nuevo_valor
                print(f"Item actualizado: {clave} con nuevo valor {nuevo_valor}")
            else:
                print(f"La clave '{clave}' no existe en el diccionario.")
        
        case 9:
            print("Saliendo del programa.")
            break