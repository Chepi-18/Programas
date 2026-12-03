def radix_sort(lista_numeros):
    if not lista_numeros:
        return lista_numeros

    numero_maximo = max(lista_numeros)
    posicion_digito = 1  # 1 = unidades, 10 = decenas, 100 = centenas...
    pasada = 1

    while numero_maximo // posicion_digito > 0:
        # 1. Crear 10 cubetas vacías (del 0 al 9)
        cubetas = [[] for _ in range(10)]

        # 2. Distribuir cada número en la cubeta según su dígito actual
        for numero in lista_numeros:
            digito_actual = (numero // posicion_digito) % 10
            cubetas[digito_actual].append(numero)

        # 3. Recolectar los números en orden (de la cubeta 0 a la 9)
        indice_lista = 0
        for cubeta in cubetas:
            for numero in cubeta:
                lista_numeros[indice_lista] = numero
                indice_lista += 1

        print(f"Pasada {pasada} (posición {posicion_digito}): {lista_numeros}")

        # Avanzar al siguiente dígito hacia la izquierda
        posicion_digito *= 10
        pasada += 1

    return lista_numeros


# Ejemplo del diagrama
datos_ejemplo = [11, 34, 90, 30, 37, 82]
print("Lista original:", datos_ejemplo)

lista_ordenada = radix_sort(datos_ejemplo)
print("Lista final ordenada:", lista_ordenada)
