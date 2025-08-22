# Classe/clients.py
class Client:
    """Modèle pour un client."""
    def __init__(self, id, nom, prenom, telephone):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone

    def afficher_infos(self):
        """Méthode pour afficher les informations du client."""
        return f"Client : {self.nom} {self.prenom} | ID: {self.id} | Tél: {self.telephone}"