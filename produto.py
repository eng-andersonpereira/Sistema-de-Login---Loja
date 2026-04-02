class Produto:
    def __init__(self, id, nome, preco):
        self.id = id
        self.nome = nome
        self.preco = preco

    def mostrar(self):
        return f"{self.nome} - R$ {self.preco}"