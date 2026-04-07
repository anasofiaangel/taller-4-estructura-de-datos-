class Navegador:
    def __init__(self):
        self.atras = []
        self.adelante = []
        self.actual = None

    def visitar(self, pagina):
        if self.actual is not None:
            self.atras.append(self.actual)
        self.actual = pagina
        self.adelante.clear()

    def atras_pagina(self):
        if len(self.atras) == 0:
            print("No hay páginas atrás")
        else:
            self.adelante.append(self.actual)
            self.actual = self.atras.pop()

    def adelante_pagina(self):
        if len(self.adelante) == 0:
            print("No hay páginas adelante")
        else:
            self.atras.append(self.actual)
            self.actual = self.adelante.pop()

    def mostrar(self):
        print("Historial atrás:", self.atras)
        print("Página actual:", self.actual)
        print("Historial adelante:", self.adelante)


# PRUEBA
nav = Navegador()

nav.visitar("Google")
nav.visitar("Facebook")
nav.visitar("YouTube")

nav.mostrar()
print("------")

nav.atras_pagina()
nav.mostrar()
print("------")

nav.adelante_pagina()
nav.mostrar()