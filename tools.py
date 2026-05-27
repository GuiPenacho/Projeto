import os


def partirRota(parti):
    rotan= parti.split('-',1) # separa a string rota, considerando apenas o primeiro hífen
    rotap=''
    rotac=''
    
    if len(rotan)>1: # validação de dados para caso a variavel rotan esteja vazia
        rotap=rotan[0].strip()
        rotac=rotan[1].strip() #uso de strip para retirar os espaços das strings, evitando falha na procura
       
    else:
        rotap='None'
        rotac='None'
         #condição para caso a rota esteja vazia
    return rotap,rotac
#r,t=partirRota(" Dublin-Torta-Agora ")

#print(r)
#print(t)



def limpar_ecra():
    # 'nt' é o nome interno para o sistema Windows
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')