import os
from datetime import datetime

# Estruturas em memoria (simulam o banco de dados)
funcionarios = []
extrato = []
proximo_id = 1


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def cadastrar_funcionario():
    global proximo_id
    limpar_tela()
    print("=== CADASTRAR FUNCIONÁRIO ===")
    nome = input("Nome completo: ").strip()
    cargo = input("Cargo: ").strip()
    salario = float(input("Salário mensal (R$): ").replace(",", "."))

    funcionario = {
        "id": proximo_id,
        "nome": nome,
        "cargo": cargo,
        "salario": salario,
    }
    funcionarios.append(funcionario)
    proximo_id += 1

    print(f"\n[OK] Funcionário '{nome}' cadastrado com ID {funcionario['id']}!")
    input("\nPressione ENTER para voltar...")


def listar_funcionarios():
    limpar_tela()
    print("=== EQUIPE E FOLHA SALARIAL ===")

    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
    else:
        folha_total = 0
        print(f"{'ID':<4} | {'NOME':<22} | {'CARGO':<18} | {'SALÁRIO'}")
        print("-" * 65)
        for f in funcionarios:
            print(f"{f['id']:<4} | {f['nome']:<22} | {f['cargo']:<18} | {formatar_moeda(f['salario'])}")
            folha_total += f["salario"]
        print("-" * 65)
        print(f"Total de colaboradores: {len(funcionarios)}")
        print(f"Custo total da folha salarial: {formatar_moeda(folha_total)}")

    input("\nPressione ENTER para voltar...")


def remover_funcionario():
    limpar_tela()
    print("=== REMOVER FUNCIONÁRIO ===")
    id_busca = int(input("Digite o ID do funcionário para remover: "))

    encontrado = None
    for f in funcionarios:
        if f["id"] == id_busca:
            encontrado = f
            break

    if encontrado:
        funcionarios.remove(encontrado)
        print(f"\n[OK] '{encontrado['nome']}' foi removido da equipe.")
    else:
        print("\n[ERRO] ID não encontrado.")

    input("\nPressione ENTER para voltar...")


def registrar_movimentacao(tipo):
    limpar_tela()
    titulo = "ENTRADA DE RECEITA (CRÉDITO)" if tipo == "RECEITA" else "SAÍDA / DESPESA (DÉBITO)"
    print(f"=== {titulo} ===")
    descricao = input("Descrição (ex: Venda, Aluguel, Energia): ").strip()
    valor = float(input("Valor (R$): ").replace(",", "."))
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    extrato.append({
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor,
        "data": data_atual,
    })

    print(f"\n[OK] {tipo.capitalize()} de {formatar_moeda(valor)} lançada no caixa!")
    input("\nPressione ENTER para voltar...")


def ver_extrato_e_lucros():
    limpar_tela()
    print("=== EXTRATO BANCÁRIO E BALANÇO DE LUCROS ===\n")

    print("--- ÚLTIMAS MOVIMENTAÇÕES ---")
    if not extrato:
        print("Nenhuma movimentação registrada.")
    else:
        for mov in extrato[-10:]:
            sinal = "+" if mov["tipo"] == "RECEITA" else "-"
            print(f"[{mov['data']}] {sinal} {formatar_moeda(mov['valor']):<14} | {mov['descricao']}")

    total_receitas = sum(m["valor"] for m in extrato if m["tipo"] == "RECEITA")
    total_despesas = sum(m["valor"] for m in extrato if m["tipo"] == "DESPESA")
    folha_salarial = sum(f["salario"] for f in funcionarios)

    lucro_liquido = total_receitas - (total_despesas + folha_salarial)

    print("\n--- RESUMO FINANCEIRO DA EMPRESA ---")
    print(f"(+) Receita Bruta Total:     {formatar_moeda(total_receitas)}")
    print(f"(-) Despesas Operacionais:   {formatar_moeda(total_despesas)}")
    print(f"(-) Folha Salarial Mensal:   {formatar_moeda(folha_salarial)}")
    print("-" * 45)
    print(f"(=) LUCRO LÍQUIDO ATUAL:     {formatar_moeda(lucro_liquido)}")

    if lucro_liquido > 0:
        print("Status: EMPRESA NO AZUL (LUCRO)")
    elif lucro_liquido < 0:
        print("Status: EMPRESA NO VERMELHO (PREJUÍZO)")
    else:
        print("Status: CAIXA ZERADO")

    input("\nPressione ENTER para voltar...")


# Loop principal do painel
while True:
    limpar_tela()
    print("==============================================")
    print("   SISTEMA ADMINISTRATIVO & BANCO EMPRESARIAL ")
    print("==============================================")
    print("1 - Cadastrar novo funcionário")
    print("2 - Consultar equipe e folha salarial")
    print("3 - Remover funcionário (Demissão)")
    print("4 - Registrar entrada de dinheiro (Receita)")
    print("5 - Registrar saída de dinheiro (Despesa)")
    print("6 - Ver extrato de caixa e lucro líquido")
    print("0 - Sair do sistema")
    print("----------------------------------------------")

    opcao = input(">>> Comando administrativo: ").strip()

    if opcao == "1":
        cadastrar_funcionario()
    elif opcao == "2":
        listar_funcionarios()
    elif opcao == "3":
        remover_funcionario()
    elif opcao == "4":
        registrar_movimentacao("RECEITA")
    elif opcao == "5":
        registrar_movimentacao("DESPESA")
    elif opcao == "6":
        ver_extrato_e_lucros()
    elif opcao == "0":
        print("Encerrando painel administrativo...")
        break
    else:
        print("Comando inválido!")
        input("Pressione ENTER para tentar novamente...")
