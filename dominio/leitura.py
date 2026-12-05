from abc import ABC, abstractmethod
from datetime import date

class Leitura(ABC):
    def __init__(self, livro: Livro, status: str, data_inicio: date):
        self.livro = livro
        self.status = status
        self.data_inicio = data_inicio
        self.data_conclusao = None

    @property
    def livro(self):
        return self._livro

    @livro.setter
    def livro(self, valor):
        if not valor:
            print("O livro não deve estar vazio")
        else:
            self._livro = valor

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor):
        if valor.strip() == "":
            print("O status não deve estar vazio")
        else:
            self._status = valor

    @property
    def data_inicio(self):
        return self._data_inicio

    @data_inicio.setter
    def data_inicio(self, valor):
        if not valor:
            print("A data de início não deve estar vazio")
        else:
            self._data_inicio = valor
    
    @property
    def data_conclusao(self):
        return self._data_conclusao

    @abstractmethod
    def atualizar_progresso(self):
        pass
    
    @abstractmethod
    def calcular_progresso(self):
        pass