from usuario import Usuario
from livro import Livro
from leitura import Leitura

class Biblioteca:
    def __init__(self, usuario: Usuario):
        if not isinstance(usuario, Usuario):
            raise ValueError("Usuário inválido")
        self._usuario = usuario
        self._livros = []
        self._leituras = []

    @property
    def usuario(self):
        return self._usuario

    def adicionar_livro(self, livro: Livro):
        if not isinstance(livro, Livro):
            raise ValueError("Livro inválido")
        if livro in self._livros:
            raise ValueError("Este livro já está na biblioteca")
        self._livros.append(livro)

    def remover_livro(self, livro: Livro):
        if livro not in self._livros:
            raise ValueError("Livro não encontrado na biblioteca")
        self._livros.remove(livro)

    def buscar_livro(self, termo: str):
        if not isinstance(termo, str) or not termo.strip():
            raise ValueError("Termo de busca inválido")
        termo = termo.strip().lower()

        for livro in self._livros:
            titulo = livro.titulo.strip().lower()
            if termo == titulo:
                return livro
        return None

    def listar_livros(self):
        return self._livros.copy()

    def adicionar_leitura(self, leitura: Leitura):
        if not isinstance(leitura, Leitura):
            raise ValueError("Leitura inválida")
        if leitura in self._leituras:
            raise ValueError("Esta leitura já está na biblioteca")
        self._leituras.append(leitura)

    def remover_leitura(self, leitura: Leitura):
        if leitura not in self._leituras:
            raise ValueError("Leitura não encontrada na biblioteca")
        self._leituras.remove(leitura)

    def filtrar_por_status(self, status: str):
        if status not in ["Em andamento", "Concluída"]:
            raise ValueError("Status inválido")
        nova_lista = []
        for leitura in self._leituras:
            if leitura.status == status:
                nova_lista.append(leitura)
        return nova_lista