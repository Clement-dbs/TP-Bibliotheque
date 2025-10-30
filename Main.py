from Livre import Livre
from Magazine import Magazine
from Genre import Genre


livre1 = Livre("The Witcher", 1993,"Andrzej Sapkowski" , 320, Genre.FANTASY, False)
magazine = Magazine("Canard PC", 2023, 430)
livre2 = Livre("Harry Potter", 0000, "J.K. Rowling", 100 , Genre.FANTASTIQUE, False)

list_livres = [livre1,livre2]

print(f"Consultation du magazine {magazine.titre}")
magazine.consulter()

print(f"Tentative d'emprunt du livre {livre1.titre}..")
livre1.emprunter()
print("----------------------------")
print(f"Tentative d'emprunt du livre {livre1.titre} à nouveau..")
livre1.emprunter()

print("----------------------------")
print(f"Tentative de rendre le livre {livre2.titre} sans l'avoir emprunté..")
livre2.rendre()

print("----------------------------")
print(f"Tentative de rendre le livre {livre1.titre} sans l'avoir emprunté..")
livre1.rendre()


print(f"Nombre de page cumulé dans ma liste de livre : {Livre.compteursPages(list_livres)}")