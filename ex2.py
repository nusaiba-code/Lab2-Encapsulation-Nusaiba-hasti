from datetime import datetime

class CompteBancaire:
    _compteur = 1   # identifiant auto-incrémenté

    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial
        self.id = CompteBancaire._compteur
        self._operations = []

        CompteBancaire._compteur += 1
        self._enregistrer("Création du compte", solde_initial)

    def _enregistrer(self, type_op, montant):
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._operations.append(f"{date} | {type_op} : {montant}€")

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._enregistrer("Dépôt", montant)

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._enregistrer("Retrait", -montant)

    def get_solde(self):
        return self.__solde

    def relevé(self):
        print(f"--- Relevé du compte #{self.id} ---")
        for op in self._operations:
            print(op)
        print("------------------------------")


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []   # plusieurs comptes

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"\nClient : {self.nom}")
        for c in self.comptes:
            print(f"  Compte #{c.id} : {c.get_solde()} €")


#         MAIN

cli = Client("Yassir")

compte1 = CompteBancaire(300)
compte2 = CompteBancaire(1000)

cli.ajouter_compte(compte1)
cli.ajouter_compte(compte2)

compte1.deposer(200)
compte1.retirer(50)

cli.afficher()
compte1.relevé()