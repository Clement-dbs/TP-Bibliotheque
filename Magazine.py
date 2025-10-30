from Document import Document
from Consultable import Consultable


class Magazine(Document, Consultable):
    def __init__(self, titre:str, annePublication:str, numero:int):
        super().__init__(titre, annePublication)
        self.numero = numero

    def afficherInfos(self):
        print(self)
    
    def consulter(self):
        print("Vous consultez ce magazine ! ")