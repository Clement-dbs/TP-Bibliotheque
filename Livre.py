
from Document import Document
from Empruntable import Empruntable
from Consultable import Consultable
from Genre import Genre
from Exception_Perso import DocumentNonEmprunteException, DocumentDejaEmprunteException

class Livre(Document,Empruntable, Consultable):
    def __init__(self, titre:str, anneePublication:int, auteur:str, nbPages:int ,genre:Genre,estEmpruntable: bool):
       super().__init__(titre, anneePublication)
       Empruntable.__init__(self,estEmpruntable)
       self.auteur = auteur
       self.nbPages = nbPages
       self.genre = genre
    

    def afficherInfos(self):
        print(self)

    # constructeur secondaire
    @staticmethod
    def constructeur_bis(self, titre:str,auteur:str,genre:Genre):
        return Livre(titre,0,auteur,100, genre)
    
    @staticmethod
    def compteursPages(list_livres:list):
        compteur = 0
        for livre in list_livres:
            compteur += livre.nbPages
        return compteur
    #Definir les methodes abtraites de Empruntable et Consultable

    def emprunter(self):
        try: 
            if self.estEmprunte:
                raise DocumentDejaEmprunteException("Document déja emprunté !")
        except DocumentDejaEmprunteException as e:
            print(e)
        else:
            print("Vous pouvez prendre ce livre ! ")
            self.estEmprunte = True
        

    def rendre(self):
        try: 
            if not self.estEmprunte:
                raise DocumentNonEmprunteException("Vous ne pouvez pas rendre ce livre !")
        except DocumentNonEmprunteException as e:
            print(e)
        else:
            print("Vous pouvez rendre ce livre ! ")
            self.estEmprunte = False
    
    def consulter(self):
        print("Vous consultez ce livre ! ")