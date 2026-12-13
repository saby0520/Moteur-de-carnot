class Carnot:

    def __init__(self, Tc, Tf, Q):
        self.Tc = Tc
        self.Tf = Tf
        self.Q = Q

    def eta(self):
        return 1 - self.Tf / self.Tc

    def W(self):
        return self.eta() * self.Q

    def Qr(self):
        return self.Q - self.W()

    def afficher(self):
        print("Rendement :", round(self.eta() * 100, 2), "%")
        print("Travail produit :", round(self.W(), 2), "J")
        print("Chaleur rejetee :", round(self.Qr(), 2), "J")


m = Carnot(600, 300, 1000)

print("Moteur de Carnot")
m.afficher()
