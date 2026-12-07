from datetime import date
"""Classe de uma anotação feita por um usuário sobre um livro"""
class Anotacao:


    """método que inicia a anotação com seus dados e a data de criação"""
    def __init__(self, id, livro, conteudo, pagina):
        self._id = id
        self._livro = livro
        self._conteudo = conteudo
        self._pagina = pagina
        self._data_criacao = date.today()


    """Método que atualiza o conteúdo e a página da anotação"""
    def editar(self, conteudo, pagina):
        self._conteudo = conteudo
        self._pagina = pagina

    def excluir(self):
        """limpa o conteúdo da anotação e confirma a exclusão"""