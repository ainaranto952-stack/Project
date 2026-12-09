class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix
        
class Commande:
    def __init__(self, produit, quantite):
        self.produit = produit
        self.quantite = quantite
        
    def calculer_total(self):
        return self.produit.prix * self.quantite
    
    def afficher_commande(self):
        print(f"Produit : {self.produit.nom}")
        print(f"Quantité : {self.quantite}")
        print(f"Montant total : {self.calculer_total()} Ar")
        
        
produit1 = Produit("Clavier", 25.50)

commande1 = Commande(produit1, 4)

print("Total calculé :", commande1.calculer_total())
commande1.afficher_commande()


                    