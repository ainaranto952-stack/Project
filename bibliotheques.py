class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        
    def afficher_details(self):
        print(f"Titre : {self.titre} | Auteur : {self.auteur} | Année : {self.annee}")
     
class Bibliotheque:
    def __init__(self):
        self.livres = []
        
    def ajouter_livre(self, livre):
        self.livres.append(livre)
        
    def afficher_catalogue(self):
        print("=== Catalogue de la bibliothèque ===")
        for livre in self.livres:
            livre.afficher_details()
            
livre1 = Livre("Imaintsoanala", "J.J Rabearivelo", 1935)
livre2 = Livre("Ny Tantaran'ny Andriana", "Père Callet", 1878)
livre3 = Livre("Presques-songes", "J.J Rabearivelo", 1934)



bibliotheque = Bibliotheque()
bibliotheque.ajouter_livre(livre1)
bibliotheque.ajouter_livre(livre2)
bibliotheque.ajouter_livre(livre3)

bibliotheque.afficher_catalogue()
                                   