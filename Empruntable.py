from abc import ABC, abstractmethod

class Empruntable(ABC):
    def __init__(self, estEmprunte:bool):
        self.estEmprunte = estEmprunte
    
    @abstractmethod
    def emprunter(self):
        pass

    @abstractmethod
    def rendre(self):
        pass
    