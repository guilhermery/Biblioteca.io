from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()

def cabecalho(titulo, usuario=None):
    """Exibe o cabeçalho do sistema com o título e o usuário."""
    subtitulo = f"Biblioteca pessoal de {usuario}" if usuario else "Sua biblioteca pessoal"
    console.print(Panel(
        f"[bold white]BIBLIOTECA.IO[/bold white]\n[dim]{subtitulo}[/dim]",
        title=f"[bold]{titulo}[/bold]",
        border_style="blue",
        box=box.DOUBLE,
        padding=(1, 2)
    ))

def menu(opcoes):
    """Exibe as opções disponíveis em um menu."""
    texto = "\n".join(f"[bold cyan]{n}[/bold cyan]  {desc}" for n, desc in opcoes)
    console.print(Panel(texto, title="OPÇÕES", border_style="blue", box=box.ROUNDED))

def mensagem(texto, tipo="info"):
    """Exibe uma mensagem com a cor correspondente ao seu tipo."""
    cores = {"sucesso": "green", "erro": "red", "aviso": "yellow", "info": "blue"}
    console.print(Panel(texto, border_style=cores.get(tipo, "blue"), box=box.ROUNDED))

def pausar():
    """Aguarda o usuário pressionar ENTER para continuar."""
    Prompt.ask("\n[dim]Pressione ENTER para continuar[/dim]", default="")

def tabela(dados, colunas):
    """Exibe uma lista de objetos em formato de tabela."""
    tab = Table(box=box.ROUNDED, border_style="blue", header_style="bold cyan")
    for nome, _ in colunas:
        tab.add_column(nome)
    for item in dados:
        tab.add_row(*(str(valor(item)) for _, valor in colunas))
    console.print(tab)

def escolher_item(itens, descricao, nome):
    """Exibe uma lista numerada e retorna o item escolhido."""
    if not itens:
        mensagem(f"Nenhum(a) {nome} encontrado(a).", "aviso")
        return None

    for i, item in enumerate(itens, 1):
        console.print(f"[cyan]{i}[/cyan]  {descricao(item)}")
    try:
        escolha = int(Prompt.ask("Escolha uma opção"))
        if 1 <= escolha <= len(itens):
            return itens[escolha - 1]
    except ValueError:
        pass
    mensagem("Opção inválida.", "aviso")
    return None

def selecionar_livro(biblioteca):
    """Exibe os livros cadastrados e retorna o escolhido pelo ID."""
    livros = biblioteca.listar_livros()

    if not livros:
        mensagem("Sua biblioteca ainda está vazia.", "aviso")
        return None

    tabela(livros, [
        ("ID", lambda l: l.id),
        ("Título", lambda l: l.titulo),
        ("Autor", lambda l: l.autor)
    ])

    try:
        id_livro = int(Prompt.ask("ID do livro"))
        livro = next((l for l in livros if l.id == id_livro), None)
        if livro:
            return livro
    except ValueError:
        pass
    mensagem("Livro não encontrado ou ID inválido.", "aviso")
    return None

def executar_menu(titulo, usuario, opcoes):
    """Limpa a tela, exibe o menu e recebe a opção escolhida."""
    console.clear()
    cabecalho(titulo, usuario.nome)
    menu(opcoes)
    return Prompt.ask("\n[bold cyan]Escolha uma opção[/bold cyan]")
