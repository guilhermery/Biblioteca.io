from abc import ABC, abstractmethod
from datetime import date
from dominio.livro import Livro

class Leitura(ABC):
    """Classe abstrata que representa uma leitura."""
    def __init__(self, livro: Livro, status: str, data_inicio: date):
        """Inicializa uma leitura com livro, status e data de início."""
        self.livro = livro
        self.status = status
        self.data_inicio = data_inicio
        self.data_conclusao = None
        self._biblioteca = None

    @property
    def livro(self):
        """Retorna o livro associado à leitura."""
        return self._livro

    @livro.setter
    def livro(self, valor):
        """Define o livro da leitura após validar o objeto."""
        if not isinstance(valor, Livro):
            raise ValueError("Livro inválido")
        self._livro = valor

    @property
    def status(self):
        """Retorna o status atual da leitura."""
        return self._status

    @status.setter
    def status(self, valor):
        """Define o status da leitura."""
        if valor not in ["Em andamento", "Concluída"]:
            raise ValueError("Status inválido")
        self._status = valor

    @property
    def data_inicio(self):
        """Retorna a data de início da leitura."""
        return self._data_inicio

    @data_inicio.setter
    def data_inicio(self, valor):
        """Define a data de início após validar o tipo."""
        if not isinstance(valor, date):
            raise ValueError("Data de início inválida")
        self._data_inicio = valor

    @property
    def data_conclusao(self):
        """Retorna a data de conclusão da leitura."""
        return self._data_conclusao

    @data_conclusao.setter
    def data_conclusao(self, valor):
        """Define a data de conclusão da leitura."""
        if valor is not None and not isinstance(valor, date):
            raise ValueError("Data de conclusão inválida")
        self._data_conclusao = valor

    def atualizar_status(self, status):
        """Atualiza o status e a data de conclusão da leitura."""
        self.status = status
        self.data_conclusao = date.today() if status == "Concluída" else None

    def definir_biblioteca(self, biblioteca):
        """Associa a leitura à biblioteca do usuário."""
        self._biblioteca = biblioteca

    def iniciar_leitura(self):
        """Altera o status da leitura para em andamento."""
        self.atualizar_status("Em andamento")

    def concluir_leitura(self):
        """Altera o status da leitura para concluída."""
        self.atualizar_status("Concluída")

    @abstractmethod
    def atualizar_progresso(self, valor):
        """Atualiza o progresso da leitura."""
        pass

    @abstractmethod
    def calcular_progresso(self):
        """Calcula o percentual de progresso da leitura."""
        pass

class LeituraFisica(Leitura):
    """Representa a leitura de um livro físico."""

    def __init__(self, livro, status, data_inicio):
        """Inicializa a leitura física com a página atual zerada."""
        super().__init__(livro, status, data_inicio)
        self.pagina_atual = 0

    @property
    def pagina_atual(self):
        """Retorna a página atual da leitura."""
        return self._pagina_atual

    @pagina_atual.setter
    def pagina_atual(self, valor):
        """Define a página atual após validar o limite do livro."""
        if not isinstance(valor, int) or not 0 <= valor <= self.livro.total_paginas:
            raise ValueError("Página inválida")
        self._pagina_atual = valor

    def atualizar_progresso(self, pagina):
        """Atualiza a página atual e verifica se a leitura foi concluída."""
        self.pagina_atual = pagina

        if pagina == self.livro.total_paginas:
            self.concluir_leitura()
        else:
            self.iniciar_leitura()

    def calcular_progresso(self):
        """Calcula o percentual de páginas lidas."""
        return (self.pagina_atual / self.livro.total_paginas) * 100

class LeituraDigital(Leitura):
    """Representa a leitura de um livro digital."""

    def __init__(self, livro, status, data_inicio):
        """Inicializa a leitura digital com progresso zerado."""
        super().__init__(livro, status, data_inicio)
        self.porcentagem = 0.0

    @property
    def porcentagem(self):
        """Retorna a porcentagem atual da leitura."""
        return self._porcentagem

    @porcentagem.setter
    def porcentagem(self, valor):
        """Define a porcentagem após validar o intervalo permitido."""
        if not isinstance(valor, (int, float)) or not 0 <= valor <= 100:
            raise ValueError("Porcentagem inválida")
        self._porcentagem = valor

    def atualizar_progresso(self, porcentagem):
        """Atualiza a porcentagem e verifica se a leitura foi concluída."""
        self.porcentagem = porcentagem

        if porcentagem == 100:
            self.concluir_leitura()
        else:
            self.iniciar_leitura()

    def calcular_progresso(self):
        """Retorna a porcentagem de progresso da leitura."""
        return self.porcentagem