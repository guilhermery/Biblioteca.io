from abc import ABC, abstractmethod
from datetime import date

from dominio.livro import Livro

class Leitura(ABC):
    """Classe abstrata que representa uma leitura de um livro."""
    def __init__(self, livro: Livro, status: str, data_inicio: date):
        self.livro = livro
        self.status = status
        self.data_inicio = data_inicio
        self.data_conclusao = None
        self._biblioteca = None

    @property
    def livro(self):
        return self._livro

    @livro.setter
    def livro(self, valor):
        if not isinstance(valor, Livro):
            raise ValueError("Livro inválido")
        
        self._livro = valor

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor):
        if valor not in ["Em andamento", "Concluída"]:
            raise ValueError("Status inválido")

        self._status = valor

    @property
    def data_inicio(self):
        return self._data_inicio

    @data_inicio.setter
    def data_inicio(self, valor):
        if not isinstance(valor, date):
            raise ValueError("Data de início inválida")

        self._data_inicio = valor

    @property
    def data_conclusao(self):
        return self._data_conclusao

    @data_conclusao.setter
    def data_conclusao(self, valor):
        if valor is not None and not isinstance(valor, date):
            raise ValueError("Data de conclusão inválida")

        self._data_conclusao = valor

    def atualizar_status(self, status):
        """Atualiza o status da leitura"""
        self.status = status

        if status == "Em andamento":
            self.data_conclusao = None

        elif status == "Concluída":
            self.data_conclusao = date.today()

    def definir_biblioteca(self, biblioteca):
        """Associa a leitura a biblioteca do usuario"""
        self._biblioteca = biblioteca

    def iniciar_leitura(self):
        """Altera o status da leitura para em andamento"""
        self.atualizar_status("Em andamento")

    def concluir_leitura(self):
        """Altera o status da leitura para concluida"""
        self.atualizar_status("Concluída")

    @abstractmethod
    def atualizar_progresso(self, valor):
        pass

    @abstractmethod
    def calcular_progresso(self):
        pass


class LeituraFisica(Leitura):
    """Representa a leitura de um livro fisico"""
    def __init__(self, livro, status, data_inicio):
        super().__init__(livro, status, data_inicio)
        self.pagina_atual = 0

    @property
    def pagina_atual(self):
        return self._pagina_atual

    @pagina_atual.setter
    def pagina_atual(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or not 0 <= valor <= self.livro.total_paginas:
            raise ValueError("O valor informado de páginas é inválido")

        self._pagina_atual = valor

    def atualizar_progresso(self, pagina):
        """Aualiza a pagina atual e verifica se a leitura foi concluida"""
        self.pagina_atual = pagina

        if pagina == self.livro.total_paginas:
            if self._biblioteca:
                self._biblioteca.concluir_leitura(self)
            else:
                self.concluir_leitura()
        else:
            self.iniciar_leitura()

    def calcular_progresso(self):
        """Calcula o percentual de paginas lidas"""
        if self.livro.total_paginas > 0:
            return (self.pagina_atual / self.livro.total_paginas) * 100

        return 0.0


class LeituraDigital(Leitura):
    """Representa a leitura de um livro digital"""
    def __init__(self, livro, status, data_inicio):
        super().__init__(livro, status, data_inicio)
        self.porcentagem = 0.0

    @property
    def porcentagem(self):
        return self._porcentagem

    @porcentagem.setter
    def porcentagem(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or not 0 <= valor <= 100:
            raise ValueError("O valor informado da porcentagem é inválido")

        self._porcentagem = valor

    def atualizar_progresso(self, porcentagem):
        """Atualiza a porcentagem e verifica se a leitura foi concluida"""
        self.porcentagem = porcentagem

        if porcentagem == 100:
            if self._biblioteca:
                self._biblioteca.concluir_leitura(self)
            else:
                self.concluir_leitura()
        else:
            self.iniciar_leitura()

    def calcular_progresso(self):
        """Retorna a porcentagem de progresso da leitura"""
        return self.porcentagem

    def calcular_pagina_atual(self):
        """Calcula a pagina correspondente a porcentagem lida"""
        if self.livro.total_paginas > 0:
            return int((self.porcentagem / 100) * self.livro.total_paginas)
        return 0