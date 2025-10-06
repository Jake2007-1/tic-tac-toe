class VueMenu:
    @staticmethod
    def afficher_menu():
        print("Voulez vous jouer une partie, entez o")
        print("Pour quitter l'application entrez q")
      
class VueJeu:
    @staticmethod
    def print_ligne_vide():
        print("\t   |   |   ")
    @staticmethod
    def printLigneSeparation() :
        print("\t---|---|---")
    @staticmethod
    def printLigneJeu(cellule):
        VueJeu.print_ligne_vide()
        print("\t " + cellule[0] + " | " + cellule[1] + " | " + cellule[2])
        VueJeu.print_ligne_vide()
    def printGrille(cellule):
        VueJeu.printLigneJeu(cellule[0:3])
        VueJeu.printLigneSeparation()
        VueJeu.printLigneJeu(cellule[3:6])
        VueJeu.printLigneSeparation()
        VueJeu.printLigneJeu(cellule[6:])
    def show(tour,joueur,cellule):
        print("Tour", tour)
        VueJeu.printGrille(cellule)
        print()
        print("Joueur", joueur, "choisissez une case")

    
              
    
class Cellule:
    def __init__(self):
        self.etat_cellule = " "
    def getEtat(self):
        return self.etat_cellule
    def setEtat(self, new_etat):
        self.etat_cellule = new_etat
class Grille:
    def __init__(self):
        self.grille = []
        for x in range(0,3):
            for y in range(0,3):
                self.grille.append(Cellule())
    def getCellule(self,i):
        return self.grille[i].getEtat()
    def setCellule(self,joueur):
        self.grille[i].setEtat(joueur)

    
    
class ControleurMenu:
    def start(self):
        VueMenu.afficher_menu()
        action = ""
        while action != 'o' and action != 'q':
            action = input("Votre choix: ")
        return action
    

class ControleurPartie:
    def __init__(self) :
        self.tour = 1
        self.joueur = "X"
        self.grille = Grille()
    def tourSuivant(self) :
        if self.joueur == "X" :
            self.joueur = "O"
        else :
            self.tour += 1
            self.joueur = "X"
            
    def __getCellulesAffichage(self):
        # On récupère les cellules
        cellules = []
        for x in range(0, 3) :
            for y in range(0, 3) :
                cellules.append(self.grille.getCellule(x*3 + y))
        return cellules
    def tourJeu(self):
         cellules = self.__getCellulesAffichage()
         VueJeu.show(self.tour,self.joueur,cellules)
         position = int(input())
         if position >= 1 and position <= 9 :
            self.grille.setCellule(position - 1, self.joueur)
            return 0 # 
         else :
            VueJeu.erreurSelection()
            input("Appuyez sur n'importe quelle touche pour continuer.")
            print()
            return -1 # 


    def start(self):
       if self.tourJeu() != -1 :
            gagnant = self.verifierGangant()
            if gagnant != Cellule.celluleNeutre() :
                VueJeu.printGrille(self.__getCellulesAffichage())
                VueJeu.showGagnant(gagnant)
                return 0 # La partie est fini
            self.tourSuivant()


   

def main():
    controler = ControleurMenu()
    choix = controler.start()
    if choix  == 'o':
        controler = ControleurPartie()
        controler.start()
        
    
main()
       

    

