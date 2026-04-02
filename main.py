from banco import clientes, produtos
from pedido import Pedido

def fazer_login():
    email = input("Email: ")
    senha = input("Senha: ")

    for cliente in clientes:
        if cliente.login(email, senha):
            print(f"Bem-vindo, {cliente.nome}!")
            return cliente

    print("Login inválido!")
    return None


def mostrar_produtos():
    print("\nProdutos disponíveis:")
    for p in produtos:
        print(f"{p.id} - {p.mostrar()}")


def sistema():
    cliente = fazer_login()

    if not cliente:
        return

    pedido = Pedido(cliente)

    while True:
        mostrar_produtos()
        escolha = input("Digite o ID do produto (ou sair): ")

        if escolha.lower() == "sair":
            break

        for p in produtos:
            if str(p.id) == escolha:
                pedido.adicionar_produto(p)
                print("Produto adicionado!")

    print(f"\nTotal da compra: R$ {pedido.total()}")


if __name__ == "__main__":
    sistema()