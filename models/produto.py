class Produto:
    def __init__(self, id_produto, nome, preco, estoque):
        self.id_produto = id_produto
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def __str__(self):
        return (
            f"ID: {self.id_produto} | "
            f"Nome: {self.nome} | "
            f"Preço: R$ {self.preco:.2f} | "
            f"Estoque: {self.estoque}"
        )
