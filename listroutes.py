import parsing
import tools


# MENU
def menu_ordenacao():
    print("0 - Sem ordenação")
    print("1 - Nome (A → Z)")
    print("2 - Comprimento (crescente)")
    print("3 - Comprimento (decrescente)")


# VALIDAR OPÇÃO
def validar_modo():
    menu_ordenacao()

    modo = input("Escolha uma opção: ").strip()

    while modo not in ["0", "1", "2", "3"]:
        print(" Opção inválida.")
        modo = input("Escolha uma opção válida: ").strip()

    return modo


# LISTAR ROTAS
def listroutes(dicio, modo):

    # Validar tipo do dicionário
    if not isinstance(dicio, dict):
        print("\n Estrutura de dados inválida.\n")
        return

    # Validar dicionário vazio
    if not dicio:
        print("\n Não existem rotas disponíveis.\n")
        return

    lista = list(dicio.values())

    # ORDENAÇÃO
    if modo == "1":
        lista.sort(key=lambda x: x["Nome"].strip().lower())

    elif modo == "2":
        lista.sort(key=lambda x: x["Comprimento"])

    elif modo == "3":
        lista.sort(key=lambda x: x["Comprimento"], reverse=True)

    # CABEÇALHO
    print(f"\n| {'Nº':<2} | {'Nome da Rota':<28} | {'Tipo':<15} | {'Comp.(mi)':>9} | {'Porto partida':<17} | {'Porto chegada':<24} |")
    print("-" * 111)

    # LISTAGEM
    for i, r in enumerate(lista, start=1):

        try:
            nome = r["Nome"].strip()
            tipo = r["Tipo"].strip()
            comprimento = float(r["Comprimento"])
            partida = r["Porto de partida"].strip()
            chegada = r["Porto de chegada"].strip()

            # VALIDAÇÕES
            if nome == "":
                print(f" Rota {i} sem nome.")
                continue

            if tipo == "":
                print(f" Rota {i} sem tipo.")
                continue

            if partida == "" or chegada == "":
                print(f" Rota {i} com portos inválidos.")
                continue

            if partida.lower() == chegada.lower():
                print(f" Rota {i} tem portos iguais.")
                continue

            if comprimento < 0:
                print(f" Rota {i} com comprimento inválido.")
                continue

            print(
                f"| {i:<2} | "
                f"{nome:<28} | "
                f"{tipo:<15} | "
                f"{comprimento:>9.2f} | "
                f"{partida:<17} | "
                f"{chegada:<24} |"
            )

        except KeyError:
            print(f" Dados incompletos na rota {i}")

        except ValueError:
            print(f" Comprimento inválido na rota {i}")


# PESQUISA POR PORTO
def procurar_por_porto(dicio: dict, porto: str):

    # Validar tipo
    if not isinstance(dicio, dict):
        print("\n Estrutura de dados inválida.\n")
        return

    # Validar vazio
    if not dicio:
        print("\n Não existem rotas disponíveis.\n")
        return

    # Validar pesquisa
    porto = porto.strip()

    if porto == "":
        print("\n Deve introduzir um porto válido.\n")
        return

    porto = porto.lower()

    resultados = []

    for r in dicio.values():

        try:
            nome = r["Nome"].strip()
            tipo = r["Tipo"].strip()
            comprimento = float(r["Comprimento"])
            partida = r["Porto de partida"].strip()
            chegada = r["Porto de chegada"].strip()

            # VALIDAÇÕES
            if nome == "" or tipo == "":
                continue

            if partida == "" or chegada == "":
                continue

            if comprimento < 0:
                continue

            # PESQUISA
            if porto in partida.lower() or porto in chegada.lower():

                if porto in partida.lower():
                    outro = chegada
                else:
                    outro = partida

                resultados.append({
                    "Nome": nome,
                    "Outro Porto": outro,
                    "Comprimento": comprimento,
                    "Tipo": tipo
                })

        except KeyError:
            print(" Existem dados incompletos numa rota.")

        except ValueError:
            print(" Existe um comprimento inválido.")

    # SEM RESULTADOS
    if not resultados:
        print("\n Nenhuma rota encontrada para esse porto.\n")
        return

    # RESULTADOS
    print("\n=== RESULTADOS DA PESQUISA ===\n")
    print(f"{'Nº':<3} {'Rota':<30} {'Outro Porto':<25} {'Comp.(mi)':>10} {'Tipo':<15}")
    print("-" * 90)

    for i, r in enumerate(resultados, start=1):
        print(
            f"{i:<3} "
            f"{r['Nome']:<30} "
            f"{r['Outro Porto']:<25} "
            f"{r['Comprimento']:>10.2f} "
            f"{r['Tipo']:<15}"
        )