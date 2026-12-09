from dominio.usuario import Usuario
from dominio.livro import Livro
from dominio.leitura import Leitura
from dominio.exportador_biblioteca import ExportadorBiblioteca

class Biblioteca:
    """Gerencia os livros, leituras, anotações, resenhas e metas de um usuário."""
    def __init__(self, usuario: Usuario):
        if not isinstance(usuario, Usuario):
            raise ValueError("Usuário inválido")

        self._usuario = usuario
        self._livros = []
        self._leituras = []
        self._anotacoes = []
        self._resenhas = []
        self._metas = []

    @property
    def usuario(self):
        return self._usuario

    def adicionar_livro(self, livro: Livro):
        """Adiciona um livro à biblioteca"""
        if not isinstance(livro, Livro):
            raise ValueError("Livro inválido")

        if livro in self._livros:
            raise ValueError("Este livro já está na biblioteca")

        self._livros.append(livro)

    def remover_livro(self, livro: Livro):
        """Remove um livro da biblioteca"""
        if livro not in self._livros:
            raise ValueError("Livro não encontrado na biblioteca")

        for leitura in self._leituras:
            if leitura.livro == livro:
                raise ValueError("Não é possível remover um livro que possui leitura associada")

        self._livros.remove(livro)

    def buscar_livro(self, termo: str):
        """Busca um livro pelo título"""
        if not isinstance(termo, str) or not termo.strip():
            raise ValueError("Termo de busca inválido")

        termo = termo.strip().lower()
        for livro in self._livros:
            titulo = livro.titulo.strip().lower()
            if termo == titulo:
                return livro
        return None

    def listar_livros(self):
        """Retorna uma copia da lista de livros da biblioteca"""
        return self._livros.copy()

    def adicionar_leitura(self, leitura):
        """Adiciona uma leitura à biblioteca"""
        if not isinstance(leitura, Leitura):
            raise TypeError("O objeto precisa ser uma leitura válida.")

        if leitura in self._leituras:
            raise ValueError("Essa leitura já está cadastrada.")

        if leitura.livro not in self._livros:
            raise ValueError("O livro não pertence à biblioteca.")

        for leitura_existente in self._leituras:
            if leitura_existente.livro == leitura.livro:
                raise ValueError("Esse livro já possui uma leitura cadastrada.")

        self._leituras.append(leitura)
        leitura.definir_biblioteca(self)

    def remover_leitura(self, leitura: Leitura):
        """Remove uma leitura da biblioteca"""
        if leitura not in self._leituras:
            raise ValueError("Leitura não encontrada na biblioteca")

        self._leituras.remove(leitura)

    def filtrar_por_status(self, status: str):
        """Retorna as leituras com o status informado"""
        if status not in ["Em andamento", "Concluída"]:
            raise ValueError("Status inválido")

        nova_lista = []

        for leitura in self._leituras:
            if leitura.status == status:
                nova_lista.append(leitura)

        return nova_lista

    def adicionar_anotacao(self, anotacao):
        """Adiciona uma anotação a biblioteca"""
        self._anotacoes.append(anotacao)

    def remover_anotacao(self, anotacao):
        """Remove uma anotação da biblioteca"""
        if anotacao in self._anotacoes:
            self._anotacoes.remove(anotacao)
            return True
        return False

    def listar_anotacoes(self, livro=None):
        """Lista as anotações podendo filtrar por livro"""
        if livro is None:
            return self._anotacoes.copy()

        return [a for a in self._anotacoes if a._livro == livro]

    def adicionar_resenha(self, resenha):
        """Adiciona uma resenha a biblioteca e a lista de avaliações do livro"""
        self._resenhas.append(resenha)
        resenha._livro.adicionar_avaliacao(resenha)

    def remover_resenha(self, resenha):
        """Remove uma resenha da biblioteca e das avaliações do livro"""
        if resenha in self._resenhas:
            self._resenhas.remove(resenha)
            resenha._livro.remover_avaliacao(resenha)
            return True
        return False

    def listar_resenhas(self, livro=None):
        """Lista as resenhas podendo filtrar por livro"""
        if livro is None:
            return self._resenhas.copy()

        return [r for r in self._resenhas if r._livro == livro]

    def adicionar_meta(self, meta):
        """Adiciona uma meta de leitura a biblioteca"""
        self._metas.append(meta)

    def listar_metas(self):
        """Retorna lista de metas de leitura"""
        return self._metas.copy()

    def calcular_estatisticas(self):
        """Calcula estatisticas sobre livros, leituras, anotações e resenhas"""
        concluidas = len(self.filtrar_por_status("Concluída"))
        andamento = len(self.filtrar_por_status("Em andamento"))

        return {
            "total_livros": len(self._livros),
            "total_leituras": len(self._leituras),
            "leituras_concluidas": concluidas,
            "leituras_em_andamento": andamento,
            "total_anotacoes": len(self._anotacoes),
            "total_resenhas": len(self._resenhas)
        }

    def exportar_dados(self):
        """Exporta os dados da biblioteca para JSON."""
        exportador = ExportadorBiblioteca()
        return exportador.exportar(self)

    def concluir_leitura(self, leitura):
        """Conclui uma leitura e atualiza o progresso das metas"""
        if leitura not in self._leituras:
            return False

        if leitura.status == "Concluída":
            return False

        leitura.concluir_leitura()
        self.atualizar_metas()

        return True

    def atualizar_metas(self):
        """Atualiza o progresso de todas as metas"""
        for meta in self._metas:
            meta.atualizar_progresso()