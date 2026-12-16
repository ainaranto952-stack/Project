class Module:
    def __init__(self, titre, duree):
        self.titre = titre
        self.duree = duree
        
class Formation:
    def __init__(self, intitule):
        self.intitule = intitule
        self.modules = []
        
    def ajouter_module(self, module):
        self.modules.append(module)    
        
class Apprenant:
    def __init__(self, nom):
        self.nom = nom
        self.formations = []
        
    def s_inscrire(self, formation):
        if formation in self.formations:
            print(f"{self.nom} est déja inscrit a {formation.intitule}.")
        else:
            self.formations.append(formation)
    
    def afficher_parcours(self):
        print(f"\nParcours de {self.nom} :")
        if not self.formations:
            print(" Aucune formatio.")
        for formation in self.formations:
            print(f" Formatio : {formation.intitule}")
            for module in formation.modules:
                print(f"  - {module.titre} ({module.duree} h)")
                

python = Formation("Développement Python")
python.ajouter_module(Module("Bases du langage", 10))
python.ajouter_module(Module("Programmation oriontée objet", 12))
python.ajouter_module(Module("Gestion des fichiers", 6))

web = Formation("Développement Web")
web.ajouter_module(Module("HTML et CSS", 8))
web.ajouter_module(Module("JavaScript", 15))

aina = Apprenant("Aina")
olive = Apprenant("Olive")

aina.s_inscrire(python)
aina.s_inscrire(web)
olive.s_inscrire(web)

for apprenant in [aina, olive]:
    apprenant.afficher_parcours
                       
                                    