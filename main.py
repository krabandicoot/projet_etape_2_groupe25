import pygame
from pathlib import Path
from game import Game
from menu import Menu

def main():
    #initialisation
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Space Invader")

    chemin = Path(__file__).resolve().parent
    icon = pygame.image.load(
        str(chemin / "assets" / "ufo.png")
    )

    pygame.display.set_icon(icon)


    # timer
    clock = pygame.time.Clock()
    running = True

    #Initialisation du menu (configurer le jeu)
    menu = Menu(screen)
    while running and menu.actif:

        # Événements
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
            else:
                menu.gerer_evenement(event)
        menu.afficher()
        pygame.display.update()
        clock.tick(60)

    if running and not menu.actif:
        print("Configuration du jeu :")
        print(f"Nombre d'ennemis : {menu['nb_ennemis']}")
        print(f"Difficulté : {menu['difficulte']}")
        print(f"Thème : {menu['theme']}")

        game = Game(screen, nb_ennemis=menu["nb_ennemis"], multiplicateur=menu["difficulte"], theme=menu["theme"])
    #création du jeu
    while running and not menu.actif:
        # Événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                game.gerer_evenement(event)
        # Actualiser le jeu

        if not running:
            break    
            
        game.update()

        # Afficher le jeu
        game.afficher()

        pygame.display.update()

        # Limiter à 60 images par seconde
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
