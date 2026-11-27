from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class fornecedor:
    nome: str
    email: str
    telefone: int
    endereco: str

quantidade_fornecedores = 2

lista_fornecedores = []

for i in range(quantidade_fornecedores):
    print(f"\nDigite os dados do fornecedor {i + 1}:")
    nome = input("Nome: ")
    email = input("E-mail: ")
    telefone = int(input("Telefone: "))
    endereco = input("Endereço: ")

    arquivo = 'dados_fornecedores.csv'
    with open(arquivo, 'a') as arquivo_fornecedores:
        arquivo_fornecedores.write(f"{nome}, {email}, {telefone}, {endereco}\n")

    lista_fornecedores.append(fornecedor(nome=nome, email=email, telefone=telefone, endereco=endereco))

print("\nExibindo os fornecedores cadastrados:")
for fornecedor in lista_fornecedores:
    print("---------------------------------")
    print(f"Nome: {fornecedor.nome}")
    print(f"E-mail: {fornecedor.email}")
    print(f"Telefone: {fornecedor.telefone}")
    print(f"Endereço: {fornecedor.endereco}")
    print("---------------------------------")