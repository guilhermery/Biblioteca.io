"""Classe que fornece funcionalidades para adicionar e calcular avaliações dos livros lidos"""
class AvaliavelMixin:
    def __init__(self):
        self._avaliacoes = [] #inicializa uma lista vazia dessas avaliações

    def adicionar_avaliacao(self, resenha):
        self._avaliacoes.append(resenha) #serve pra adicionar uma resenha do usuário sobre um livro

    """remove a última avaliação da lista, caso ela exista"""
    def remover_avaliacao(self):
        if self._avaliacoes:
            self._avaliacoes.pop()

    """método que calcula a média das notas das avaliações"""
    def calcular_media_avaliacoes(self):
        if not self._avaliacoes:
            return 0.0

        return sum(r.nota for r in self._avaliacoes) / len(self._avaliacoes)