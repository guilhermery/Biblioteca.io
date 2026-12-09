
from dominio.leitura import LeituraFisica, LeituraDigital


class ExportadorBiblioteca:
    """Responsável por converter os dados da biblioteca para JSON."""

    def exportar(self, biblioteca):
        """Converte os dados da biblioteca em dicionários para JSON."""

        dados = {
            "livros": [],
            "leituras": [],
            "anotacoes": [],
            "resenhas": [],
            "metas": [],
            "favoritos": []
        }

        # Livros
        for livro in biblioteca._livros:
            dados["livros"].append({
                "id": livro.id,
                "titulo": livro.titulo,
                "autor": livro.autor,
                "genero": livro.genero,
                "total_paginas": livro.total_paginas
            })

        # Leituras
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
                registro["tipo"] = "fisica"
                registro["pagina_atual"] = leitura.pagina_atual

            elif isinstance(leitura, LeituraDigital):
                registro["tipo"] = "digital"
                registro["porcentagem"] = leitura.porcentagem

            dados["leituras"].append(registro)

        # Anotações
        for anotacao in biblioteca._anotacoes:
            dados["anotacoes"].append({
                "id": anotacao._id,
                "livro_id": anotacao._livro.id,
                "conteudo": anotacao._conteudo,
                "pagina": anotacao._pagina,
                "data_criacao": anotacao._data_criacao.isoformat()
            })

        # Resenhas
        for resenha in biblioteca._resenhas:
            dados["resenhas"].append({
                "id": resenha._id,
                "usuario_id": resenha._usuario.id,
                "livro_id": resenha._livro.id,
                "nota": resenha.nota,
                "comentario": resenha._comentario,
                "data_criacao": resenha._data_criacao.isoformat()
            })

        # Metas
        for meta in biblioteca._metas:
            dados["metas"].append({
                "quantidade_livros": meta._quantidade_livros,
                "ano": meta._ano,
                "livros_concluidos": meta._livros_concluidos
            })

        # Favoritos
        for livro in biblioteca.usuario.favoritos:
            dados["favoritos"].append(livro.id)

        return dados