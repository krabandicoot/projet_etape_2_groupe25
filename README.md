# Space Invaders

Jeu d’arcade développé en Python avec Pygame.

Le menu d'entrée permet au joueur de choisir un thème, un nombre d'ennemi et une difficulté de jeu.

Le joueur contrôle un vaisseau
et tire sur une flotte d’ennemis avant qu’ils ne descendent trop bas.
Chaque ennemi éliminé rapporte un point. Après trois éliminations, le joueur
peut effectuer un tir double.

## Installation 

### Windows

1. Installer Python 3.13.
2. Sur la page GitHub du projet, cliquer sur **Code → SSH** copiez le lien. 
3. Ouvrez le terminal et déplacez-vous dans le dossier de sélection pour le projet et cloner le projet
```powershell
git clone https://github.com/krabandicoot/projet_pri_grp_1.git

cd projet_pri_grp_1
```
4. Installer les dépendances avec la commande suivante :

   ```powershell
   py -3.13 -m pip install -r requirements.txt
   ```

- Étape optionnelle : créer son propre environnement virtuel avant : 

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### MacOS

1. Installer Python 3.13 (via [python.org](https://www.python.org/downloads/macos/) ou Homebrew avec `brew install python@3.13`).
2. Sur la page GitHub du projet, cliquer sur **Code → SSH** et copier le lien.
3. Ouvrir le terminal, se placer dans le dossier souhaité pour le projet et cloner le dépôt :
```bash
git clone git@github.com:krabandicoot/projet_pri_grp_1.git
cd projet_pri_grp_1
```
4. Installer les dépendances avec la commande suivante :
```bash
python3.13 -m pip install -r requirements.txt

```

- Étape optionnelle : créer son propre environnement virtuel avant :

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

```


## Lancer le jeu

Dans le même terminal et étant dans la racine du projet, exécutez :

### Windows

```powershell
py -3.13 main.py
```

### MacOS

```bash
python3.13 main.py
```

## Démonstration du jeu

<p align="center"><img src="assets/starting_menu.png" width="300"></p>

Lorsque le jeu est lancé, le menu de démarrage permet de choisir entre 3 options : 

- **Nombre d'ennemis :** ``[4, 6, 8, 10]``
- **Difficulté :** 

| Difficulté | Vitesse des ennemis |
| --- | --- |
| Facile | 0.75 (Ralenti)|
| Normal | 1.00 (Vitesse non modifiée)|
| Difficile | 1.4 (Accélérée)|

- **Le thème :** ``[Classique, Barbie, Soviétique]``

➡️ Une fois la touche ``Enter``, les sélections seront appliqués au jeu et une fenêtre de jeu se lancera

<p align="center"><img src="assets/game_started.png" width="300"></p>

| Action | Commande |
| --- | --- |
| Déplacer le vaisseau vers la gauche | Maintenir E |
| Déplacer le vaisseau vers la droite | Maintenir D |
| Tirer | Appuyer sur S |
| Quitter le jeu | Fermer la fenêtre |


Chaque ennemi éliminé rapporte un point. Après trois éliminations, le joueur peut effectuer un tir double.

Le but est donc d'accumulé le plus de points possible et le jeu sera considérée fini (GAME OVER) lorsque les ennenmis atteigne la ligne du vaisseau ``joueur``. 

### Bonus de vitesse

Lorsqu'un ennemi est éliminé, il possède 25 % de chances de laisser tomber un bonus représenté par un éclair.

Le joueur peut récupérer ce bonus en déplaçant son vaisseau sur sa trajectoire. Sa vitesse de déplacement passe alors de 5 à 8 pendant cinq secondes.

Le temps restant est affiché en haut à droite de l'écran. La récupération d'un nouveau bonus réinitialise sa durée sans cumuler les accélérations.

