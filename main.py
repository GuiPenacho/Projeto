import listroutes
import parsing
import graf_ports
import tools
import estatísticas

def menu():
    print("="*34)
    print("[1] Leitura e parsing do ficheiro\n")
    print("[2] Listagem de rotas\n")
    print("[3] Estatísticas básicas\n")
    print("[4] Pesquisa por Porto\n")
    print("[5] Estatísticas avançadas\n")
    print("[0] Termina o Programa\n")
    print("="*34)

def main():
    dicio = {}
    opcao = None

    while opcao != "0":
        menu()
        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                tools.limpar_ecra()
                ficheiro = input("Digite o nome do ficheiro: ")
                parsing.LerFicheiro(ficheiro, dicio)
                  

            case "2":
                tools.limpar_ecra()
                if not dicio:
                    print("Erro: ainda não carregou nenhum ficheiro!")
                else:
                    listroutes.menu_ordenacao()
                    modo = input("Escolha uma opção: ")

                    while modo not in ["0", "1", "2", "3", "4", "5"]:
                        tools.limpar_ecra()
                        print("Opção inválida! Escolha entre 0 e 5.")
                        listroutes.menu_ordenacao()
                        modo = input("Escolha uma opção: ")

                    listroutes.listroutes(dicio, modo)
            
            case "3":
                tools.limpar_ecra()
                if not dicio:
                    print("Erro: ainda não carregou nenhum ficheiro!")
                else:
                    estatísticas.mostrar_estatisticas(dicio)
            
            case "4":
                tools.limpar_ecra()
                if not dicio:
                    print("Erro: ainda não carregou nenhum ficheiro!")
                else:
                    porto = input("Digite o nome do porto (ou parte): ")
                    listroutes.procurar_por_porto(dicio, porto)

            case "5":
                tools.limpar_ecra()
                if not dicio:
                    print("Erro: ainda não carregou nenhum ficheiro!")
                else:
                    porto_user=input("Digite um porto para verificar ligações diretas: ")
                    grafo= graf_ports.Grafo(dicio)
                    grafo.criar_grafo()
                    vizinhanca= grafo.vizinhaca(porto_user)
                    grafo.print_vizinhaca(vizinhanca)
                    resposta=input("Deseja verificar os portos com maiores ligações diretas [s/n]: ")
                    tools.limpar_ecra()
                    if(resposta.lower()=="s"):
                        maximo_nivel=grafo.max_nivel()
                        for porto,lig in maximo_nivel.items():
                            print(f"O porto {porto} tem {lig}")
                    
            case "0":
                print("Programa Terminado")

            case _:
                print("Opção inválida! Digite entre 0 e 3")

        input("\nPrima ENTER para continuar...")
        tools.limpar_ecra()

if __name__ == "__main__":
    main()
#f="marineatlas.csv"
#dicio={}
#parsing.LerFicheiro(f,dicio)
#print(dicio)