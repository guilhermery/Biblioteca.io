from datetime import datetime
"""a classe representa uma meta de leitura para determinado ano"""
class MetaLeitura:

    """inicializaador que define a quantidade de livros e o ano da meta"""
    def __init__(self, quantidade_livros, ano):
        self._quantidade_livros = quantidade_livros
        self._ano = ano
        self._livros_concluidos = 0

    """adiciona um livro concluído ao progresso da meta de leitura"""
    def atualizar_progresso(self):
        if self._ano == datetime.now().year:
            if self._livros_concluidos < self._quantidade_livros:
                self._livros_concluidos += 1

    """Calcula a porcentagem de conclusão da meta"""
    def calcular_progresso(self):
        if self._ano != datetime.now().year:
            return 0.0
        return min(self._livros_concluidos / self._quantidade_livros * 100, 100.0)

    """verifica se a meta foi alcançada"""
    def verificar_meta(self):
        return (
            self._ano == datetime.now().year
            and self._livros_concluidos >= self._quantidade_livros
        )