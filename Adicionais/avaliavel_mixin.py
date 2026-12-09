class AvaliavelMixin:
    """Classe que fornece funcionalidades para adicionar e calcular avaliações dos livros lidos"""
    def __init__(self):
        self._avaliacoes = []

    def adicionar_avaliacao(self, resenha):
        """Adiciona a avaliação à lista"""
        self._avaliacoes.append(resenha)

    def remover_avaliacao(self, resenha):
        """Remove a avaliação informada, se ela existir"""
        if resenha in self._avaliacoes:
            self._avaliacoes.remove(resenha)

    def calcular_media_avaliacoes(self):
        """Calcula a média das notas das avaliações"""
        if not self._avaliacoes:
            return 0.0

        return sum(r.nota for r in self._avaliacoes) / len(self._avaliacoes)
