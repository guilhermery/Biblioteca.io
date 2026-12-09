from datetime import date

class Anotacao:
    """Classe de uma anotação feita por um usuário sobre um livro"""
    def __init__(self, id, livro, conteudo, pagina):
        self._id = id
        self._livro = livro
        self._conteudo = conteudo
        self._pagina = pagina
        self._data_criacao = date.today()
        self._excluida = False

    def editar(self, conteudo, pagina):
        """Atualiza o conteúdo e a página da anotação"""
        if self._excluida:
            raise ValueError("Não é possível editar uma anotação excluída")

        self._conteudo = conteudo
        self._pagina = pagina

    def excluir(self):
        """Marca a anotação como excluída"""
        self._conteudo = ""
        self._pagina = None
        self._excluida = True