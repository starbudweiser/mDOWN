"""mDOWN, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Télécharger des vidéos et des sons sur Mac, depuis la barre des menus, le navigateur ou un agent.",
         "Download video and audio on the Mac from the menu bar, your browser or an agent."))
d.toc(art="toc-presentation.jpg")

# 1
d.opener("1", ("Pourquoi mDOWN", "Why mDOWN"),
         ("Les sites changent souvent et un téléchargeur vieillit vite. mDOWN met son moteur d'analyse à jour sans qu'il faille recompiler l'appli.",
          "Sites change often and a downloader ages fast. mDOWN updates its extraction engine without rebuilding the app."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mDOWN", "What mDOWN does")) +
      cards([("Vidéo ou son", "Vidéo en MP4 ou MKV, de la meilleure qualité jusqu'à 480p. Son seul en M4A ou MP3. Les listes de lecture sont prises en charge.",
              "Video or audio", "Video as MP4 or MKV, from the best quality down to 480p. Audio only as M4A or MP3. Playlists are supported."),
             ("Un moteur qui se répare", "Le moteur est yt-dlp. Chaque nouvelle version est contrôlée par somme SHA-256 puis testée. Si un test régresse, la version précédente revient.",
              "A self-repairing engine", "The engine is yt-dlp. Each new version is checked against its SHA-256 sum, then tested. If a test regresses, the previous version comes back."),
             ("Depuis le navigateur", "Une extension Chromium ajoute « Télécharger avec mDOWN » au clic droit. Safari et les autres passent par un signet.",
              "From the browser", "A Chromium extension adds “Download with mDOWN” to the right-click menu. Safari and other browsers use a bookmarklet."),
             ("Ouvert aux agents", "Un serveur MCP intégré laisse un agent lancer et suivre des téléchargements, uniquement dans les dossiers que vous autorisez.",
              "Open to agents", "A built-in MCP server lets an agent start and follow downloads, only in folders you allow.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("Le moteur et la file", "Engine and queue")) +
      shot("main", ("À gauche, l'état du moteur, des plateformes et le dossier d'arrivée. À droite, la zone de lien et la file. Les titres affichés sont des exemples.",
                    "On the left, the state of the engine and platforms, and the destination folder. On the right, the link field and the queue. The titles shown are examples.")),
      ("Présentation", "Overview"))

# 2
d.opener("2", ("Comment ça marche", "How it works"),
         ("Vous donnez un lien, mDOWN l'analyse, le télécharge et range le fichier.",
          "You give a link, mDOWN analyzes it, downloads it and files it away."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Donner un lien.</b> Collez-le, glissez-le dans la fenêtre, ou envoyez-le depuis le navigateur.",
              "<b>Give a link.</b> Paste it, drop it on the window, or send it from the browser."),
             ("<b>Laisser analyser.</b> Le moteur reconnaît le site, le titre et la durée.",
              "<b>Let it analyze.</b> The engine identifies the site, title and duration."),
             ("<b>Suivre la file.</b> Vitesse, pourcentage et temps restant s'affichent. Chaque ligne se met en pause, reprend ou s'annule.",
              "<b>Follow the queue.</b> Speed, percentage and time left are shown. Each row can be paused, resumed or cancelled."),
             ("<b>Ouvrir le fichier.</b> Le bouton dossier le montre dans le Finder. Par défaut, il est dans Vidéos, dossier mDOWN.",
              "<b>Open the file.</b> The folder button shows it in Finder. By default it is in Movies, mDOWN folder.")]) +
      note(("En cas d'échec, mDOWN réessaie seul. Si le site a probablement changé, il cherche d'abord un moteur plus récent.",
            "When a download fails, mDOWN retries by itself. If the site has probably changed, it first looks for a newer engine.")),
      ("Fonctionnement", "How it works"))

# 3
d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique de mDOWN et ce qu'il ne fait pas.",
          "The technical facts and what mDOWN does not do."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.1.5, licence MIT"], ["Version", "1.1.5, MIT license"]),
             (["Système", "macOS 15 ou plus, Apple Silicon"], ["System", "macOS 15 or later, Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Mémoire", "environ 30 à 40 Mo au repos, dans la barre des menus"], ["Memory", "about 30 to 40 MB at rest, in the menu bar"]),
             (["Composants", "yt-dlp ; Deno et ffmpeg sont ajoutés s'ils manquent"], ["Components", "yt-dlp; Deno and ffmpeg are added if missing"]),
             (["Apparence", "clair sable ou sombre, selon le Mac"], ["Appearance", "sand light or dark, following the Mac"])]) +
      h3(("Ce que mDOWN ne fait pas", "What mDOWN does not do")) +
      bullets([("Il ne garantit pas qu'un site restera accessible : certains exigent un compte.", "It cannot promise a site will stay reachable: some require an account."),
               ("Il n'ouvre pas de port vers le réseau : la passerelle de l'extension n'écoute que sur 127.0.0.1.", "It opens no port to the network: the extension gateway listens on 127.0.0.1 only."),
               ("Ne téléchargez que des contenus dont vous avez le droit de garder une copie.", "Only download content you are allowed to keep a copy of.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mDOWN fait partie du DESKTOP MAC TOOLKIT.", "mDOWN is part of the DESKTOP MAC TOOLKIT.") +
      text(["mDOWN est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mDOWN</b>."],
           ["mDOWN is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mDOWN</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction n'est bloquée. github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b>: optional, no feature is locked. github.com/sponsors/starbudweiser")) +
      stats([("2", ("modes : vidéo et son", "modes: video and audio")), ("8", ("outils MCP", "MCP tools")), ("4", ("langues", "languages")), ("1.1.5", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
