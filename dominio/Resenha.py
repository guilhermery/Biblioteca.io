from datetime import date

"""classe sobre uma resenha escrita pelo usuário"""
class Resenha:

    """inicializa a resenha com seus dados e a data de criação dela"""
    def __init__(self, id, usuario, livro, nota, comentario):
        self._id = id
        self._usuario = usuario
        self._livro = livro
        self._nota = nota
        self._comentario = comentario
        self._data_criacao = date.today()

    """retorna a nota atribuída ao livro"""
    @property
    def nota(self):
        return self._nota

    """Retorna a nota atribuída para o livro"""
    def editar(self, nota, comentario):
        self._nota = nota
        self._comentario = comentario