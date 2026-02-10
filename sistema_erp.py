from models.produto import Produto
from models.cliente import Cliente


class SistemaERP:
    def __init__(self):
        self.produtos = {}
        self.clientes = {}
        self.pedidos = []

    # ---------- PRODUTOS ----------

    def adicionar_produto(self, produto: Produto):
        if produto.id_produto in self.produtos:
            print(f"Produto com ID {produto.id_produto} já existe.")
            return
        self.produtos[produto.id_produto] = produto
        print(f'Produto "{produto.nome}" adicionado com sucesso.')

    def listar_produtos(self):
        print("\n=== PRODUTOS EM ESTOQUE ===")
        if not self.produtos:
            print("Nenhum produto cadastrado.")
            return
        for produto in self.produtos.values():
            print(produto)

    # ---------- CLIENTES ----------

    def cadastrar_cliente(self, cliente: Cliente):
        if cliente.id_cliente in self.clientes:
            print(f"Cliente com ID {cliente.id_cliente} já existe.")
            return
        self.clientes[cliente.id_cliente] = cliente
        print(f'Cliente "{cliente.nome}" cadastrado com sucesso.')

    def listar_clientes(self):
        print("\n=== CLIENTES CADASTRADOS ===")
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
            return
        for cliente in self.clientes.values():
            print(cliente)

    def deletar_cliente(self, id_cliente):
        if id_cliente not in self.clientes:
            print("Cliente não encontrado.")
            return

        for pedido in self.pedidos:
            if pedido["cliente_id"] == id_cliente:
                print("BLOQUEIO: Cliente possui pedidos registrados.")
                return

        nome = self.clientes[id_cliente].nome
        del self.clientes[id_cliente]
        print(f'Cliente "{nome}" removido com sucesso.')

    # ---------- PEDIDOS ----------

    def registrar_pedido(self, id_cliente, itens_pedido):
        if id_cliente not in self.clientes:
            print("Cliente não cadastrado.")
            return

        pedido = {"cliente_id": id_cliente, "itens": [], "valor_total": 0.0}
        total = 0.0

        for id_produto, qtd in itens_pedido:
            if id_produto not in self.produtos:
                print(f"Produto ID {id_produto} não encontrado.")
                return

            produto = self.produtos[id_produto]
            if produto.estoque < qtd:
                print(f"Estoque insuficiente para {produto.nome}.")
                return

            subtotal = produto.preco * qtd
            total += subtotal

            pedido["itens"].append({
                "produto_id": id_produto,
                "nome": produto.nome,
                "quantidade": qtd,
                "subtotal": subtotal
            })

        for item in pedido["itens"]:
            self.produtos[item["produto_id"]].estoque -= item["quantidade"]

        pedido["valor_total"] = total
        self.pedidos.append(pedido)

        print("\nPedido registrado com sucesso!")
        print(f"Valor total: R$ {total:.2f}")

    # ---------- RELATÓRIOS ----------

    def listar_pedidos(self):
        print("\n=== HISTÓRICO DE PEDIDOS ===")
        if not self.pedidos:
            print("Nenhum pedido registrado.")
            return

        for i, pedido in enumerate(self.pedidos, start=1):
            cliente_id = pedido["cliente_id"]
            nome = (
                self.clientes[cliente_id].nome
                if cliente_id in self.clientes
                else f"Cliente removido (ID {cliente_id})"
            )
            print(f"\nPedido #{i} - Cliente: {nome}")
            print(f"Valor total: R$ {pedido['valor_total']:.2f}")

            for item in pedido["itens"]:
                print(
                    f" - {item['quantidade']}x {item['nome']} "
                    f"(R$ {item['subtotal']:.2f})"
                )

    def consultar_faturamento_total(self):
        total = sum(p["valor_total"] for p in self.pedidos)
        print(f"\nFaturamento total: R$ {total:.2f}")
