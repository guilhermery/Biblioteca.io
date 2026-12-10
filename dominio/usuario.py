class Usuario:
    """Representa um usuário do sistema."""
    def __init__(self, id, nome, email, senha):
        """Inicializa o usuário com seus dados."""
        self._id = id
        self._nome = nome
        self._email = email
        self._senha = senha
        self._biblioteca = None
        self._favoritos = []

    @property
    def biblioteca(self):
        """Retorna a biblioteca do usuário."""
        return self._biblioteca

    @biblioteca.setter
    def biblioteca(self, biblioteca):
        """Define a biblioteca do usuário."""
        self._biblioteca = biblioteca

    @property
    def id(self):
        """Retorna o ID do usuário."""
        return self._id

    @property
    def nome(self):
        """Retorna o nome do usuário."""
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        """Altera o nome após validar o texto."""
        if not isinstance(novo_nome, str) or not novo_nome.strip():
            raise ValueError("Nome inválido")
        self._nome = novo_nome.strip()

    @property
    def email(self):
        """Retorna o e-mail do usuário."""
        return self._email

    @property
    def favoritos(self):
        """Retorna a lista de livros favoritos."""
        return self._favoritos.copy()

    def verificar_senha(self, senha):
        """Verifica se a senha informada está correta."""
        return self._senha == senha

    def favoritar(self, livro):
        """Adiciona um livro aos favoritos."""
        if livro not in self._favoritos:
            self._favoritos.append(livro)

    def desfavoritar(self, livro):
        """Remove um livro dos favoritos."""
        if livro in self._favoritos:
            self._favoritos.remove(livro)