class Usuario:

    # Etapa 1 - Inicialização dos atributos
    def __init__(self, id, nome, email, senha):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__senha = senha
        self.__favoritos = []

    # Etapa 2 - Acessar os atributos
    @property
    def id(self):
        return self.__id

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if novo_nome != "":
            self.__nome = novo_nome

    @property
    def email(self):
        return self.__email

    @property
    def favoritos(self):
        return self.__favoritos

    # Etapa 3 - Verificar senha
    def verificar_senha(self, senha):
        return self.__senha == senha

    # Etapa 4 - Adicionar livro aos favoritos
    def favoritar(self, livro):
        if livro not in self.__favoritos:
            self.__favoritos.append(livro)

    # Etapa 5 - Remover livro dos favoritos
    def desfavoritar(self, livro):
        if livro in self.__favoritos:
            self.__favoritos.remove(livro)