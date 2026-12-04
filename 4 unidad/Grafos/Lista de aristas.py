# Grafo representado como lista de tuplas (u, v, peso)
aristas = [("A", "B", 5), ("B", "C", 3), ("A", "C", 8)]

# Ejemplo: ordenar aristas por peso (útil para Kruskal)
aristas_ordenadas = sorted(aristas, key=lambda x: x[2])
print(aristas_ordenadas)
