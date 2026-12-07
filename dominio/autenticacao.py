from dominio.usuario import Usuario


class Autenticacao:

    # Etapa 1 - Inicialização dos atributos
    def __init__(self):
        self.__usuarios = []
        self.__usuario_logado = None

    # Etapa 2 - Acessar os atributos
    @property
    def usuarios(self):
        return self.__usuarios

    @property
    def usuario_logado(self):
        return self.__usuario_logado

    # Etapa 3 - Cadastrar usuário
    def cadastrar(self, nome, email, senha):
        for usuario in self.__usuarios:
            if usuario.email == email:
                return None

        novo = Usuario(len(self.__usuarios) + 1, nome, email, senha)
        self.__usuarios.append(novo)

        return novo

    # Etapa 4 - Fazer login
    def entrar(self, email, senha):
        for usuario in self.__usuarios:
            if usuario.email == email and usuario.verificar_senha(senha):
                self.__usuario_logado = usuario
                return True

        return False

    # Etapa 5 - Fazer logout
    def sair(self):
        self.__usuario_logado = None