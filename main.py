from sistema_erp import SistemaERP
from models.produto import Produto
from models.cliente import Cliente
from menu import pegar_int_seguro


def main():
    erp = SistemaERP()

    # dados iniciais
    erp.adicionar_produto(Produto(1, "Caneta Azul", 2.50, 200))
    erp.adicionar_produto(Produto(2, "Caderno A4", 15.00, 75))
    erp.cadastrar_cliente(Cliente(101, "Sofia Alves", "sofia@mail.com"))
    erp.cadastrar_cliente(Cliente(102, "Lucas Rocha", "lucas@mail.com"))

    while True:
        print("\n=== MINI ERP ===")
        print("1 - Produtos")
        print("2 - Clientes")
        print("3 - Registrar Pedido")
        print("4 - Relatórios")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            erp.listar_produtos()

        elif opcao == "2":
            erp.listar_clientes()

        elif opcao == "3":
            id_cliente = pegar_int_seguro("ID do Cliente: ")
            itens = []

            while True:
                id_prod = pegar_int_seguro("ID Produto (0 para sair): ")
                if id_prod == 0:
                    break
                qtd = pegar_int_seguro("Quantidade: ")
                itens.append((id_prod, qtd))

            if itens:
                erp.registrar_pedido(id_cliente, itens)

        elif opcao == "4":
            erp.listar_pedidos()
            erp.consultar_faturamento_total()

        elif opcao == "0":
            print("Encerrando sistema.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
