from datetime import datetime, date

class MetaLeitura:
    """Classe que representa uma meta de leitura para determinado ano"""
    def __init__(self, quantidade_livros, ano):
        if not isinstance(quantidade_livros, int) or isinstance(quantidade_livros, bool) or quantidade_livros <= 0:
            raise ValueError("A quantidade de livros deve ser um inteiro positivo")

        if not isinstance(ano, int) or isinstance(ano, bool):
            raise ValueError("Ano inválido")

        self._quantidade_livros = quantidade_livros
        self._ano = ano
        self._livros_concluidos = 0

    def atualizar_progresso(self):
        """Adiciona um livro concluído ao progresso da meta"""
        if self._ano == datetime.now().year:
            if self._livros_concluidos < self._quantidade_livros:
                self._livros_concluidos += 1

    def calcular_progresso(self):
        """Calcula a porcentagem de conclusão da meta"""
        if self._ano != date.today().year or self._quantidade_livros == 0:
            return 0.0
        return (self._livros_concluidos / self._quantidade_livros) * 100

    def verificar_meta(self):
        """Verifica se a meta foi alcançada"""
        return (
            self._ano == datetime.now().year
            and self._livros_concluidos >= self._quantidade_livros
        )