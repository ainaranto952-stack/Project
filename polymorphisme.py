import math


class Forme:
    def calculer_surface(self):
        return 0 
    

class Rectangle(Forme):
    def __init__(self, longueur, largeur):
        self.longueur = longueur 
        self.largeur = largeur 
    
    def calculer_surface(self):
        return self.longueur * self.largeur
    
class Carre(Forme):
    def __init__(self, cote):
        self.cote = cote
        
    def calculer_surface(self):
        return self.cote ** 2
    
    
class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon
        
    def calculer_surface(self):
        return round(math.pi * (self.rayon ** 2), 2)
    
    

rectangle = Rectangle(5, 4)
carre = Carre(5)
cercle = Cercle(3)


formes = [rectangle, carre, cercle]

for forme in formes:
    nom = "Carre" if isinstance(forme, Carre) else type(forme).__name__
    print(f"{nom} : surface = {forme.calculer_surface()}")