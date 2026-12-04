class Livro:
    id = 0
    def __init__(self, titulo: str, autor: str, genero: str, total_paginas: int):
        Livro.id += 1
        self._id = Livro.id
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.total_paginas = total_paginas

    @property
    def id(self):
        return self._id

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if valor.strip() == "":
            print("O título não pode estar vazio")
        else:
            self._titulo = valor

    @property
    def autor(self):
        return self._autor

    @autor.setter
    def autor(self, valor):
        if valor.strip() == "":
            print("O autor não pode estar vazio")
        else:
            self._autor = valor

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, valor):
        if valor.strip() == "":
            print("O genero não pode estar vazio")
        else:
            self._genero = valor

    @property 
    def total_paginas(self):
        return self._total_paginas

    @total_paginas.setter
    def total_paginas(self, valor):
        if valor <= 0:
            print("O total de páginas deve ser maior do que 0")
        else:
            self._total_paginas = valor

    def quantidade_avaliacoes(self):
        pass

