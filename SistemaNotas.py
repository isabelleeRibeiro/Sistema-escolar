turma = []

# while para que o menu seja repetido
while True:
    # Menu do sistema
    entrada = input("Olá! Estas são as opções do nosso sistema:\n(Digite um número para a opção desejada.)\n 1.Adicionar Aluno.\n 2.Registrar Notas.\n 3.Calcular Média e Status/Estatísticas.\n 4.Adicionar Faltas.\n 5.Remover aluno.\n 6.Análise geral da turma\n 7.Sair do sistema.")

    if entrada == "1":
        aluno = {}
        aluno['nome'] = input("Digite o nome do aluno: ")
        aluno["notas"] = []  # lista vazia pra guardar notas depois
        turma.append(aluno)  # adiciona o aluno na turma
        print("Aluno adicionado com sucesso!")

    elif entrada == "2":
        pesquisa = input(
            "Qual o nome do aluno que você deseja adicionar a nota?")
        # procura o nome digitado entre os alunos da lista turma
        for aluno in turma:
            # analisa se é igual á algum da lista
            if pesquisa == aluno["nome"]:
                nota = float(input("Digite a nota: "))
                # analisa se a nota é válida
                if 0 <= nota <= 10:
                    aluno["notas"].append(nota)  # adiciona a nota
                    print("Nota adicionada com sucesso!")
                else:
                    print("Nota inválida.")
                # Processo pra que o usuário possa digitar mais notas
                continuar = "s"
                while continuar == "s":
                    continuar = input("Deseja adicionar outra nota? (s/n): ")
                    if continuar == "s":
                        nova_nota = float(input("Digite a nova nota."))
                        aluno["notas"].append(nova_nota)
                    elif continuar == "n":
                        print("OK!")
                    else:
                        print("Opção não reconhecida, retornaremos ao Menu.")

                break
        else:
            print("Aluno não encontrado!")

    elif entrada == "3":
        pesquisa2 = input("Qual o nome do aluno que será calculada a média?")
        # procura o nome do aluno
        for aluno in turma:
            # analisa se o aluno está na lista
            if pesquisa2 == aluno["nome"]:
                # analisa se há alguma nota
                if len(aluno["notas"]) > 0:
                    # sum soma as notas e o len divide pela quantidade
                    media = sum(aluno["notas"]) / len(aluno["notas"])
                    print("Média do aluno: %.2f" % media)
                    status = input("Deseja ver o Status e estatísticas? (s/n)")
                    if status == "s":
                        # primeiro verifica se o aluno tem mais de 10 faltas
                        if "faltas" in aluno and aluno["faltas"] > 10:
                            print("- Aluno reprovado automaticamente por faltas.")
                        else:
                            if 9 <= media < 10.1:
                                print("- A (Excelente)\n- Aprovado/a")
                            elif 7 <= media < 9:
                                print("- B (Bom)\n- Aprovado/a")
                            elif 5 <= media < 7:
                                print("- C (Regular)\n- Recuperação")
                            elif media < 5:
                                print("- D (Insuficiente):\n- Reprovado/a")
                    elif status == "n":
                        print("OK!")
                    else:
                        print("Opção não reconhecida, retornaremos ao Menu.")
                else:
                    print("Não há nenhuma nota para calcular média.")
                break
        else:
            print("Aluno não encontrado!")

    elif entrada == "4":
        pesquisa = input("Qual o nome do aluno que você quer registrar falta?")
        # procura o nome digitado entre os alunos da lista turma
        for aluno in turma:
            # analisa se é igual á algum da lista
            if pesquisa == aluno["nome"]:
                # analisa se a categoria faltas existe no aluno escolhido e cria
                if "faltas" not in aluno:
                    aluno["faltas"] = 0
                faltas = int(input("Digite a quantidade de faltas."))
                if faltas >= 0:
                    aluno["faltas"] += faltas
                else:
                    print("Quantidade de faltas não reconhecida")
                situacao = input("Quer ver a situação atual do aluno/a?(s/n)")
                if situacao == "s":
                    if aluno["faltas"] > 10:
                        print("- Faltas:", aluno["faltas"],
                              "\n- Aluno reprovado por faltas.")
                    elif 0 < aluno["faltas"] <= 10:
                        print("- Faltas:",
                              aluno["faltas"], "\n-Aluno estável.")
                elif situacao == "n":
                    print("OK!")
                else:
                    print("Opção não reconhecida, retornaremos ao Menu.")
                break
        else:
            print("Aluno não encontrado!")
    elif entrada == "5":
        pesquisa = input("Qual o nome do aluno que você deseja remover?")
        # procura o nome digitado entre os alunos da lista turma
        for aluno in turma:
            # analisa se é igual á algum da lista
            if pesquisa == aluno["nome"]:
                confirmar = input("Tem certeza que deseja remover? (s/n)")
                if confirmar == "s":
                    turma.remove(aluno)
                    print("Aluno removido com sucesso")
                elif confirmar == "n":
                    print("Remoção cancelada.")
                else:
                    print("Opção não reconhecida, retornaremos ao Menu.")
                break
        else:
            print("Aluno não encontrado!")
    elif entrada == "6":
        todas_notas = []
        for aluno in turma:
            if "faltas" not in aluno:
                aluno["faltas"] = 0
            # adiciona todas as notas do aluno
            todas_notas.extend(aluno["notas"])
        if todas_notas:  # checa se existe pelo menos uma nota
            print("Maior nota da turma:", max(todas_notas))
            print("Menor nota da turma:", min(todas_notas))
        else:
            print("Nenhuma nota registrada na turma ainda.")

        # Preenche as variáveis com o primeiro aluno da lista
        mais_faltas = turma[0]["faltas"]
        menos_faltas = turma[0]["faltas"]
        aluno_mais_faltas = turma[0]["nome"]
        aluno_menos_faltas = turma[0]["nome"]
        # Percorre todos os alunos, exceto o primeiro
        for aluno in turma[1:]:
            # Compara a nota do aluno atual com o aluno anterior
            if aluno["faltas"] > mais_faltas:
                # Preenche as variáveis caso o aluno atual tenha mais faltas que o anterior
                mais_faltas = aluno["faltas"]
                aluno_mais_faltas = aluno["nome"]
            # Compara a nota do aluno atual com o aluno anterior
            if aluno["faltas"] < menos_faltas:
                # Preenche as variáveis caso o aluno atual tenha menos faltas que o anterior
                menos_faltas = aluno["faltas"]
                aluno_menos_faltas = aluno["nome"]

        print("Aluno com mais faltas:", aluno_mais_faltas, "-", mais_faltas)
        print("Aluno com menos faltas:", aluno_menos_faltas, "-", menos_faltas)

    elif entrada == "7":
        confirmar = input("Tem certeza que deseja sair do sistema? (s/n)")
        if confirmar == "s":
            print("Saindo do sistema...")
            break
        if confirmar == "n":
            print("Saída cancelada.")
        else:
            print("Opção não reconhecida, retornaremos ao Menu.")
    else:
        print("ERRO! opção não encontrada, digite novamente.")
