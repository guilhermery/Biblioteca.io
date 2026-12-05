class Usuario:
    """Usuário do sistema, com dados de login e livros favoritos."""

    def __init__(self, id, nome, email, senha):
        """Cria um usuário."""
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__senha = senha
        self.__favoritos = []

    @property
    def id(self):
        """Retorna o id do usuário."""
        return self.__id

    @property
    def nome(self):
        """Retorna o nome do usuário."""
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        """Altera o nome, se não for vazio."""
        if novo_nome != "":
            self.__nome = novo_nome

    @property
    def email(self):
        """Retorna o e-mail do usuário."""
        return self.__email

    @property
    def favoritos(self):
        """Retorna a lista de livros favoritos."""
        return self.__favoritos

    def verificar_senha(self, senha):
        """Retorna True se a senha estiver correta."""
        return self.__senha == senha

    def favoritar(self, livro):
        """Adiciona um livro aos favoritos, sem repetir."""
        if livro not in self.__favoritos:
            self.__favoritos.append(livro)

    def desfavoritar(self, livro):
        """Remove um livro dos favoritos, se ele estiver lá."""
        if livro in self.__favoritos:
            self.__favoritos.remove(livro)