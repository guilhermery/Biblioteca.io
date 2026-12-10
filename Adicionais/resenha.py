from datetime import date

"""Classe que representa uma resenha feita por um usuário sobre um livro."""
class Resenha:
    """método que inicializa a resenha com seus dados e a data de criação"""
    def __init__(self, id, usuario, livro, nota, comentario):
        self._id = id
        self._usuario = usuario
        self._livro = livro
        self._data_criacao = date.today()
        self.editar(nota, comentario)

    """Retorna a nota atribuída ao livro"""
    @property
    def nota(self):
        return self._nota

    """altera a nota e o comentário da resenha"""
    def editar(self, nota, comentario):
        if not isinstance(nota, (int, float)) or isinstance(nota, bool) or not 0 <= nota <= 5:
            raise ValueError("A nota deve estar entre 0 e 5.")

        if not isinstance(comentario, str):
            raise ValueError("Comentário inválido.")

        self._nota = nota
        self._comentario = comentario