from datetime import date
from rich.console import Console
from rich.prompt import Prompt
from interface import (
    cabecalho,
    menu,
    mensagem,
    pausar,
    tabela,
    escolher_item,
    selecionar_livro,
    executar_menu
)
from dominio.autenticacao import Autenticacao
from dominio.livro import Livro
from dominio.leitura import LeituraFisica, LeituraDigital
from dominio.resenha import Resenha
from dados.arquivo_json import (
    carregar_dados,
    reconstruir_usuarios,
    salvar_dados
)

console = Console()

def salvar_usuarios(autenticacao):
    """Organiza os dados dos usuários e salva as bibliotecas em JSON."""
    
    dados = {"usuarios": []}

    for usuario in autenticacao.usuarios:
        biblioteca = usuario.biblioteca
        dados_biblioteca = {
            "livros": [
                {
                    "id": l.id,
                    "titulo": l.titulo,
                    "autor": l.autor,
                    "genero": l.genero,
                    "total_paginas": l.total_paginas
                }
                for l in biblioteca.listar_livros()
            ],
            "leituras": [],
            "resenhas": [],
            "favoritos": [l.id for l in usuario.favoritos]
        }

        for leitura in biblioteca._leituras:
            registro = {
                "livro_id": leitura.livro.id,
                "status": leitura.status,
                "data_inicio": leitura.data_inicio.isoformat(),
                "data_conclusao": (
                    leitura.data_conclusao.isoformat()
                    if leitura.data_conclusao else None
                )
            }

            if isinstance(leitura, LeituraFisica):
                registro.update({
                    "tipo": "fisica",
                    "pagina_atual": leitura.pagina_atual
                })
            else:
                registro.update({
                    "tipo": "digital",
                    "porcentagem": leitura.porcentagem
                })

            dados_biblioteca["leituras"].append(registro)

        for r in biblioteca.listar_resenhas():
            dados_biblioteca["resenhas"].append({
                "id": r._id,
                "livro_id": r._livro.id,
                "nota": r.nota,
                "comentario": r._comentario,
                "data_criacao": r._data_criacao.isoformat()
            })

        dados["usuarios"].append({
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email,
            "senha": usuario._senha,
            "biblioteca": dados_biblioteca
        })

    salvar_dados(dados)

def proximo_id(resenhas):
    """Retorna o próximo ID disponível para uma nova resenha."""
    return max((r._id for r in resenhas), default=0) + 1

def menu_biblioteca(usuario, autenticacao):
    """Gerencia as operações de adicionar, listar, buscar e remover livros."""
    biblioteca = usuario.biblioteca

    while True:
        op = executar_menu("MINHA BIBLIOTECA", usuario, [
            ("1", "Adicionar livro"),
            ("2", "Listar livros"),
            ("3", "Buscar livro"),
            ("4", "Remover livro"),
            ("0", "Voltar")
        ])

        if op == "1":
            try:
                livro = Livro(
                    Prompt.ask("Título"),
                    Prompt.ask("Autor"),
                    Prompt.ask("Gênero"),
                    int(Prompt.ask("Total de páginas"))
                )

                biblioteca.adicionar_livro(livro)
                salvar_usuarios(autenticacao)
                mensagem("Livro adicionado!", "sucesso")

            except (ValueError, TypeError) as erro:
                mensagem(str(erro), "erro")

        elif op == "2":
            livros = biblioteca.listar_livros()

            if livros:
                tabela(livros, [
                    ("ID", lambda l: l.id),
                    ("Título", lambda l: l.titulo),
                    ("Autor", lambda l: l.autor),
                    ("Gênero", lambda l: l.genero),
                    ("Páginas", lambda l: l.total_paginas)
                ])
            else:
                mensagem("Sua biblioteca está vazia.", "aviso")

        elif op == "3":
            livro = biblioteca.buscar_livro(Prompt.ask("Título para buscar"))

            if livro:
                tabela([livro], [
                    ("ID", lambda l: l.id),
                    ("Título", lambda l: l.titulo),
                    ("Autor", lambda l: l.autor),
                    ("Gênero", lambda l: l.genero),
                    ("Páginas", lambda l: l.total_paginas)
                ])
            else:
                mensagem("Livro não encontrado.", "aviso")

        elif op == "4":
            livro = selecionar_livro(biblioteca)

            if livro:
                try:
                    biblioteca.remover_livro(livro)
                    salvar_usuarios(autenticacao)
                    mensagem("Livro removido.", "sucesso")
                except ValueError as erro:
                    mensagem(str(erro), "erro")

        elif op == "0":
            break

        else:
            mensagem("Opção inválida.", "aviso")

        pausar()

def menu_leituras(usuario, autenticacao):
    """Gerencia o início, a consulta, a atualização e a remoção de leituras."""
    biblioteca = usuario.biblioteca

    while True:
        op = executar_menu("MINHAS LEITURAS", usuario, [
            ("1", "Iniciar leitura"),
            ("2", "Listar leituras"),
            ("3", "Atualizar progresso"),
            ("4", "Listar concluídas"),
            ("5", "Listar em andamento"),
            ("6", "Remover leitura"),
            ("0", "Voltar")
        ])

        todas = (
            biblioteca.filtrar_por_status("Em andamento")
            + biblioteca.filtrar_por_status("Concluída")
        )

        if op == "1":
            livro = selecionar_livro(biblioteca)

            if livro:
                tipo = Prompt.ask("Tipo: [cyan]1[/cyan] Física  [cyan]2[/cyan] Digital")
                try:
                    if tipo == "1":
                        leitura = LeituraFisica(livro, "Em andamento", date.today())
                    elif tipo == "2":
                        leitura = LeituraDigital(livro, "Em andamento", date.today())
                    else:
                        mensagem("Tipo inválido.", "aviso")
                        pausar()
                        continue
                    biblioteca.adicionar_leitura(leitura)
                    salvar_usuarios(autenticacao)
                    mensagem("Leitura iniciada!", "sucesso")
                except (ValueError, TypeError) as erro:
                    mensagem(str(erro), "erro")

        elif op in ("2", "4", "5"):
            if op == "4":
                leituras = biblioteca.filtrar_por_status("Concluída")
            elif op == "5":
                leituras = biblioteca.filtrar_por_status("Em andamento")
            else:
                leituras = todas

            if leituras:
                tabela(leituras, [
                    ("Livro", lambda l: l.livro.titulo),
                    ("Tipo", lambda l: "Física" if isinstance(l, LeituraFisica) else "Digital"),
                    ("Status", lambda l: l.status),
                    ("Progresso", lambda l: f"{l.calcular_progresso():.1f}%")
                ])
            else:
                mensagem("Nenhuma leitura encontrada.", "aviso")

        elif op == "3":
            em_andamento = biblioteca.filtrar_por_status("Em andamento")

            leitura = escolher_item(
                em_andamento,
                lambda l: f"{l.livro.titulo} ({l.calcular_progresso():.1f}%)",
                "leitura em andamento"
            )

            if leitura:
                try:
                    pergunta = (
                        "Página atual"
                        if isinstance(leitura, LeituraFisica)
                        else "Porcentagem concluída (0 a 100)"
                    )

                    if isinstance(leitura, LeituraFisica):
                        valor = int(Prompt.ask(pergunta))
                    else:
                        valor = float(Prompt.ask(pergunta))

                    leitura.atualizar_progresso(valor)
                    salvar_usuarios(autenticacao)
                    mensagem("Progresso atualizado!", "sucesso")

                except (ValueError, TypeError) as erro:
                    mensagem(str(erro), "erro")

        elif op == "6":
            leitura = escolher_item(
                todas,
                lambda l: f"{l.livro.titulo} — {l.status}",
                "leitura"
            )

            if leitura:
                try:
                    biblioteca.remover_leitura(leitura)
                    salvar_usuarios(autenticacao)
                    mensagem("Leitura removida.", "sucesso")
                except ValueError as erro:
                    mensagem(str(erro), "erro")

        elif op == "0":
            break

        else:
            mensagem("Opção inválida.", "aviso")

        pausar()

def menu_favoritos(usuario, autenticacao):
    """Gerencia a adição, a listagem e a remoção de livros favoritos."""
    biblioteca = usuario.biblioteca

    while True:
        op = executar_menu("MEUS FAVORITOS", usuario, [
            ("1", "Adicionar favorito"),
            ("2", "Listar favoritos"),
            ("3", "Remover favorito"),
            ("0", "Voltar")
        ])

        if op == "1":
            livro = selecionar_livro(biblioteca)

            if livro:
                usuario.favoritar(livro)
                salvar_usuarios(autenticacao)
                mensagem("Livro adicionado aos favoritos!", "sucesso")

        elif op == "2":
            if usuario.favoritos:
                tabela(usuario.favoritos, [
                    ("Título", lambda l: l.titulo),
                    ("Autor", lambda l: l.autor),
                    ("Gênero", lambda l: l.genero)
                ])
            else:
                mensagem("Você ainda não possui favoritos.", "aviso")

        elif op == "3":
            livro = escolher_item(
                usuario.favoritos,
                lambda l: l.titulo,
                "favorito"
            )

            if livro:
                usuario.desfavoritar(livro)
                salvar_usuarios(autenticacao)
                mensagem("Favorito removido.", "sucesso")

        elif op == "0":
            break

        else:
            mensagem("Opção inválida.", "aviso")

        pausar()

def menu_resenhas(usuario, autenticacao):
    """Gerencia a criação, a listagem, a edição e a remoção de resenhas."""
    biblioteca = usuario.biblioteca

    while True:
        op = executar_menu("RESENHAS E AVALIAÇÕES", usuario, [
            ("1", "Criar resenha"),
            ("2", "Listar resenhas"),
            ("3", "Editar resenha"),
            ("4", "Remover resenha"),
            ("5", "Consultar média de um livro"),
            ("0", "Voltar")
        ])

        resenhas = biblioteca.listar_resenhas()

        if op == "1":
            livro = selecionar_livro(biblioteca)

            if livro:
                if any(r._livro.id == livro.id for r in resenhas):
                    mensagem("Você já possui uma resenha para esse livro. Edite a existente.", "aviso")
                else:
                    try:
                        nota = float(Prompt.ask("Nota de 0 a 5"))
                        comentario = Prompt.ask("Comentário")

                        resenha = Resenha(
                            proximo_id(resenhas),
                            usuario,
                            livro,
                            nota,
                            comentario
                        )

                        biblioteca.adicionar_resenha(resenha)
                        salvar_usuarios(autenticacao)
                        mensagem("Resenha cadastrada!", "sucesso")

                    except (ValueError, TypeError) as erro:
                        mensagem(str(erro), "erro")

        elif op == "2":
            if resenhas:
                tabela(resenhas, [
                    ("ID", lambda r: r._id),
                    ("Livro", lambda r: r._livro.titulo),
                    ("Nota", lambda r: r.nota),
                    ("Comentário", lambda r: r._comentario)
                ])
            else:
                mensagem("Nenhuma resenha cadastrada.", "aviso")

        elif op in ("3", "4"):
            resenha = escolher_item(
                resenhas,
                lambda r: f"ID {r._id} — {r._livro.titulo} (nota {r.nota})",
                "resenha"
            )

            if resenha:
                try:
                    if op == "3":
                        resenha.editar(
                            float(Prompt.ask("Nova nota de 0 a 5")),
                            Prompt.ask("Novo comentário")
                        )
                        mensagem("Resenha atualizada!", "sucesso")
                    else:
                        biblioteca.remover_resenha(resenha)
                        mensagem("Resenha removida!", "sucesso")

                    salvar_usuarios(autenticacao)

                except (ValueError, TypeError) as erro:
                    mensagem(str(erro), "erro")

        elif op == "5":
            livro = selecionar_livro(biblioteca)

            if livro:
                mensagem(
                    f"Avaliações: {livro.quantidade_avaliacoes()}\n"
                    f"Média: {livro.calcular_media_avaliacoes():.1f} / 5"
                )

        elif op == "0":
            break

        else:
            mensagem("Opção inválida.", "aviso")

        pausar()

def menu_principal(usuario, autenticacao):
    """Exibe o menu principal e direciona o usuário para as funcionalidades."""
    menus = {
        "1": menu_biblioteca,
        "2": menu_leituras,
        "3": menu_favoritos,
        "4": menu_resenhas
    }

    while True:
        op = executar_menu("MENU PRINCIPAL", usuario, [
            ("1", "Minha biblioteca"),
            ("2", "Minhas leituras"),
            ("3", "Favoritos"),
            ("4", "Resenhas e avaliações"),
            ("0", "Sair da conta")
        ])

        if op in menus:
            menus[op](usuario, autenticacao)

        elif op == "0":
            autenticacao.sair()
            break

        else:
            mensagem("Opção inválida.", "aviso")

        pausar()

def iniciar_sistema():
    """Carrega os usuários e inicia o acesso ao sistema."""
    autenticacao = Autenticacao()
    autenticacao.carregar_usuarios(reconstruir_usuarios(carregar_dados()))

    while True:
        console.clear()
        cabecalho("ACESSO AO SISTEMA")
        menu([
            ("1", "Entrar"),
            ("2", "Cadastrar"),
            ("0", "Encerrar")
        ])

        op = Prompt.ask("\n[bold cyan]Escolha uma opção[/bold cyan]")

        if op == "1":
            email = Prompt.ask("E-mail")
            senha = Prompt.ask("Senha")

            if autenticacao.entrar(email, senha):
                usuario = autenticacao.usuario_logado
                mensagem(f"Bem-vindo, {usuario.nome}!", "sucesso")
                menu_principal(usuario, autenticacao)
            else:
                mensagem("E-mail ou senha incorretos.", "erro")

        elif op == "2":
            try:
                usuario = autenticacao.cadastrar(
                    Prompt.ask("Nome"),
                    Prompt.ask("E-mail"),
                    Prompt.ask("Senha")
                )

                if usuario is None:
                    mensagem("Este e-mail já está cadastrado.", "aviso")
                else:
                    salvar_usuarios(autenticacao)
                    mensagem("Cadastro realizado com sucesso!", "sucesso")

            except ValueError as erro:
                mensagem(str(erro), "erro")

        elif op == "0":
            console.print("\n[dim]Até logo![/dim]")
            break

        else:
            mensagem("Opção inválida.", "aviso")
        
        pausar()

iniciar_sistema()