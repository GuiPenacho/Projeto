def total_rotas(dicio: dict) -> int:

    if not isinstance(dicio, dict):
        return 0

    return len(dicio)


def rota_mais_longa(dicio: dict) -> dict:

    if not dicio:
        return None

    try:
        return max(
            dicio.values(),
            key=lambda x: float(x["Comprimento"])
        )

    except (KeyError, ValueError):
        return None


def rota_mais_curta(dicio: dict) -> dict:

    if not dicio:
        return None

    try:
        return min(
            dicio.values(),
            key=lambda x: float(x["Comprimento"])
        )

    except (KeyError, ValueError):
        return None


def contar_tipo(dicio: dict) -> dict:

    nacional = 0
    internacional = 0

    for r in dicio.values():

        try:
            tipo = r["Tipo"].strip().lower()

            if tipo == "national":
                nacional += 1

            elif tipo == "international":
                internacional += 1

        except KeyError:
            print(" Rota sem tipo.")

        except AttributeError:
            print(" Tipo inválido.")

    return {
        "nacional": nacional,
        "internacional": internacional
    }


def rotas_por_pais(dicio: dict) -> dict:

    paises = {}

    for r in dicio.values():

        try:
            pais = r["Pais"].strip()

            if pais != "":
                paises[pais] = paises.get(pais, 0) + 1

        except KeyError:
            print(" País em falta.")

    return paises


def tipo_transporte(dicio: dict) -> dict:

    passageiros = 0
    carros = 0

    for r in dicio.values():

        try:
            transporte = r["Transportação"].strip().lower()

            if transporte == "passengers":
                passageiros += 1

            elif transporte == "cars":
                carros += 1

        except KeyError:
            print(" Tipo de transporte em falta.")

        except AttributeError:
            print(" Transporte inválido.")

    return {
        "passageiros": passageiros,
        "carros": carros
    }


def mostrar_estatisticas(dicio: dict):

    if not isinstance(dicio, dict):
        print("\n Estrutura inválida.\n")
        return

    if not dicio:
        print("\n Não existem dados.\n")
        return

    print("\n===== ESTATÍSTICAS =====\n")

    # Total
    total = total_rotas(dicio)
    print(f"Total de rotas: {total}")

    # Mais longa e mais curta
    longa = rota_mais_longa(dicio)
    curta = rota_mais_curta(dicio)

    if longa:
        print(
            f"Rota mais longa: "
            f"{longa['Nome']} "
            f"({float(longa['Comprimento']):.2f} mi)"
        )

    if curta:
        print(
            f"Rota mais curta: "
            f"{curta['Nome']} "
            f"({float(curta['Comprimento']):.2f} mi)"
        )

    # Tipo
    tipos = contar_tipo(dicio)

    print(f"Rotas nacionais: {tipos['nacional']}")
    print(f"Rotas internacionais: {tipos['internacional']}")

    # Países
    paises = rotas_por_pais(dicio)

    print("\nRotas por país:")

    for p, n in paises.items():
        print(f"- {p}: {n}")

    # Transporte
    transporte = tipo_transporte(dicio)

    print("\nTipo de transporte:")

    print(f"- Passageiros: {transporte['passageiros']}")
    print(f"- Carros: {transporte['carros']}")

    print("\n========================\n")