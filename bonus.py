from entitées import Entité

class BonusVitesse(Entité):

    def __init__(self, image, x, y):
        super().__init__(image, x, y)

        self.speed = 3

    def deplacer(self):
        self.y += self.speed

    def collision(self, joueur):
        rect_bonus = self.image.get_rect(topleft=(self.x, self.y))

        rect_joueur = joueur.image.get_rect(topleft=(joueur.x, joueur.y) )

        return rect_bonus.colliderect(rect_joueur)

    def appliquer(self, joueur):
        joueur.activer_bonus_vitesse()

    