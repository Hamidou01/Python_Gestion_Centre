# Classe/catalogue.py

from .Employes import Employe
from .Clients import Client
from .Modules import Module

class Catalogue:
    """
    Gère l'ensemble des modules, employés et clients.
    """
    def __init__(self):
        self.employes = []
        self.clients = []
        self.modules = []

    # --- Fonctions d'AJOUT ---
    def ajouter_employe(self, employe):
        self.employes.append(employe)

    def ajouter_client(self, client):
        self.clients.append(client)

    def ajouter_module(self, module):
        self.modules.append(module)

    # --- Fonctions de MODIFICATION ---
    def modifier_employe(self, matricule, nouveau_nom=None, nouveau_prenom=None, nouveau_telephone=None):
        for emp in self.employes:
            if emp.matricule == matricule:
                if nouveau_nom:
                    emp.nom = nouveau_nom
                if nouveau_prenom:
                    emp.prenom = nouveau_prenom
                if nouveau_telephone:
                    emp.telephone = nouveau_telephone
                return True
        return False

    def modifier_client(self, id, nouveau_nom=None, nouveau_prenom=None, nouveau_telephone=None):
        for clt in self.clients:
            if clt.id == id:
                if nouveau_nom:
                    clt.nom = nouveau_nom
                if nouveau_prenom:
                    clt.prenom = nouveau_prenom
                if nouveau_telephone:
                    clt.telephone = nouveau_telephone
                return True
        return False

    def modifier_module(self, id, nouveau_nom=None):
        for mod in self.modules:
            if mod.id == id:
                if nouveau_nom:
                    mod.nom = nouveau_nom
                return True
        return False

    # --- Fonctions de SUPPRESSION ---
    def supprimer_employe(self, matricule):
        self.employes = [emp for emp in self.employes if emp.matricule != matricule]

    def supprimer_client(self, id):
        self.clients = [clt for clt in self.clients if clt.id != id]

    def supprimer_module(self, id):
        self.modules = [mod for mod in self.modules if mod.id != id]

    # --- Fonctions d'AFFICHAGE pour l'interface graphique ---
    def lister_employes(self):
        output = ["--- Liste des employés ---"]
        if not self.employes:
            output.append("Aucun employé enregistré.")
        else:
            for emp in self.employes:
                output.append(emp.afficher_infos())
        return "\n".join(output)

    def lister_clients(self):
        output = ["--- Liste des clients ---"]
        if not self.clients:
            output.append("Aucun client enregistré.")
        else:
            for clt in self.clients:
                output.append(clt.afficher_infos())
        return "\n".join(output)

    def lister_modules(self):
        output = ["--- Catalogue des modules ---"]
        if not self.modules:
            output.append("Aucun module enregistré.")
        else:
            for mod in self.modules:
                output.append(f"ID: {mod.id} | Nom: {mod.nom}")
        return "\n".join(output)