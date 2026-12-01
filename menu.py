from dataclasses import dataclass
import pygame



@dataclass
class Difficulte:
    """Représente un niveau de difficulté et son multiplicateur de vitesse."""
    nom: str
    multiplicateur_vitesse: float


class Menu:
    """Gère l'écran d'accueil et la configuration d'une partie."""

    def __init__(self, screen):
        self.screen = screen
        self.largeur, self.hauteur = screen.get_size()
        self.actif = True

        # Polices d'écriture
        self.titre_font = pygame.font.Font(None, 64)
        self.option_font = pygame.font.Font(None, 36)
        self.aide_font = pygame.font.Font(None, 24)

        # Choix ennemi
        self._liste_ennemis = [4, 6, 8, 10]
        self._index_ennemis = 1  # 6 ennemis par défaut

        #Choix difficulté
        self._liste_difficultes = [
            Difficulte("Facile", 0.75),
            Difficulte("Normal", 1.0),
            Difficulte("Difficile", 1.4),
        ]
        self._index_difficulte = 1  # Normal par défaut

        #Choix de thème
        self._liste_themes = ["Classique", "Barbie", "Soviétique"]
        self._index_theme = 0  # Classique par défaut

        # La sélection actuelle du joueur (l'index de la ligne sélectionnée)
        self._selection = 0

    @property
    def selection(self):
        return self._selection

    @selection.setter
    def selection(self, valeur):
        if not (0 <= valeur <= 2):
            raise ValueError("L'index de sélection doit être compris entre 0 et 2.")
        self._selection = valeur

    @property
    def nb_ennemis(self):
        return self._liste_ennemis[self._index_ennemis]

    @property
    def difficulte(self):
        return self._liste_difficultes[self._index_difficulte]

    @property
    def theme(self):
        return self._liste_themes[self._index_theme]

    #Vus au chapitre sur les itérateurs 
    #Python traduit automatiquement menu["theme"] en menu.__getitem__("theme"), ce qui te permet d'interroger ton objet Menu exactement comme un dictionnaire
    def __getitem__(self, cle):
        """Permet d'accéder aux paramètres choisis via menu['cle']."""
        parametres = {
            "nb_ennemis": self.nb_ennemis,
            "difficulte": self.difficulte.multiplicateur_vitesse,
            "theme": self.theme,
        }
        if cle not in parametres:
            raise KeyError(f"Paramètre inconnu : {cle}")
        return parametres[cle]


    # --- MÉTHODES INTERNES ---
    def _modifier_option(self, key_choisi):
        """Modifie la valeur de l'option sur la ligne sélectionnée."""
        if self.selection == 0:
            self._index_ennemis = (self._index_ennemis + key_choisi) % len(self._liste_ennemis)
        elif self.selection == 1:
            self._index_difficulte = (self._index_difficulte + key_choisi) % len(self._liste_difficultes)
        elif self.selection == 2:
            self._index_theme = (self._index_theme + key_choisi) % len(self._liste_themes)

    def gerer_evenement(self, event):
        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_UP:
            self.selection = (self.selection - 1) % 3
        elif event.key == pygame.K_DOWN:
            self.selection = (self.selection + 1) % 3
        elif event.key == pygame.K_LEFT: 
            self._modifier_option(-1) 
        elif event.key == pygame.K_RIGHT:
            self._modifier_option(1)
        elif event.key == pygame.K_RETURN:
            self.actif = False

    def afficher(self):
        """Dessine le menu à l'écran."""
      
        self.screen.fill((15, 15, 35))

        titre = self.titre_font.render("SPACE INVADERS", True, (255, 255, 255))
        self.screen.blit(titre, (self.largeur // 2 - titre.get_width() // 2, 80))

        lignes = [
            f"Nombre d'ennemis : {self.nb_ennemis} ",
            f"Difficulté :  {self.difficulte.nom} ",
            f"Thème : {self.theme} ",
        ]

        for i, texte in enumerate(lignes):
            couleur = (255, 220, 0) if i == self.selection else (220, 220, 220) #couleur de la ligne sélectionnée jaune, si non sélectionnée gris
            rendu = self.option_font.render(texte, True, couleur) #texte des options
            self.screen.blit(rendu, (self.largeur // 2 - rendu.get_width() // 2, 210 + i * 65)) #calcul pour centrer le texte horizontalement et espacer verticalement les options


        # Instructions de navigation
        instructions = [
            "Haut / Bas : sélectionner une option",
            "Gauche / Droite : modifier la valeur",
            "ENTRÉE : lancer la partie"
        ]

        for i, instruction in enumerate(instructions):
            rendu = self.aide_font.render(
                instruction, True, (180, 180, 180)
            )

            self.screen.blit(
                rendu,
                (self.largeur // 2 - rendu.get_width() // 2,
                460 + i * 30)
            )  
