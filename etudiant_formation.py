class Formation:
    def __init__(self, intitule, duree):
        self.intitule = intitule
        self.duree = duree
        
class Etudiant:
    def __init__(self, nom, age, formation):
        self.nom = nom
        self.age = age
        self.formation = formation
        
    def afficher_informations(self):
        print(f"Etudiant : {self.nom} - Formation : {self.formation.intitule}")
        
        
python_dev = Formation("Developpement Python", 6)

etudiant1 = Etudiant("Alice", 22, python_dev)
etudiant2 = Etudiant("Karim", 25, python_dev)

etudiant1.afficher_informations()
etudiant2.afficher_informations()        
             
        
               