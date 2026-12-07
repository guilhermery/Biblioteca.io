from MetaLeitura import MetaLeitura
from Resenha import Resenha
from AvaliavelMixin import AvaliavelMixin
from Anotacao import Anotacao

#Meta de leitura
meta = MetaLeitura(3, 2026)

meta.atualizar_progresso()
meta.atualizar_progresso()

print("==> Meta de leitura <==")
print(f"Progresso: {meta.calcular_progresso():.2f}%")
print(f"Meta alcançada: {meta.verificar_meta()}")


#resenhas
resenha1 = Resenha(1, "wagner", "Crime e Castigo", 4, "ótimo livro")
resenha2 = Resenha(2, "wagner", "Os Irmãos Karamazov", 5, "excelente livro")

print("\n==> resenhas <==")
print(f"Nota da primeira resenha: {resenha1.nota}")

resenha1.editar(5, "livro excelente")

print(f"nova nota da primeira resenha: {resenha1.nota}")


#avaliações
avaliacoes = AvaliavelMixin()

avaliacoes.adicionar_avaliacao(resenha1)
avaliacoes.adicionar_avaliacao(resenha2)

print("\n==> avaliações <==")
print(f"Média das avaliações: {avaliacoes.calcular_media_avaliacoes():.2f}")

avaliacoes.remover_avaliacao()

print(f"Média após remover avaliação: {avaliacoes.calcular_media_avaliacoes():.2f}")


#Anotações
anotacao = Anotacao(1, "Crime e Castigo", "Meu personagem favorito é o Razumikhin!", 382)

print("\n-> anotações <-")
print(f"Anotação criada na página: {anotacao._pagina}")

anotacao.editar("Mudei de ideia. Talvez eu ache a Sófia a melhor personagem.", 382)

print(f"Anotação editada: {anotacao._pagina}")

anotacao.excluir()

print(f"Conteúdo após exclusão: '{anotacao._conteudo}'")