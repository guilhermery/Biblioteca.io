from dominio.biblioteca import Biblioteca
from dominio.usuario import Usuario

class Autenticacao:

    def __init__(self):
        self._usuarios = []
        self._usuario_logado = None

    @property
    def usuarios(self):
        return self._usuarios.copy()

    @property
    def usuario_logado(self):
        return self._usuario_logado

    def cadastrar(self, nome, email, senha):
        """Cadastra um novo usuário"""
        if not all(isinstance(valor, str) and valor.strip() for valor in (nome, email, senha)):
            raise ValueError("Preencha todos os campos corretamente")

        for usuario in self._usuarios:
            if usuario.email.lower() == email.strip().lower():
                return None

        usuario = Usuario(len(self._usuarios) + 1, nome.strip(), email.strip(), senha.strip())
        usuario.biblioteca = Biblioteca(usuario)

        self._usuarios.append(usuario)
        return usuario

    def entrar(self, email, senha):
        """Realiza o login"""
        for usuario in self._usuarios:
            if usuario.email.lower() == email.strip().lower() and usuario.verificar_senha(senha):
                self._usuario_logado = usuario
                return True
        return False

    def sair(self):
        """Realiza o logout"""
        self._usuario_logado = None

    def calcular_ranking(self):
        """Calcula o ranking entre os usuarios existentes"""
        ranking = []

        for usuario in self._usuarios:
            concluidas = len(usuario.biblioteca.filtrar_por_status("Concluída"))

            ranking.append({
                "usuario": usuario.nome,
                "leituras_concluidas": concluidas
            })

        return sorted(
            ranking,
            key=lambda item: item["leituras_concluidas"],
            reverse=True
        )

    def carregar_usuarios(self, usuarios):
        """Carrega a lista de usuarios armazenada no sistema"""
        self._usuarios = usuarios