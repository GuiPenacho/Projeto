import csv
import tools
#import pickle


def LerFicheiro(ficheiro,dicionario):
    try:
       with open(ficheiro,"r") as file:
            # , open("rotase.txt", 'wb') as new_file ): #abre o ficheiro
    
        text= csv.DictReader(file) #uso da função DictReader para obter a informação atraves dos nomes dos campos
 
        # campos=['WKT','route','ferryUse','countryCode','routeType','ferryLenght']
       
        for i,line in enumerate(text,start=1): #percorre cada linha do ficheiro inteiro
        #Uso do .split() para dividir a string rota pelo hífen, de forma a obter a rota de partida e chegada
            try:
                rotaO=line['route']
                rotap,rotac=tools.partirRota(rotaO)
                coordenadas= line['WKT'].replace("LINESTRING (", "").replace(")","")# uso do .replace() para remover strings indejadas no inicio e no fim
                lista_coordenadas=[]
                for par in coordenadas.split(","): # separação das cordenadas que se encotram entre vírgulas
                    lon,lat= par.split() # separação das coordenadas para obter a longitude e a latitude
                    lista_coordenadas.append((float(lon),float(lat)))
                ferryUse=line['ferryUse'].split("/")[-1] #extração do string cars/passagers de uma string

                folha={
                    "Nome":line['route'],
                    "Coordenadas":lista_coordenadas,
                    "Tipo":line['routeType'],
                    "Comprimento": float(line['ferryLength']),
                    "Porto de partida": rotap,
                    "Porto de chegada": rotac,
                    "Transportação": ferryUse,
                    "Pais":line['countryCode']

                }
                #pickle.dump(folha, new_file)
                dicionario[i]=folha # dicionario com todas as rotas e os seus atributos
            except:
                continue
        #print (dicionario)
    except FileNotFoundError as e:
        print(f"Ficheiro {e.filename} não encontrado")
  
#dicio={}
#LerFicheiro("marineatlas.csv",dicio)

