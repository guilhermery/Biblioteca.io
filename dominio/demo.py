from dominio.autenticacao import Autenticacao

# Etapa 1 - Criar objeto de autenticação
auth = Autenticacao()

# Etapa 2 - Cadastrar usuário
ana = auth.cadastrar("Ana", "ana@email.com", "1234")

print(ana.nome, ana.email)

# Etapa 3 - Testar cadastro com e-mail repetido
print(auth.cadastrar("Outra", "ana@email.com", "abcd"))

# Etapa 4 - Testar login
print(auth.entrar("ana@email.com", "0000"))
print(auth.entrar("ana@email.com", "1234"))

print(auth.usuario_logado.nome)

# Etapa 5 - Testar livros favoritos
ana.favoritar("Dom Casmurro")
ana.favoritar("Dom Casmurro")

print(ana.favoritos)

# Etapa 6 - Remover livro dos favoritos
ana.desfavoritar("Dom Casmurro")

print(ana.favoritos)

# Etapa 7 - Fazer logout
auth.sair()

print(auth.usuario_logado)
