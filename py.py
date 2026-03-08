class CompteBancaire:
    def __init__(self, titulaire, solde, devise="MAD"):
        self.titulaire = titulaire
        self.solde = solde
        self.devise = devise

    """afficher de l'argent """
    def afficher(self):
        print(f"Titulaire : {self.titulaire} | Solde : {self.solde} {self.devise}")

    """deposer de l'argent """
    def deposer(self, montant):
        
            self.solde = self.solde + montant
            print(f"Dépôt de {montant} {self.devise} effectué")

    """retirer de l'argent """
    def retirer(self, montant):
        if montant > 0:
            if montant <= self.solde:
                self.solde = self.solde - montant
                print(f"Retrait de {montant} {self.devise} effectué")
            else:
                print("Solde insuffisant")
        else:
            print("Le montant doit être positif")
    """transférer de l'argent """
    def transferer(self,autre_compte, montant):
        if montant > 0 and montant <= self.solde:
            self.sold = self.solde - montant
            autre_compte = self.solde + montant
            print(f"Mr/Mme.{self.titulaire} votre transfer effectué {montant} {self.devise} | Votre solde maintenant {self.sold}")
        else:
            print(f"votre solde {self.solde}{self.devise} c'est insuffisant")
    def __del__(self):
        print(f"Compte fermé : {self.titulaire}")

compte1 = CompteBancaire("Ahmed", 1000)
compte2 = CompteBancaire("Fatima", 500)
"""En va voir l'affichage de le compte 1"""
compte1.afficher()
compte1.deposer(1500)
compte1.retirer(200)

"""en va voir l'affichage de le compte 2"""
compte2.afficher()
compte2.deposer(100)
compte2.retirer(100)
"""transférer de l'argent sur le compte 2"""
compte2.transferer(compte1,500)



