import pygame
from entitées import Entité


class joueur(Entité):
    def __init__(self, image):
        super().__init__(image, 370, 480)

        self.speed_normal = 5
        self.speed = self.speed_normal
        self.kill = {"nb_morts": 0}

        # Gestion du bonus de vitesse
        self.speed_bonus = 8
        self.duree_bonus = 5000  # ms
        self.fin_bonus = 0

    
    def activer_bonus_vitesse(self):
        
        self.speed = self.speed_bonus
        self.fin_bonus = pygame.time.get_ticks() + self.duree_bonus


    def actualiser_bonus(self):

        if self.fin_bonus != 0:
            if pygame.time.get_ticks() >= self.fin_bonus:
                self.speed = self.speed_normal
                self.fin_bonus = 0


    def deplacer(self, touches, largeur):

        if touches[pygame.K_e]:
            self.x -= self.speed

        if touches[pygame.K_d]:
            self.x += self.speed

        # empêchee le joueur de sortir de l'écran
        limite = largeur - self.image.get_width()
        self.x = max(0, min(self.x, limite))
