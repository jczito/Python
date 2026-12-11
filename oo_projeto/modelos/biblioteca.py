from modelos.avaliacao import Avaliacao
from modelos.itens.itens_biblioteca import ItemBiblioteca

class Biblioteca:
    bibliotecas = []
    def __init__(self, nome):
        self.nome = nome
        self._ativo = False
        self._avaliacao = []
        self._itens = []
        Biblioteca.bibliotecas.append(self)

    def __str__(self):
        return self.nome

    @classmethod
    def listar_bibliotecas(cls):
        print(f"{'Nome da biblioteca'.ljust(25)} | {'Nota média'.ljust(25)} | {'Status'}")
        for biblioteca in Biblioteca.bibliotecas:
            print(f"{biblioteca.nome.ljust(25)} | {str(biblioteca.media_avaliacoes).ljust(25)} | {biblioteca.ativo}")
    
    def alterna_estado(self):
        self._ativo = not self._ativo

    @property
    def ativo(self):
        return "ativada" if self._ativo else "desativada"

    def receber_avaliacao(self, cliente, nota):
        avaliacao = Avaliacao(cliente, nota)
        self._avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):
        if not self._avaliacao:
            return '-'
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = round(soma / len(self._avaliacao))
        return media

    def adicionar_item(self, item):
        if isinstance(item, ItemBiblioteca):
            self._itens.append(item)

    def exibir_itens(self):
        print(f"Itens da Biiblioteca {self.nome}\n")
        for i, item in enumerate(self._itens, start=1):
            if hasattr(item, "isbn"):
                msg_livro = f"{i}. (Livro) -> Titulo: {str(item._titulo).ljust(25)} | Autor: {item._autor.ljust(25)} | Preço: {str(item._preco).ljust(25)} | ISBN {str(item.isbn).ljust(25)}\n"
                print(msg_livro)
            else:
                msg_revista = f"{i}. (Revista) -> Titulo: {str(item._titulo).ljust(25)} | Autor: {item._autor.ljust(25)} | Preço: {str(item._preco).ljust(25)} | Edição {str(item.edicao).ljust(25)}\n"
                print(msg_revista)