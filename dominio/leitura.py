from abc import ABC, abstractmethod
from datetime import date
from livro import Livro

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

    def atualizar_status(self, status):
        self.status =  status

        if status == "Em andamento":
            self.data_inicio = date.today()
            self.data_conclusao = None

        elif status == "Concluída":
            self.data_conclusao = date.today()

    def iniciar_leitura(self):
        self.atualizar_status("Em andamento")
    
    def concluir_leitura(self):
        self.atualizar_status("Concluída")

    @abstractmethod
    def atualizar_progresso(self):
        pass
    
    @abstractmethod
    def calcular_progresso(self):
        pass

class LeituraFisica(Leitura):
    def __init__(self, livro, status, data_inicio):
        super().__init__(livro, status, data_inicio)
        self.pagina_atual = 0

    @property
    def pagina_atual(self):
        return self._pagina_atual

    @pagina_atual.setter
    def pagina_atual(self, valor):
        if 0 < valor < self.livro.total_paginas:
            self._pagina_atual = valor
        print("O valor informado de páginas é inválido")

    def atualizar_progresso(self, pagina):
        if 0 < pagina <= self.livro.total_paginas:
            self.pagina_atual = pagina
            if pagina ==  self.livro.total_paginas:
                self.concluir_leitura()

    def calcular_progresso(self):
        if self.livro.total_paginas > 0:
            return (self.pagina_atual/self.livro.total_paginas)*100
        return 0

class LeituraDigital(Leitura):
    def __init__(self, livro, status, data_inicio):
        super().__init__(livro, status, data_inicio)
        self.porcentagem = 0.0

    @property
    def porcentagem(self):
        return self._porcentagem

    @porcentagem.setter
    def porcentagem(self, valor):
        if 0 <= valor <= 100:
            self._porcentagem = valor 
        else:
            print("O valor informado da porcentagem é inválido")

    def atualizar_progresso(self, porcentagem):
        if 0 <= porcentagem <= 100:
            self.porcentagem = porcentagem
            if porcentagem == 100:
                self.concluir_leitura()

    def calcular_progresso(self):
        return self.porcentagem

    def calcular_pagina_atual(self):
        if self.livro.total_paginas > 0:
            return int((self.porcentagem/100) * self.livro.total_paginas)
        return 0