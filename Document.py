from abc import ABC, abstractmethod

class Document(ABC):
    nb_document = 0

    def __init__(self, titre:str, anneePublication:int):
        self.titre = titre
        self.anneePublication = anneePublication
        self.nb_document += 1

    @abstractmethod
    def afficherInfos(self):
        pass

    @classmethod
    def afficherNbDocument(cls):
        return cls.nb_document