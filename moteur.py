class Moteur:
    def __init__(self, marque, puissance):
        self.marque = marque
        self.puissance = puissance
        
    def demarrer(self):
        print(f"Le moteur {self.marque} de {self.puissance} ch demarre.")
    
class Voiture:
    def __init__(self, modele, moteur):
        self.modele = modele
        self.moteur = moteur
                    
    def demarrer(self):
        print(f"La voituree {self.modele} demarre...")
        self.moteur.demarrer()
        
        
moteur = Moteur("Renault", 110)
voiture = Voiture("Clio", moteur)
voiture.demarrer()        
                        