# Script de Capture Automatique de Photos

[English Version](README.FR.md)

Un script Python qui capture automatiquement les captures d'écran à des intervalles personnalisables avec un affichage de compte à rebours flottant.

## Caractéristiques

- **Capture Automatique de Screenshots**: Prend des captures d'écran à intervalles réguliers en utilisant `Ctrl+Shift+S`
- **Affichage Flottant du Compte à Rebours**: Affiche un compte à rebours en temps réel sur l'écran avant chaque capture
- **Intervalle Personnalisable**: Ajustez l'intervalle de capture de 1 à 5 secondes pendant l'exécution
- **Contrôle au Clavier**: Système de contrôle facile basé sur les touches de raccourci
- **Contrôles Réactifs**: Appuyer sur F9 pendant le compte à rebours met immédiatement en pause/reprend

## Exigences

- Python 3.6 ou supérieur
- Système d'exploitation Windows (utilise le raccourci de capture d'écran Windows)

## Installation

### 1. Installer Python
Téléchargez et installez Python à partir de [python.org](https://www.python.org/). Assurez-vous de cocher "Ajouter Python au PATH" lors de l'installation.

### 2. Installer les Dépendances Requises

Ouvrez PowerShell ou l'Invite de Commandes et exécutez :

```powershell
pip install pyautogui keyboard
```

Si vous rencontrez des problèmes de permission, essayez :

```powershell
pip install --user pyautogui keyboard
```

Sinon, si vous utilisez pip3 :

```powershell
pip3 install pyautogui keyboard
```

## Utilisation

### Démarrer le Script

Naviguez vers le répertoire du script et exécutez :

```powershell
python capture.py
```

### Contrôles au Clavier

| Touche | Action |
|--------|--------|
| **F9** | Démarrer/Mettre en pause la capture de screenshots |
| **← (Flèche Gauche)** | Réduire l'intervalle (minimum 1 seconde) |
| **→ (Flèche Droite)** | Augmenter l'intervalle (maximum 5 secondes) |
| **Ctrl+C** | Arrêter complètement le script |

### Comment Cela Fonctionne

1. Appuyez sur **F9** pour démarrer la capture automatique
2. Un compte à rebours vert s'affiche à l'écran (en commençant par l'intervalle actuel)
3. Lorsque le compte à rebours atteint 0, "SAVE" s'affiche et la capture d'écran est déclenchée
4. Appuyez à nouveau sur **F9** pour faire une pause, ou ajustez le timing avec les flèches
5. Appuyez sur **Ctrl+C** dans le terminal pour quitter

## Dépannage

### "ModuleNotFoundError: No module named 'pyautogui'"
- Exécutez : `pip install pyautogui`

### "ModuleNotFoundError: No module named 'keyboard'"
- Exécutez : `pip install keyboard`

### Les captures d'écran ne se font pas
- Assurez-vous que votre outil de capture d'écran est défini sur `Ctrl+Shift+S`
- Essayez d'appuyer manuellement sur `Ctrl+Shift+S` pour vérifier le raccourci de votre système
- Certaines applications peuvent intercepter le raccourci

### "No module named 'tkinter'"
- Installez tkinter : `pip install tk` ou `python -m pip install tk`

## Licence

Libre d'utilisation et de modification.
