from dominio.biblioteca import Biblioteca
from dominio.usuario import Usuario

class Autenticacao:
    """Gerencia o cadastro e o acesso dos usuários."""
    def __init__(self):
        """Inicializa a lista de usuários e o usuário logado."""
        self._usuarios = []
        self._usuario_logado = None

    @property
    def usuarios(self):
        """Retorna uma cópia da lista de usuários."""
        return self._usuarios.copy()

    @property
    def usuario_logado(self):
        """Retorna o usuário atualmente logado."""
        return self._usuario_logado

    def cadastrar(self, nome, email, senha):
        """Cadastra um novo usuário no sistema."""
        if not all(isinstance(valor, str) and valor.strip() for valor in (nome, email, senha)):
            raise ValueError("Preencha todos os campos corretamente")

        for usuario in self._usuarios:
            if usuario.email.lower() == email.strip().lower():
                return None
            
        usuario = Usuario(
            len(self._usuarios) + 1,
            nome.strip(),
            email.strip(),
            senha.strip()
        )

        usuario.biblioteca = Biblioteca(usuario)
        
        self._usuarios.append(usuario)
        return usuario

    def entrar(self, email, senha):
        """Verifica os dados e realiza o login."""
        for usuario in self._usuarios:
            if usuario.email.lower() == email.strip().lower() and usuario.verificar_senha(senha):
                self._usuario_logado = usuario
                return True
        return False

    def sair(self):
        """Encerra a sessão do usuário."""
        self._usuario_logado = None

    def carregar_usuarios(self, usuarios):
        """Carrega os usuários armazenados no sistema."""
        self._usuarios = usuarios