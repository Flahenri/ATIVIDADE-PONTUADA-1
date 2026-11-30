from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

quantidade_clientes = 2
lista_clientes = []

def salvar_clientes_em_arquivo(clientes):
    arquivo = "dados_clientes.csv"
    with open(arquivo, "a") as arquivo_clientes:
        for cliente in clientes:
            arquivo_clientes.write(f"{cliente.nome}, {cliente.idade}, {cliente.altura}\n")
    print("Cliente salvo com sucesso no arquivo.")

def ler_dados_clientes():
    arquivo = "dados_clientes.csv"
    with open(arquivo, "r") as arquivo_clientes:
        print("\n--- Dados Salvos ---")
        print(arquivo_clientes.read())

for i in range(quantidade_clientes):
    print(f"\nCadastro do cliente {i + 1}:")
    novo_cliente = Clientes(
        nome = input("Digite o nome do cliente: "),
        idade = int(input("Digite a idade do cliente: ")),
        altura = float(input("Digite a altura do cliente: "))
    )
    lista_clientes.append(novo_cliente)

salvar_clientes_em_arquivo(lista_clientes)
ler_dados_clientes()