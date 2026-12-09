from dominio.avaliavel_mixin import AvaliavelMixin

class Livro(AvaliavelMixin):
    """Representa um livro cadastrado na biblioteca."""
    _contador_id = 0
    def __init__(self, titulo: str, autor: str, genero: str, total_paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.total_paginas = total_paginas
        super().__init__()
        Livro._contador_id += 1
        self._id = Livro._contador_id

    @property
    def id(self):
        return self._id

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Título inválido")

        self._titulo = valor.strip()

    @property
    def autor(self):
        return self._autor

    @autor.setter
    def autor(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Autor inválido")

        self._autor = valor.strip()

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Gênero inválido")

        self._genero = valor.strip()

    @property
    def total_paginas(self):
        return self._total_paginas

    @total_paginas.setter
    def total_paginas(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O total de páginas deve ser um número inteiro positivo")

        self._total_paginas = valor

    def quantidade_avaliacoes(self):
        """Retorna a quantidade de avaliações recebidas pelo livro."""
        return len(self._avaliacoes)