# Classe/employes.py
class Employe:
    """Modèle pour un employé avec ses informations de base."""
    def __init__(self, matricule, nom, prenom, telephone):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone

    def afficher_infos(self):
        """Méthode pour afficher les informations de l'employé."""
        return f"Employé : {self.nom} {self.prenom} | Matricule: {self.matricule} | Tél: {self.telephone}"