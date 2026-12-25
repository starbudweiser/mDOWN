# mDOWN, guide utilisateur

Version 1.1.5 · macOS 15 ou plus (Apple Silicon) · DESKTOP MAC TOOLKIT · licence MIT

mDOWN télécharge des vidéos et des sons depuis la barre des menus. Son moteur, yt-dlp, se met à jour sans recompiler l'appli. L'interface existe en français, anglais, espagnol et italien.

## Installation

1. Téléchargez l'archive de la dernière version sur [GitHub](https://github.com/starbudweiser/mDOWN/releases) et placez mDOWN dans vos Applications.
2. Ouvrez mDOWN. Une flèche apparaît dans la barre des menus et la fenêtre s'affiche.
3. Attendez que la carte du moteur affiche « À jour ». Deno et ffmpeg sont ajoutés s'ils manquent.

Fermer la fenêtre ne quitte pas l'appli. Pour quitter, utilisez le menu de la barre des menus (⌘Q).

## La fenêtre

![Fenêtre principale de mDOWN](img/main-fr.png)

À gauche : état du moteur, plateformes, canal, bouton « Vérifier maintenant », bilan du jour, dossier d'arrivée et détection du lien copié. À droite : zone de lien, choix vidéo ou audio, qualité, format et file.

## Télécharger

- Collez un lien puis Entrée ou « Télécharger », ou glissez-le dans la fenêtre. Plusieurs liens séparés par des espaces passent ensemble.
- Menu de la barre des menus : « Télécharger le lien copié ».
- Avec la détection activée, l'adresse copiée remplit la zone vide quand vous revenez sur mDOWN.
- Vidéo : Meilleure, 2160p, 1440p, 1080p, 720p ou 480p (plafond), en MP4 ou MKV. Audio : M4A ou MP3.
- Une liste de lecture arrive dans un dossier à son nom. Un lien de vidéo qui contient aussi une liste ne prend que la vidéo.
- Chaque ligne se met en pause, reprend ou s'annule. Clic droit : « Retirer de la liste ».
- Par défaut, les fichiers vont dans Vidéos, dossier mDOWN. Le bouton « Changer » choisit un autre dossier.
- 2 téléchargements à la fois par défaut (1 à 4). La liste garde les 40 derniers terminés. Un téléchargement interrompu repart au lancement suivant.

Ne téléchargez que des contenus dont vous avez le droit de garder une copie.

## Depuis le navigateur

### Extension (Brave, Chrome, Edge, Chromium, Vivaldi)

1. Réglages, « Extension du navigateur », « Préparer ».
2. Sur la page des extensions, activez le mode développeur, cliquez « Charger l'extension non empaquetée » et choisissez « mDOWN Extension » dans Documents. Aucun code à saisir.

![Panneau de l'extension](img/popup-fr.png)

Le clic droit propose « Télécharger avec mDOWN » et « Télécharger l'audio avec mDOWN ».

### Safari et autres

Réglages, ligne du signet, « Copier », puis créez un favori avec cette adresse. Les liens `mdown://download?url=…` acceptent aussi `mode`, `quality` et `format`.

## Moteur et plateformes

Une recherche a lieu chaque jour. La nouvelle version est comparée à sa somme SHA-256, lancée, puis testée sur des vidéos de référence. Si une plateforme qui marchait ne répond plus, l'ancienne version revient. Le canal Nightly reçoit les correctifs plus tôt.

Étiquettes : « Fonctionne », « Ne répond pas », « Compte requis » (Vimeo, TikTok, X sans résultat) et « Non testé ».

Un échec est retenté au plus deux fois. Il n'y a pas de nouvel essai pour une vidéo privée, retirée, réservée aux membres ou bloquée pour droits d'auteur.

## Réglages

![Réglages de mDOWN](img/settings-fr.png)

- Téléchargements simultanés.
- Cookies du navigateur, pour les vidéos réservées à un compte. Safari demande l'accès complet au disque.
- Détection du lien copié.
- Mise à jour automatique du moteur et de l'appli. L'appli vérifie la signature et attend la fin des téléchargements.
- Session de wCLAUDE, facultative, pour tester les plateformes à compte.
- Ouvrir à l'ouverture de session.
- Dossiers autorisés pour les agents, extension et signet.

## Agents (MCP)

```bash
claude mcp add mdown -s user -- "/Applications/mDOWN.app/Contents/MacOS/mDOWN" --mcp
```

Outils : `download_media`, `get_download`, `list_downloads`, `cancel_download`, `list_allowed_folders`, `request_folder_access`, `engine_status`, `update_engine`.

Un agent écrit dans le dossier de téléchargement, dans Vidéos/mDOWN et dans les dossiers ajoutés. Tout autre dossier attend votre accord, dans le menu de la barre des menus ou les réglages. Le système, la Bibliothèque, les dossiers cachés et la racine du dossier personnel sont toujours refusés.

## Dépannage

| Symptôme | Que faire |
| --- | --- |
| Un site ne marche plus | « Vérifier maintenant », au besoin canal Nightly |
| Le moteur ne s'installe pas | Vérifier la connexion, puis « Vérifier maintenant » |
| Vidéo réservée à un compte | Choisir les cookies du navigateur |
| L'extension ne répond pas | Ouvrir mDOWN, refaire « Préparer » |

Données de l'appli : `~/Library/Application Support/mDOWN`.
