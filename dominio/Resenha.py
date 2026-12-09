from datetime import date

class Resenha:
    """Representa uma resenha escrita por um usuário sobre um livro."""
    def __init__(self, id, usuario, livro, nota, comentario):
        """Inicializa a resenha com seus dados e a data de criação."""
        self._id = id
        self._usuario = usuario
        self._livro = livro
        self._data_criacao = date.today()
        self.editar(nota, comentario)

    @property
    def nota(self):
        """Retorna a nota atribuída ao livro."""
        return self._nota

    def editar(self, nota, comentario):
        """Altera a nota e o comentário da resenha."""
        if not isinstance(nota, (int, float)) or isinstance(nota, bool) or not 0 <= nota <= 5:
            raise ValueError("A nota deve estar entre 0 e 5.")

        if not isinstance(comentario, str):
            raise ValueError("Comentário inválido.")

        self._nota = nota
        self._comentario = comentario