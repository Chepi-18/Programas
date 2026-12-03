class Cola:
    class _Nodo:
        def __init__(self, info: int):
            self.info = info
            self.sig = None

    def __init__(self):
        self.raiz = None
        self.fondo = None

    def vacia(self) -> bool:
        return self.raiz is None

    def insertar(self, info: int) -> None:
        nuevo = self._Nodo(info)
        if self.vacia():
            self.raiz = nuevo
            self.fondo = nuevo
        else:
            self.fondo.sig = nuevo
            self.fondo = nuevo

    def extraer(self) -> int | str:
        if not self.vacia():
            informacion = self.raiz.info
            if self.raiz == self.fondo:
                self.raiz = None
                self.fondo = None
            else:

                self.raiz = self.raiz.sig
            return informacion
        else:
            return "Cola vacía"

    def imprimir(self) -> None:
        reco = self.raiz
        print("Listado de todos los elementos de la cola.")
        while reco is not None:
            print(f"{reco.info}-", end="")
            reco = reco.sig
        print()

    def buscar(self, referencia: int):
        if self.vacia():
            print("la cola esta vacia")
            return
        q = self.raiz
        while q != None and q.info != referencia:
            q = q.sig

        if q is None:
            print(f"No se encontro la referencia {referencia}")
        else:
            print(f"La referencia {referencia} fue encontrada en la cola ")

    def Mostrar_Primero(self):
        print(f"{self.raiz.info}")

    def Mostrar_Ultimo(self):
        print(f"{self.fondo.info}")

    def Cantidad(self):
        q = self.raiz
        contador = 0
        while q != None:
            contador += 1
            q = q.sig
        print(f"La cola tiene {contador} de elementos")

    def vaciar(self):
        if self.vacia():
            print("la cola ya esta vacia")
            return
        self.raiz = None
        self.fondo = None
        print("La ruleta quedo vacia")

    def mayor_menor(self) -> None:
        if self.vacia():
            print("La cola está vacía")
            return
        q = self.raiz
        mayor = q.info
        menor = q.info
        while q is not None:
            if q.info > mayor:
                mayor = q.info
            if q.info < menor:
                menor = q.info
            q = q.sig

        print(f"El elemento mayor es {mayor} y el menor es {menor}")
