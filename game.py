
import pygame
import random
import math

from pathlib import Path
from joueur import joueur
from ennemy import ennemy
from balle import balle
from bonus import BonusVitesse

ASSETS = Path(__file__).resolve().parent / "assets"

#Définir une constante pour garder une même tailles pour les élements du jeu
TAILLE_ENTITE = (64, 64)
TAILLE_BALLE = (32, 32)


class Game:
    def __init__(self, screen, nb_ennemis=6, multiplicateur=1.0, theme="Classique"):

        self.screen = screen
        self.largeur, self.hauteur = screen.get_size()
        self.multiplicateur = multiplicateur #règle de difficulté pour la vitesse des ennemis
        image_joueur, image_balle = self._charger_ressources_theme(theme)


        # joueur
        self.joueur = joueur(image_joueur)

        # ennemis
        self.ennemis = []

        for _ in range(nb_ennemis):

            val = random.randint(0, 11)

            if val < 9:
                image = self.image_ennemi_1
                speed = 4
            else:
                image = self.image_ennemi_2
                speed = 6

            x = random.randint(
                0, self.largeur - image.get_width()
            )
            y = random.randint(50, 150)

            ennemi = ennemy(image, x, y, speed, self.multiplicateur)

            self.ennemis.append(ennemi)

        # balle
        self.balle = balle(image_balle)
        self.balle2 = balle(image_balle)

        self.bonus = []
        self.probabilite_bonus = 0.25

        self.image_bonus = pygame.Surface((32, 32), pygame.SRCALPHA)


        pygame.draw.rect(
            self.image_bonus,
            (30, 120, 255),
            (0, 0, 32, 32),
            border_radius=6
        )

        pygame.draw.polygon(
            self.image_bonus,
            (255, 255, 0),
            [(18, 3), (7, 18), (15, 18),
            (12, 29), (26, 13), (18, 13)]
        )




        # Score et état de la partie
        self.score = 0
        self.game_over = False

        # polices
        self.font = pygame.font.Font(None, 32)
        self.over_font = pygame.font.Font(None, 64)

        # bruits
        self.son_tir = pygame.mixer.Sound(str(ASSETS / "laser.wav"))
        self.son_explosion = pygame.mixer.Sound(str(ASSETS / "explosion.wav"))
        

    def _charger_image(self, nom_fichier, taille, fallback=None, alpha=True):
        """Charge et redimensionne une image avec repli sécurisé (try/except)."""
        try:
            surface = pygame.image.load(str(ASSETS / nom_fichier))
            surface = surface.convert_alpha() if alpha else surface.convert()
            return pygame.transform.smoothscale(surface, taille)
        except FileNotFoundError:
            if fallback is not None:
                return fallback.copy()
            raise

    def _charger_ressources_theme(self, nom_theme):
        """Charge les sprites, l'arrière-plan et la musique selon le thème choisi."""
        # Assets classiques (servent aussi de repli si un fichier thématique manque)
        joueur_base = self._charger_image("player.png", TAILLE_ENTITE, alpha=True)
        ennemi1_base = self._charger_image("enemy.png", TAILLE_ENTITE, alpha=True)
        ennemi2_base = self._charger_image("enemy2.png", TAILLE_ENTITE, alpha=True)
        balle_base = self._charger_image("bullet.png", TAILLE_BALLE, alpha=True)
        fond_base = self._charger_image("background.png", (self.largeur, self.hauteur), alpha=False)

        suffixes = {
            "Classique": "",
            "Normal": "",
            "Barbie": "_barbie",
            "Soviétique": "_soviet",
        }
        suffixe = suffixes.get(nom_theme, "")

        image_joueur = self._charger_image(f"player{suffixe}.png", TAILLE_ENTITE, joueur_base)
        self.image_ennemi_1 = self._charger_image(f"enemy{suffixe}.png", TAILLE_ENTITE, ennemi1_base)
        self.image_ennemi_2 = self._charger_image(f"enemy2{suffixe}.png", TAILLE_ENTITE, ennemi2_base)
        image_balle = self._charger_image(f"bullet{suffixe}.png", TAILLE_BALLE, balle_base)
        self.background = self._charger_image(
            f"background{suffixe}.png", (self.largeur, self.hauteur), fond_base, alpha=False
        )

        # Musique de fond thématique
        chemin_musique = ASSETS / f"background{suffixe}.wav"
        if not chemin_musique.exists():
            chemin_musique = ASSETS / "background.wav"

        if pygame.mixer.get_init() and chemin_musique.exists():
            pygame.mixer.music.load(str(chemin_musique)) #charge la piste audio en mémoire
            pygame.mixer.music.play(-1) #indique à Pygame de jouer la musique en boucle infinie tant que la partie dure.

        return image_joueur, image_balle

    # événements
    def gerer_evenement(self, event):

        if self.game_over:
            return

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_s:
                if (self.joueur.kill["nb_morts"] % 3) == 0 and self.joueur.kill["nb_morts"] > 0:
                    tir_1 = self.balle.tirer(
                        self.joueur.x,
                        self.joueur.y
                    )
                    tir_2 = self.balle2.tirer(
                        self.joueur.x +20,
                        self.joueur.y
                    )
                    if tir_1 or tir_2:
                        self.son_tir.play()
                    self.joueur.kill["nb_morts"] = 0
                else:
                    tir_effectue = self.balle.tirer(
                        self.joueur.x,
                        self.joueur.y
                    )
                    if tir_effectue:
                        self.son_tir.play()

    # check des collisions
    def collision(self, ennemi):
        for projectile in (self.balle, self.balle2):
            if not projectile.active:
                continue
            distance = math.hypot(
                ennemi.x - projectile.x,
                ennemi.y - projectile.y
            )
            if distance < 27:
                return projectile
        return None


    def generer_bonus(self, ennemi):
        if random.random() < self.probabilite_bonus:

            bonus = BonusVitesse(self.image_bonus,ennemi.x,ennemi.y)

            self.bonus.append(bonus)


    def gerer_bonus(self):

        for bonus in self.bonus[:]:

            bonus.deplacer()

            if bonus.collision(self.joueur):
                bonus.appliquer(self.joueur)
                self.bonus.remove(bonus)

            elif bonus.y >= self.hauteur:
                self.bonus.remove(bonus)



    
    # mise à jour du jeu
    def update(self):
        if self.game_over:
            return

        
        # vérifier la durée du bonus
        self.joueur.actualiser_bonus()

        # déplacement du joueur
        touches = pygame.key.get_pressed()
        self.joueur.deplacer(touches, self.largeur)

        # déplacement des ennemis
        for ennemi in self.ennemis:

            ennemi.deplacer(self.largeur)

            # Game Over
            if ennemi.y > 440:
                self.game_over = True
                return

            # Collision entre balle et ennemi
            projectile = self.collision(ennemi)

            if projectile is not None:

                self.son_explosion.play()

                self.score += 1
                self.joueur.kill["nb_morts"] += 1

                # Réinitialiser la balle qui a touché
                projectile.reset()

                # Générer éventuellement un bonus
                self.generer_bonus(ennemi)

                # Faire réapparaître un ennemi aléatoire
                ennemi.reapparaitre(self.largeur,self.image_ennemi_1,self.image_ennemi_2)

        # déplacement du projectile
        self.balle.deplacer()
        self.balle2.deplacer()
        self.gerer_bonus()

    # affichage
    def afficher(self):

        # Fond
        self.screen.blit(self.background, (0, 0))


        if not self.game_over:

            # ennemy
            for ennemi in self.ennemis:
                ennemi.afficher(self.screen)

            # Projectile
            self.balle.afficher(self.screen)
            self.balle2.afficher(self.screen)

            for bonus in self.bonus:
                bonus.afficher(self.screen)


        # joueur
        self.joueur.afficher(self.screen)

        # score
        texte_score = self.font.render(
            "Score : " + str(self.score),
            True,
            (255, 255, 255)
        )

        self.screen.blit(texte_score, (10, 10))

        # Affichage du temps restant du bonus
        if self.joueur.fin_bonus != 0 and not self.game_over:

            temps_restant = max(0,self.joueur.fin_bonus - pygame.time.get_ticks()) / 1000

            texte_bonus = self.font.render(
                f"Vitesse + : {temps_restant:.1f}s",True,(255, 255, 0))

            self.screen.blit(texte_bonus,(self.largeur - texte_bonus.get_width() - 10, 10))
   

        # game Over
        if self.game_over:

            texte_fin = self.over_font.render(
                "GAME OVER",
                True,
                (255, 255, 255)
            )

            self.screen.blit(texte_fin, (200, 250))
