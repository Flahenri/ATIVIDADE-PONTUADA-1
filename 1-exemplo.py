from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

QUANTIDADE_CLIENTES = 2

lista_clientes = []
for i in range(QUANTIDADE_CLIENTES):
    novo_cliente = Clientes(
        nome = input("Digite o nome do cliente: "),
        idade = int(input("Digite a idade do cliente: ")),
        altura = float(input("Digite a altura do cliente: "))
    )
    lista_clientes.append(novo_cliente)
    
    # Salvando em um arquivo.
    arquivo = 'dados_clientes.csv'
    with open(arquivo, 'a' ) as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f"{cliente.nome}, {cliente.idade}, {cliente.altura}\n")

print("Cliente salvo com sucesso!")