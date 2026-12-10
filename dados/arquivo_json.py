import json
import os
from datetime import date
from dominio.biblioteca import Biblioteca
from dominio.usuario import Usuario
from dominio.livro import Livro
from dominio.leitura import LeituraFisica, LeituraDigital
from dominio.resenha import Resenha


def reconstruir_usuarios(dados):
    """Reconstrói os usuários e suas bibliotecas a partir do JSON."""
    usuarios = []

    for registro in dados.get("usuarios", []):
        usuario = Usuario(
            registro["id"],
            registro["nome"],
            registro["email"],
            registro["senha"]
        )

        biblioteca = Biblioteca(usuario)
        usuario.biblioteca = biblioteca
        dados_biblioteca = registro["biblioteca"]

        livros = {}

        # Reconstrói os livros
        for item in dados_biblioteca["livros"]:
            livro = Livro(
                item["titulo"],
                item["autor"],
                item["genero"],
                item["total_paginas"]
            )

            livro._id = item["id"]
            livros[livro.id] = livro
            biblioteca.adicionar_livro(livro)

        if livros:
            Livro._contador_id = max(
                Livro._contador_id,
                max(livros.keys())
            )

        # Reconstrói as leituras
        for item in dados_biblioteca["leituras"]:
            livro = livros[item["livro_id"]]
            data_inicio = date.fromisoformat(item["data_inicio"])

            if item["tipo"] == "fisica":
                leitura = LeituraFisica(
                    livro, "Em andamento", data_inicio
                )
                leitura.atualizar_progresso(item["pagina_atual"])
            else:
                leitura = LeituraDigital(
                    livro, "Em andamento", data_inicio
                )
                leitura.atualizar_progresso(item["porcentagem"])

            biblioteca.adicionar_leitura(leitura)
            leitura.atualizar_status(item["status"])

            if item["data_conclusao"]:
                leitura.data_conclusao = date.fromisoformat(
                    item["data_conclusao"]
                )

        # Reconstrói as resenhas
        for item in dados_biblioteca["resenhas"]:
            resenha = Resenha(
                item["id"],
                usuario,
                livros[item["livro_id"]],
                item["nota"],
                item["comentario"]
            )

            resenha._data_criacao = date.fromisoformat(
                item["data_criacao"]
            )

            biblioteca.adicionar_resenha(resenha)

        # Reconstrói os favoritos
        for livro_id in dados_biblioteca["favoritos"]:
            usuario.favoritar(livros[livro_id])

        usuarios.append(usuario)

    return usuarios


def salvar_dados(dados, caminho="dados/dados.json"):
    """Salva os dados do sistema em um arquivo JSON."""
    pasta = os.path.dirname(caminho)

    if pasta:
        os.makedirs(pasta, exist_ok=True)

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def carregar_dados(caminho="dados/dados.json"):
    """Carrega os dados salvos no arquivo JSON."""
    if not os.path.exists(caminho):
        return {}

    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)