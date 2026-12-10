from dominio.avaliavel_mixin import AvaliavelMixin

class Livro(AvaliavelMixin):
    """Representa um livro cadastrado na biblioteca."""
    _contador_id = 0
    def __init__(self, titulo: str, autor: str, genero: str, total_paginas: int):
        """Inicializa o livro com seus dados e gera um ID."""
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.total_paginas = total_paginas
        super().__init__()
        Livro._contador_id += 1
        self._id = Livro._contador_id

    @property
    def id(self):
        """Retorna o ID do livro."""
        return self._id

    @property
    def titulo(self):
        """Retorna o título do livro."""
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        """Define o título após validar o texto."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Título inválido")
        self._titulo = valor.strip()

    @property
    def autor(self):
        """Retorna o autor do livro."""
        return self._autor

    @autor.setter
    def autor(self, valor):
        """Define o autor após validar o texto."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Autor inválido")
        self._autor = valor.strip()

    @property
    def genero(self):
        """Retorna o gênero do livro."""
        return self._genero

    @genero.setter
    def genero(self, valor):
        """Define o gênero após validar o texto."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Gênero inválido")
        self._genero = valor.strip()

    @property
    def total_paginas(self):
        """Retorna o total de páginas do livro."""
        return self._total_paginas

    @total_paginas.setter
    def total_paginas(self, valor):
        """Define o total de páginas após validar o número."""
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O total de páginas deve ser um número inteiro positivo")
        self._total_paginas = valor

    def quantidade_avaliacoes(self):
        """Retorna a quantidade de avaliações recebidas pelo livro."""
        return len(self._avaliacoes)