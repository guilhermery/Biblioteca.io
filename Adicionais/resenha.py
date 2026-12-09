from datetime import date

class Resenha:
    """Classe que representa uma avaliação feita por um usuário sobre um livro."""
    def __init__(self, id, usuario, livro, nota, comentario):
        self._id = id
        self._usuario = usuario
        self._livro = livro
        self.nota = nota
        self._comentario = comentario
        self._data_criacao = date.today()

    @property
    def nota(self):
        return self._nota

    @nota.setter
    def nota(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or not 0 <= valor <= 5:
            raise ValueError("A nota deve ser um número entre 0 e 5.")

        self._nota = valor

    def editar(self, nota, comentario):
        """Edita a resenha alterando a nota e o comentário"""
        self.nota = nota
        self._comentario = comentario