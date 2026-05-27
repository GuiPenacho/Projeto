#import parsing
#dicioz={}
#parsing.LerFicheiro("marineatlas.csv",dicioz)
class Grafo:
    def __init__(self,dicionario:dict):
        self._dicionario=dicionario
        self.adjacencia={}
    @property
    def dicionario(self):
        return self._dicionario
    @dicionario.setter
    def dicionario(self,info:dict):
        if not isinstance(info,dict):
            print("Dicionario inválido!")
        else:
            self._dicionario=info
    
   
    def criar_grafo(self):
        for port in self.dicionario.values():
            p1= port["Porto de partida"].lower()
            p2= port["Porto de chegada"].lower()
        
            if p1 not in self.adjacencia:
                self.adjacencia[p1]=[]
            if p2 not in self.adjacencia:
                self.adjacencia[p2]=[]
            if p2 not in self.adjacencia[p1]:
                self.adjacencia[p1].append(p2)
            if p1 not in self.adjacencia[p2]:
                self.adjacencia[p2].append(p1)
            

    def vizinhaca (self, porto:str):
        porto_escolhido=porto.lower()
        return self.adjacencia.get(porto_escolhido,[])
    
    def print_vizinhaca(self,lista:list):
        for l in lista:
            print(f"->{l}")
            
    def max_nivel(self):
        maximo={}
        max_lig= max(len(lig) for lig in self.adjacencia.values()) # encotrar o maior numero de ligações entre os portos
        for v, vizinhos in self.adjacencia.items(): # ciclo para selecionar os portos com maiores ligações, no caso imprimir os portos com igual max_lig
            if len(vizinhos)>= max_lig:
                maximo[v]=f"{len(vizinhos)} ligações"
        return maximo
            

       # return max(len(v) for v in self.adjacencia)

       
#g1=Grafo(dicioz)
#g1.criar_grafo()
#g1.max_nivel()
#print(graf_port(dicio,"Rosslare"))
