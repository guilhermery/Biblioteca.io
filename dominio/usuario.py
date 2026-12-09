class Usuario:
    
    def __init__(self, id, nome, email, senha):
        self._id = id
        self._nome = nome
        self._email = email
        self._senha = senha
        self._biblioteca = None
        self._favoritos = []

    @property
    def biblioteca(self):
        return self._biblioteca

    @biblioteca.setter
    def biblioteca(self, biblioteca):
        self._biblioteca = biblioteca
    
    @property
    def id(self):
        return self._id

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo_nome):
        if not isinstance(novo_nome, str) or not novo_nome.strip():
            raise ValueError("Nome inválido")
        self._nome = novo_nome.strip()

    @property
    def email(self):
        return self._email

    @property
    def favoritos(self):
        return self._favoritos.copy()

    def verificar_senha(self, senha):
        """Verifica a senha do usuário"""
        return self._senha == senha

    def favoritar(self, livro):
        """Adiciona livro aos favoritos"""
        if livro not in self._favoritos:
            self._favoritos.append(livro)

    def desfavoritar(self, livro):
        """Remove livro dos favoritos"""
        if livro in self._favoritos:
            self._favoritos.remove(livro)

    def exportar_dados(self):
        """Exporta os dados do usuario e da biblioteca"""
        return {
            "id": self._id,
            "nome": self._nome,
            "email": self._email,
            "senha": self._senha,
            "biblioteca": self.biblioteca.exportar_dados()
        }