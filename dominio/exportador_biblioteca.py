from dominio.leitura import LeituraFisica, LeituraDigital

class ExportadorBiblioteca:
    """Converte os dados da biblioteca para JSON."""
    def exportar(self, biblioteca):
        """Converte livros, leituras e resenhas em dicionários."""

        dados = {
            "livros": [],
            "leituras": [],
            "resenhas": [],
            "favoritos": []
        }

        for livro in biblioteca._livros:
            dados["livros"].append({
                "id": livro.id,
                "titulo": livro.titulo,
                "autor": livro.autor,
                "genero": livro.genero,
                "total_paginas": livro.total_paginas
            })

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

        for resenha in biblioteca._resenhas:
            dados["resenhas"].append({
                "id": resenha._id,
                "usuario_id": resenha._usuario.id,
                "livro_id": resenha._livro.id,
                "nota": resenha.nota,
                "comentario": resenha._comentario,
                "data_criacao": resenha._data_criacao.isoformat()
            })

        for livro in biblioteca.usuario.favoritos:
            dados["favoritos"].append(livro.id)

        return dados