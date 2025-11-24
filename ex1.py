from datetime import datetime

class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire
        self.__solde = solde_initial
        self._operations = []
        self._enregistrer_operation("Création du compte", solde_initial)

    def _enregistrer_operation(self, type_op, montant):
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._operations.append(f"{date} | {type_op} : {montant}€")

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._enregistrer_operation("Dépôt", montant)
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._enregistrer_operation("Retrait", -montant)
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    @property
    def operations(self):
        return self._operations

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


# -------------------------
#     COMPTE EPARGNE
# -------------------------

class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux=0.02):
        super().__init__(titulaire, solde_initial)
        self.taux = taux

    def calculer_interet(self):
        interet = self.solde * self.taux
        # accès au solde privé via name mangling
        self._CompteBancaire__solde += interet
        self._enregistrer_operation("Intérêts ajoutés", interet)
        return interet


# ===========================================
#               CODE DE TEST
# ===========================================

if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)
    print(compte)

    print("Historique :")
    for op in compte.operations:
        print(" -", op)

    # Compte épargne
    ce = CompteEpargne("Sara", 5000, 0.05)
    ce.calculer_interet()
    print(ce)