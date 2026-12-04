class GrafoLista:
    def __init__(self, dirigido=False):
        self.adyacencia = {}
        self.dirigido = dirigido

    def agregar_vertice(self, v):
        if v not in self.adyacencia:
            self.adyacencia[v] = {}

    def agregar_arista(self, u, v, peso=1):
        self.agregar_vertice(u)
        self.agregar_vertice(v)
        self.adyacencia[u][v] = peso
        if not self.dirigido:
            self.adyacencia[v][u] = peso

    def obtener_vecinos(self, v):
        return self.adyacencia.get(v, {})


# Ejemplo de uso
g = GrafoLista()
g.agregar_arista("A", "B", 5)
g.agregar_arista("A", "C", 2)
print(g.adyacencia)  # {'A': {'B': 5, 'C': 2}, 'B': {'A': 5}, 'C': {'A': 2}}
