# Affichage TV — DİTİB Ulu Camii (Montargis)

Écran d'information diffusé en boucle sur la télé de la mosquée DITIB de Montargis.
Site statique publié par GitHub Pages depuis la branche `main` (racine) :
https://ditibulu.github.io/affichage/ — aucune étape de build.

## Fichiers
- `config.js` : **presque toutes les demandes se font ici** (annonces, affiches, hadiths,
  bonnes conduites, bandeau, réglages des horaires, Cuma).
- `index.html` : l'application (mise en page, calcul des horaires, rotation). À ne modifier
  que pour un changement de présentation.
- `horaires-officiels.js` : horaires officiels **Diyanet** pour Montargis (n° 13328 sur
  namazvakitleri.diyanet.gov.tr), prioritaires sur le calcul. Mis à jour automatiquement
  chaque lundi par `.github/workflows/horaires-diyanet.yml` (script `outils/`).
  Ordre : İmsak, Güneş, Öğle, İkindi, Akşam, Yatsı.
- Plein écran : un clic / touche OK. En plein écran, une mise à jour s'affiche dans un cadre (`recharger`) pour ne pas en sortir.
- `sw.js` : copie de secours dans la télé, pour un affichage sans wifi (internet reste prioritaire).
- `hadis-du-jour.js` : « Hadis-i Şerif » du jour de Diyanet, mis à jour par `.github/workflows/hadis-du-jour.yml`.
  Turc uniquement (Diyanet ne publie pas de français) : ne pas ajouter de traduction automatique.
- `affiches/` : images affichées en plein cadre (JPG, PNG, WEBP, SVG), listées dans
  `config.affiches`. Format idéal : paysage 1280×800 ; le portrait est accepté.
- `logo.jpg` : logo de l'association.

## Règles de contenu
- Textes **bilingues, turc d'abord** : `{ fr: "…", tr: "…" }` (`languePrincipale: "tr"`).
- Noms des prières : İmsak, **Güneş** (pas « Sabah »), Öğle, İkindi, Akşam, Yatsı, Cuma.
- Une seule heure par prière (pas de colonne Kamet, `afficherKamet: false`) ; la prière
  commence à l'heure affichée. Exception : Sabah namazı à heure fixe, 07:30 pour le moment (`iqama.fajr: "07:30"`).
- Vendredi : la ligne Öğle garde son heure officielle, la Cuma est à la même heure (`joumoua.heure: "ogle"`) : encadré « CUMA », sans italique ni heure. Noms : turc puis français sur une ligne, sans alphabet arabe.
- Hadiths et versets : faire valider par l'imam ; toujours indiquer la source.
- Tout élément peut être désactivé sans être supprimé avec `actif: false`.
- Veille de nuit : `config.veille` (écran noir, ou télé éteinte via Fully Kiosk `fully.turnScreenOff`). Rallumage `avantSabah` minutes avant la prière du matin (`iqama.fajr`), puis allumé toute la journée.
- Écrans plein écran « Prière en cours » (`config.afficherEcranPriere`) et compte à rebours / hutbe (`config.afficherEcranAttente`) : sur `false` car la télé est dans le hall. Les remettre sur `true` pour une télé dans la salle de prière (site commun à toutes les télés : prévoir alors un réglage par écran).
- Rotation : liste simple, chaque diapositive une fois par tour, dans l ordre `config.ordre`.
- Affiche modifiée sans changer de nom : augmenter `?v=` dans `config.affiches`, sinon la télé garde l'ancienne image.
- Affiches d'événements datés : ajouter `du` / `au` (format `AAAA-MM-JJ`) pour qu'elles
  disparaissent seules après l'événement.
- Annonce « don » : retirée pour l'instant, à remettre seulement sur demande.
- Ne pas réintroduire : diapositives
  « ne pas passer devant une personne qui prie », versions petit format chaussettes /
  téléphone / stationnement / rangs (remplacées par les affiches illustrées).
- Style des affiches SVG : reprendre `affiches/stationnement.svg` ou `chaussettes.svg`
  (fond bordeaux, accent rouge #e8404a, texte turc en grand, français en dessous).

## Tester
`index.html?simuler=AAAA-MM-JJTHH:MM` simule une date/heure (écran de prière, Cuma).
Flèche droite = diapositive suivante.

## Publier
Les changements ne sont visibles sur la télé qu'une fois **dans `main`** (GitHub Pages
republie en 1 à 2 minutes ; l'écran se recharge seul dans les 5 minutes).
Après une modification : proposer les changements et les fusionner dans `main`, puis
vérifier que `https://ditibulu.github.io/affichage/config.js` contient la nouveauté.
L'utilisateur échange en français.
