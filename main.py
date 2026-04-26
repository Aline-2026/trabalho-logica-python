# Lista onde vamos guardar todas as peças
pecas = []

# Lista de caixas (cada caixa vai ter até 10 peças)
caixas = []

# Função para verificar se a peça está boa
def verificar_peca(peso, cor, comprimento):
    motivos = []

    if peso < 95 or peso > 105:
        motivos.append("peso fora do padrão")

    if cor.lower() not in ["azul", "verde"]:
        motivos.append("cor inválida")

    if comprimento < 10 or comprimento > 20:
        motivos.append("tamanho fora do padrão")

    if len(motivos) == 0:
        return "aprovada", []
    else:
        return "reprovada", motivos


# Função para colocar peças aprovadas nas caixas
def armazenar_em_caixas():
    global caixas

    caixas = []
    caixa_atual = []

    for p in pecas:
        if p["status"] == "aprovada":
            caixa_atual.append(p)

            if len(caixa_atual) == 10:
                caixas.append(caixa_atual)
                caixa_atual = []

    # Se sobrar peças, cria uma última caixa
    if len(caixa_atual) > 0:
        caixas.append(caixa_atual)


# Menu principal
while True:
    print("\n=== MENU ===")
    print("1 - Cadastrar nova peça")
    print("2 - Listar peças")
    print("3 - Remover peça")
    print("4 - Ver caixas")
    print("5 - Relatório final")
    print("0 - Sair")

    opcao = input("Escolha: ")

    # 1 - Cadastrar peça
    if opcao == "1":
        id_peca = input("ID da peça: ")
        peso = float(input("Peso: "))
        cor = input("Cor: ")
        comprimento = float(input("Comprimento: "))

        status, motivos = verificar_peca(peso, cor, comprimento)

        peca = {
            "id": id_peca,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento,
            "status": status,
            "motivos": motivos
        }

        pecas.append(peca)

        print(f"Peça {status}!")

    # 2 - Listar peças
    elif opcao == "2":
        for p in pecas:
            print(f"ID: {p['id']} - {p['status']}")
            if p["status"] == "reprovada":
                print(" Motivos:", ", ".join(p["motivos"]))

    # 3 - Remover peça
    elif opcao == "3":
        id_remover = input("Digite o ID da peça para remover: ")

        pecas = [p for p in pecas if p["id"] != id_remover]

        print("Peça removida (se existia).")

    # 4 - Ver caixas
    elif opcao == "4":
        armazenar_em_caixas()

        for i, caixa in enumerate(caixas):
            print(f"Caixa {i+1} com {len(caixa)} peças")

    # 5 - Relatório
    elif opcao == "5":
        aprovadas = sum(1 for p in pecas if p["status"] == "aprovada")
        reprovadas = sum(1 for p in pecas if p["status"] == "reprovada")

        print("\n=== RELATÓRIO ===")
        print("Aprovadas:", aprovadas)
        print("Reprovadas:", reprovadas)

        for p in pecas:
            if p["status"] == "reprovada":
                print(f"Peça {p['id']} reprovada por:", ", ".join(p["motivos"]))

        armazenar_em_caixas()
        print("Total de caixas usadas:", len(caixas))

    # 0 - Sair
    elif opcao == "0":
        print("Encerrando programa...")
        break

    else:
        print("Opção inválida!")