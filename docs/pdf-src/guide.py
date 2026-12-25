"""mDOWN, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("La fenêtre, l'extension du navigateur, le moteur, les réglages et le pilotage par un agent.",
         "The window, the browser extension, the engine, the settings and control by an agent."))
d.toc(art="toc-guide.jpg")

# 1
d.opener("1", ("Télécharger", "Downloading"),
         ("Installer mDOWN, donner un premier lien et suivre la file.",
          "Install mDOWN, give it a first link and follow the queue."),
         "download.jpg", ("Télécharger", "Downloading"))

d.add(title(("Démarrer", "Getting started"), ("Installation", "Installation")) +
      steps([("Prenez l'archive de la dernière version sur <b>github.com/starbudweiser/mDOWN</b>, page Releases, puis placez mDOWN dans vos Applications.",
              "Get the latest archive from the Releases page of <b>github.com/starbudweiser/mDOWN</b>, then put mDOWN in your Applications folder."),
             ("Ouvrez mDOWN. Une flèche apparaît dans la barre des menus et la fenêtre s'affiche.",
              "Open mDOWN. An arrow appears in the menu bar and the window shows up."),
             ("Attendez que le moteur soit installé. La carte en haut à gauche affiche « À jour » et son numéro.",
              "Wait for the engine to install. The top left card then reads “Up to date” with its number.")]) +
      h3(("Menu de la barre des menus", "Menu bar menu")) +
      bullets([("Télécharger le lien copié", "Download copied link"),
               ("Ouvrir mDOWN, Réglages, Vérifier le moteur", "Open mDOWN, Settings, Check the engine"),
               ("Liste des téléchargements en cours avec leur pourcentage", "Active downloads with their percentage"),
               ("Autoriser ou refuser un dossier demandé par un agent", "Allow or deny a folder requested by an agent"),
               ("À propos, Quitter (⌘Q)", "About, Quit (⌘Q)")]) +
      note(("Fermer la fenêtre ne quitte pas l'appli : elle reste dans la barre des menus.",
            "Closing the window does not quit the app: it stays in the menu bar.")),
      ("Télécharger", "Downloading"))

d.add(title(("Fenêtre", "Window"), ("Se repérer", "Finding your way")) +
      shot_marked("main", [(1.5, 9.5), (13, 37), (29.5, 8.8), (29.5, 16), (88.5, 25), (0.8, 77), (1.5, 89.5), (96.8, 7.6)],
            [("État du moteur et date de la dernière vérification.", "Engine state and date of the last check."),
             ("Plateformes, canal et bouton « Vérifier maintenant ».", "Platforms, channel and the “Check now” button."),
             ("Zone de lien et bouton Télécharger.", "Link field and Download button."),
             ("Vidéo ou Audio, qualité et format.", "Video or Audio, quality and format."),
             ("Pause, reprise, annulation ou ouverture dans le Finder.", "Pause, resume, cancel or show in Finder."),
             ("Bilan du jour : terminés, reçus, erreurs.", "Today's totals: done, received, errors."),
             ("Dossier d'arrivée et détection du lien copié.", "Destination folder and copied link detection."),
             ("Réglages.", "Settings.")]),
      ("Télécharger", "Downloading"))

d.add(title(("Liens", "Links"), ("Ajouter et suivre", "Adding and following")) +
      table((["Pour", "Faites"], ["To", "Do this"]),
            [(["Ajouter", "Collez un lien puis Entrée ou « Télécharger », ou glissez-le dans la fenêtre. Plusieurs liens séparés par des espaces passent ensemble."], ["Add", "Paste a link and press Return or “Download”, or drop it on the window. Several links separated by spaces go in together."]),
             (["Lien copié", "Détection active : au retour sur mDOWN, l'adresse copiée remplit la zone vide."], ["Copied link", "With detection on, the copied address fills the empty field when you return to mDOWN."]),
             (["Liste de lecture", "Le lien d'une liste la télécharge entière dans un dossier à son nom. Un lien de vidéo qui contient aussi une liste ne prend que la vidéo."], ["Playlist", "A playlist link downloads it whole into a folder named after it. A video link that also carries a list gets the video only."]),
             (["Pause", "Le bouton pause arrête, le bouton lecture relance."], ["Pause", "The pause button stops, the play button restarts."]),
             (["Retirer", "Clic droit sur la ligne, « Retirer de la liste »."], ["Remove", "Right-click the row, “Remove from list”."]),
             (["Redémarrage", "Un téléchargement interrompu repart au lancement suivant."], ["Restart", "An interrupted download starts again at the next launch."])]) +
      note(("La file exécute 2 téléchargements à la fois (réglable de 1 à 4) et garde les 40 derniers terminés.",
            "The queue runs 2 downloads at a time (1 to 4 in Settings) and keeps the last 40 finished ones.")),
      ("Télécharger", "Downloading"))

# 2
d.opener("2", ("Depuis le navigateur", "From the browser"),
         ("Envoyer la page, un lien ou un média à mDOWN sans quitter le navigateur.",
          "Send the page, a link or a media file to mDOWN without leaving the browser."),
         "browser.jpg", ("Navigateur", "Browser"), right=True)

d.add(title(("Navigateur", "Browser"), ("L'extension Chromium", "The Chromium extension")) +
      shot_side("popup", "<p>Le bouton de l'extension propose la page courante en vidéo ou en audio et liste les 5 derniers téléchargements.</p><p>Le clic droit ajoute <b>Télécharger avec mDOWN</b> et <b>Télécharger l'audio avec mDOWN</b>.</p>",
                "<p>The extension button offers the current page as video or audio and lists the 5 latest downloads.</p><p>The right-click menu adds <b>Download with mDOWN</b> and <b>Download audio with mDOWN</b>.</p>", width="48mm") +
      steps([("Dans Réglages, « Extension du navigateur », cliquez « Préparer » à côté de Brave, Chrome, Edge, Chromium ou Vivaldi.", "In Settings, “Browser extension”, click “Set up” next to Brave, Chrome, Edge, Chromium or Vivaldi."),
             ("Activez le mode développeur, cliquez « Charger l'extension non empaquetée » et choisissez « mDOWN Extension » dans Documents. Aucun code à saisir.", "Turn on developer mode, click “Load unpacked” and choose “mDOWN Extension” in Documents. No code to type.")]),
      ("Navigateur", "Browser"))

d.add(title(("Autres voies", "Other ways"), ("Safari et liens mdown://", "Safari and mdown:// links")) +
      text("Dans Réglages, cliquez « Copier » à la ligne du signet, puis créez dans Safari un favori nommé « Télécharger avec mDOWN » avec cette adresse. Cliquez-le sur la page voulue.",
           "In Settings, click “Copy” on the bookmarklet row, then create a Safari bookmark named “Download with mDOWN” with that address. Click it on the page you want.", tags=True) +
      h3(("Format du lien", "Link format")) +
      text("<code>mdown://download?url=…</code> accepte aussi <code>mode=audio</code>, <code>quality=</code> et <code>format=</code>. L'adresse de la page doit être encodée.",
           "<code>mdown://download?url=…</code> also takes <code>mode=audio</code>, <code>quality=</code> and <code>format=</code>. The page address must be URL encoded.") +
      h3(("Qualité et formats", "Quality and formats")) +
      table((["Mode", "Choix"], ["Mode", "Choices"]),
            [(["Vidéo", "Meilleure, 2160p, 1440p, 1080p, 720p, 480p ; MP4 ou MKV"], ["Video", "Best, 2160p, 1440p, 1080p, 720p, 480p; MP4 or MKV"]),
             (["Audio", "M4A ou MP3"], ["Audio", "M4A or MP3"])]) +
      note(("Le chiffre est un plafond. En MP4, mDOWN privilégie H.264 et AAC, lus sans difficulté par le Mac ; au-delà de 1080p, la résolution passe d'abord.",
            "The number is a ceiling. In MP4, mDOWN prefers H.264 and AAC, which the Mac plays easily; above 1080p, resolution comes first.")),
      ("Navigateur", "Browser"))

# 3
d.opener("3", ("Moteur et plateformes", "Engine and platforms"),
         ("Comment mDOWN reste à jour et ce que signifient les étiquettes.",
          "How mDOWN stays current and what the labels mean."),
         "engine.jpg", ("Moteur", "Engine"))

d.add(title(("Moteur", "Engine"), ("Mise à jour et tests", "Updates and tests")) +
      text("mDOWN cherche un moteur plus récent une fois par jour. Le fichier est comparé à sa somme SHA-256, lancé une première fois, puis testé sur une vidéo de référence par plateforme. Si une plateforme qui marchait ne répond plus, l'ancienne version revient.",
           "mDOWN looks for a newer engine once a day. The file is compared with its SHA-256 sum, run once, then tested on one reference video per platform. If a platform that worked stops answering, the old version returns.", tags=True) +
      table((["Étiquette", "Sens"], ["Label", "Meaning"]),
            [(["Fonctionne", "Le dernier test ou téléchargement a réussi."], ["Working", "The last test or download succeeded."]),
             (["Ne répond pas", "Le moteur n'a pas pu lire le site."], ["Not working", "The engine could not read the site."]),
             (["Compte requis", "Vimeo, TikTok ou X sans résultat de test."], ["Account needed", "Vimeo, TikTok or X with no test result."]),
             (["Non testé", "Pas encore de résultat."], ["Not tested", "No result yet."])]) +
      h3(("Canaux et échecs", "Channels and failures")) +
      bullets([("Canal Stable par défaut ; Nightly reçoit les correctifs plus tôt.", "Stable is the default channel; Nightly gets fixes earlier."),
               ("Un échec est retenté au plus deux fois.", "A failed download is retried at most twice."),
               ("Vidéo privée, retirée, réservée aux membres ou bloquée pour droits d'auteur : pas de nouvel essai.", "Private, removed, members-only or copyright-blocked videos are not retried.")]),
      ("Moteur", "Engine"))

# 4
d.opener("4", ("Réglages", "Settings"),
         ("File, cookies, mises à jour, ouverture de session et dossiers des agents.",
          "Queue, cookies, updates, launch at login and agent folders."),
         "settings.jpg", ("Réglages", "Settings"), right=True)

d.add(title(("Réglages", "Settings"), ("La fenêtre de réglages", "The settings window")) +
      shot("settings", ("Le dossier et les navigateurs affichés sont des exemples.", "The folder and browsers shown are examples.")) +
      table((["Réglage", "Effet"], ["Setting", "Effect"]),
            [(["Cookies du navigateur", "Pour les vidéos réservées à un compte. Safari demande l'accès complet au disque."], ["Browser cookies", "For videos that need an account. Safari needs Full Disk Access."]),
             (["Mises à jour de l'appli", "Recherche quotidienne sur GitHub, signature vérifiée, installation hors téléchargement."], ["App updates", "Daily check on GitHub, signature verified, installed when nothing is downloading."]),
             (["Ouvrir à l'ouverture de session", "Lance mDOWN sans montrer de fenêtre."], ["Open at login", "Starts mDOWN without showing a window."]),
             (["Session de wCLAUDE", "Facultatif : teste les plateformes à compte si wCLAUDE est reliée."], ["wCLAUDE session", "Optional: tests account platforms if wCLAUDE is linked."])]),
      ("Réglages", "Settings"))

# 5
d.opener("5", ("Agents et dépannage", "Agents and troubleshooting"),
         ("Brancher un agent par MCP et régler les problèmes courants.",
          "Connect an agent through MCP and fix common problems."),
         "agents.jpg", ("Agents", "Agents"))

d.add(title(("Agents", "Agents"), ("Le serveur MCP", "The MCP server")) +
      text('<code>claude mcp add mdown -s user -- "/Applications/mDOWN.app/Contents/MacOS/mDOWN" --mcp</code>',
           '<code>claude mcp add mdown -s user -- "/Applications/mDOWN.app/Contents/MacOS/mDOWN" --mcp</code>', tags=True) +
      text("Adaptez le chemin si l'appli est rangée ailleurs.", "Change the path if the app lives elsewhere.") +
      table((["Outil", "Rôle"], ["Tool", "Role"]),
            [(["<code>download_media</code>", "Télécharger et rendre le chemin du fichier"], ["<code>download_media</code>", "Download and return the file path"]),
             (["<code>get_download</code>, <code>list_downloads</code>", "Suivre"], ["<code>get_download</code>, <code>list_downloads</code>", "Follow"]),
             (["<code>cancel_download</code>", "Annuler et retirer"], ["<code>cancel_download</code>", "Cancel and remove"]),
             (["<code>list_allowed_folders</code>, <code>request_folder_access</code>", "Voir ou demander les dossiers"], ["<code>list_allowed_folders</code>, <code>request_folder_access</code>", "List or request folders"]),
             (["<code>engine_status</code>, <code>update_engine</code>", "État et mise à jour du moteur"], ["<code>engine_status</code>, <code>update_engine</code>", "Engine state and update"])]) +
      note(("Un agent écrit dans le dossier de téléchargement, dans Vidéos/mDOWN et dans les dossiers ajoutés. Tout autre dossier attend votre accord. Le système, la Bibliothèque, les dossiers cachés et la racine de votre dossier personnel sont toujours refusés.",
            "An agent writes to the download folder, to Movies/mDOWN and to folders you added. Any other folder waits for your approval. System, Library, hidden folders and the root of your home folder are always refused.")),
      ("Agents", "Agents"))

d.add(title(("Dépannage", "Troubleshooting"), ("Problèmes courants", "Common problems")) +
      table((["Symptôme", "Que faire"], ["Symptom", "What to do"]),
            [(["Un site ne marche plus", "« Vérifier maintenant ». Au besoin, passez au canal Nightly."], ["A site stopped working", "“Check now”. If needed, switch to the Nightly channel."]),
             (["Le moteur ne s'installe pas", "Vérifiez la connexion, puis « Vérifier maintenant »."], ["The engine will not install", "Check the connection, then “Check now”."]),
             (["Vidéo réservée à un compte", "Choisissez les cookies du navigateur dans les réglages."], ["Video needs an account", "Pick your browser's cookies in Settings."]),
             (["L'extension ne répond pas", "Ouvrez mDOWN et refaites « Préparer » dans les réglages."], ["The extension does not respond", "Open mDOWN and run “Set up” again in Settings."]),
             (["Données de l'appli", "<code>~/Library/Application Support/mDOWN</code>"], ["App data", "<code>~/Library/Application Support/mDOWN</code>"])]) +
      identity("mDOWN · DESKTOP MAC TOOLKIT", "mDOWN · DESKTOP MAC TOOLKIT") +
      note(("Ne téléchargez que des contenus dont vous avez le droit de garder une copie.", "Only download content you are allowed to keep a copy of.")),
      ("Dépannage", "Troubleshooting"))
