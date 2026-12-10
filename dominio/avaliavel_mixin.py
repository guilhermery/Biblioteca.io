class AvaliavelMixin:
    """fornece métodos para gerenciar avaliações de um livro"""
    def __init__(self):
        self._avaliacoes = []

    def adicionar_avaliacao(self, resenha):
        """Adiciona uma resenha na lista de avaliações"""
        if resenha not in self._avaliacoes:
            self._avaliacoes.append(resenha)

    def remover_avaliacao(self, resenha):
        """Remove uma resenha da lista, se ela existir"""
        if resenha in self._avaliacoes:
            self._avaliacoes.remove(resenha)

    def calcular_media_avaliacoes(self):
        """Calcula a média das notas das avaliações"""
        if not self._avaliacoes:
            return 0.0

        return sum(r.nota for r in self._avaliacoes) / len(self._avaliacoes)
