from dominio.autenticacao import Autenticacao

auth = Autenticacao()
ana = auth.cadastrar("Ana", "ana@email.com", "1234")
print(ana.nome, ana.email)

print(auth.cadastrar("Outra", "ana@email.com", "abcd"))  # None (e-mail repetido)
print(auth.entrar("ana@email.com", "0000"))              # False (senha errada)
print(auth.entrar("ana@email.com", "1234"))              # True
print(auth.usuario_logado.nome)                          # Ana

ana.favoritar("Dom Casmurro")
ana.favoritar("Dom Casmurro")
print(ana.favoritos)                                     # ['Dom Casmurro']
ana.desfavoritar("Dom Casmurro")
print(ana.favoritos)                                     # []

auth.sair()
print(auth.usuario_logado)                               # None