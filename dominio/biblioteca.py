from datetime import date
from livro import Livro
from leitura import LeituraDigital, LeituraFisica

class Biblioteca:
    def __init__(self, usuario: Usuario):
        self._usuario = usuario
        self._livros = []
        self._leituras = []

    @property
    def usuario(self):
        return self._usuario

    @property
    def livros(self):
        return self._livros

    @property 
    def leituras(self):
        return self._leituras

    