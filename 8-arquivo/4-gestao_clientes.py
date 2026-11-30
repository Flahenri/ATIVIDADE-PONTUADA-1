from dataclasses import dataclass
import os
import csv

ARQUIVO = "gestao_clientes.csv"

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def salvar_cliente():
    print("=== CADASTRAR CLIENTE ===")
    cliente = Cliente(
        nome=input("Digite o nome do cliente: ").strip(),
        email=input("Digite o e-mail do cliente: ").strip(),
        telefone=input("Digite o telefone do cliente: ").strip()
    )
    
    escrever_cabecalho = not os.path.exists(ARQUIVO) or os.path.getsize(ARQUIVO) == 0
    
    with open(ARQUIVO, mode="a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        if escrever_cabecalho:
            escritor.writerow(["Nome", "E-mail", "Telefone"])
        escritor.writerow([cliente.nome, cliente.email, cliente.telefone])
        
    print("\nCliente cadastrado com sucesso!")

def mostrar_todos_clientes():
    print("=== TODOS OS CLIENTES ===")
    if not os.path.exists(ARQUIVO):
        print("Nenhum cliente cadastrado ainda.")
        return

    with open(ARQUIVO, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        next(leitor, None)
        encontrou = False
        for linha in leitor:
            if len(linha) >= 3:
                encontrou = True
                print(f"Nome: {linha[0]} | E-mail: {linha[1]} | Telefone: {linha[2]}")
                
        if not encontrou:
            print("Nenhum cliente cadastrado ainda.")

def main():
    limpar_tela()
    while True:
        print('''
=== GESTÃO DE CLIENTES ===
1 - Cadastrar Cliente
2 - Exibir Todos os Clientes
3 - Sair
''')
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            opcao = 0
            
        print()
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                print("Saindo do programa...")
                break
            case _:
                print("Opção inválida! Tente novamente.")
                
        input("\nPressione ENTER para continuar...")
        limpar_tela()

if __name__ == "__main__":
    main()