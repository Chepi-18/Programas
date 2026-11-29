from cola import Cola

if __name__ == "__main__":
    cola1 = Cola()
    opcion = -1

    while opcion != 0:
        print("\n --- Operaciones de la Cola --- ")
        print("1. Insertar elemento")
        print("2. Verificar si está vacía")
        print("3. Extraer elemento")
        print("4. Imprimir cola")
        print("5. Buscar un elemento")
        print("6. Mostrar el primero")
        print("7. Mostrar el último")
        print("8. Cantidad de elementos")
        print("9. Vaciar cola")
        print("10. Mostrar mayor y menor")
        print("0. Salir")
        try:
            opcion = int(input("\nElige una operación: "))
            match opcion:
                case 1:
                    dato = int(input("Dame un número para insertar en la cola: "))
                    cola1.insertar(dato)
                case 2:
                    if cola1.vacia():
                        print("La cola está vacía.")
                    else:
                        print("La cola NO está vacía.")
                case 3:
                    resultado = cola1.extraer()
                    print(f"Elemento extraído: {resultado}")
                case 4:
                    cola1.imprimir()
                case 5:
                    referencia = int(input("Dame un número para buscarlo: "))
                    cola1.buscar(referencia)
                case 6:
                    if cola1.vacia():
                        print("La cola está vacía.")
                    else:
                        cola1.Mostrar_Primero()
                case 7:
                    if cola1.vacia():
                        print("La cola está vacía.")
                    else:
                        cola1.Mostrar_Ultimo()
                case 8:
                    cola1.Cantidad()
                case 9:
                    cola1.vaciar()
                case 10:
                    cola1.mayor_menor()
                case 0:
                    print("Saliendo de las operaciones...")
                case _:
                    print(
                        "Error: Opción no válida. Por favor, elige un número del 0 al 10."
                    )
        except ValueError:
            print("Error de formato: Debes ingresar un valor numérico válido.")
