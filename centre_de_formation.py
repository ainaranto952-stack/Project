class Module:
    def __init__(self, titre, nombre_heures):
        self.titre = titre
        self.nombre_heures = nombre_heures
        
class Apprenant:
    def __init__(self, nom, identifiant):
        self.nom = nom
        self.identifiant = identifiant
        self.modules = []
        
    def inscrire(self, module):
        if module not in self.modules:
            self.modules.append(module)
            
    def afficher_modules(self):
        print(f"Modules suivis par {self.nom} (ID: {self.identifiant}) :")
        for m in self.modules:
            print(f" - {m.titre} ({m.nombre_heures} h)")
            
a1 = Apprenant("Rakoto", 1)
a2 = Apprenant("Rasoa", 2)

m1 = Module("Python", 40)
m2 = Module("Base de donnée", 30)
m3 = Module("Wed", 50)

a1.inscrire(m1)
a1.inscrire(m2)
a2.inscrire(m1)
a2.inscrire(m3)

for a in (a1, a2):
    a.afficher_modules()
    print()                                