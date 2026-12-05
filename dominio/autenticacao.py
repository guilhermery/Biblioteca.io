from dominio.usuario import Usuario


class Autenticacao:
    """Controla os usuários cadastrados e quem está logado."""

    def __init__(self):
        """Começa sem usuários e sem ninguém logado."""
        self.__usuarios = []
        self.__usuario_logado = None

    @property
    def usuarios(self):
        """Retorna a lista de usuários cadastrados."""
        return self.__usuarios

    @property
    def usuario_logado(self):
        """Retorna o usuário logado (None se ninguém estiver logado)."""
        return self.__usuario_logado

    def cadastrar(self, nome, email, senha):
        """Cadastra um usuário. Retorna None se o e-mail já existir."""
        for usuario in self.__usuarios:
            if usuario.email == email:
                return None
        novo = Usuario(len(self.__usuarios) + 1, nome, email, senha)
        self.__usuarios.append(novo)
        return novo

    def entrar(self, email, senha):
        """Faz login. Retorna True se e-mail e senha estiverem corretos."""
        for usuario in self.__usuarios:
            if usuario.email == email and usuario.verificar_senha(senha):
                self.__usuario_logado = usuario
                return True
        return False

    def sair(self):
        """Faz logout do usuário atual."""
        self.__usuario_logado = None