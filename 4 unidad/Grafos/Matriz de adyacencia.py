class GrafoMatriz:
    def __init__(self, num_vertices, dirigido=False):
        self.V = num_vertices
        self.dirigido = dirigido
        self.matriz = [[0] * num_vertices for _ in range(num_vertices)]

    def agregar_arista(self, u, v, peso=1):
        self.matriz[u][v] = peso
        if not self.dirigido:
            self.matriz[v][u] = peso

    def son_adyacentes(self, u, v):
        return self.matriz[u][v] != 0


# Ejemplo de uso (vértices indexados de 0 a 2)
gm = GrafoMatriz(3)
gm.agregar_arista(0, 1, 10)
gm.agregar_arista(1, 2, 4)
for fila in gm.matriz:
    print(fila)
