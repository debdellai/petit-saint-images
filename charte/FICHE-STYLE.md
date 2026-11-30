# Fiche de style : le post « saint du jour »

Cette fiche suffit à elle seule pour produire chaque jour le post Facebook et Instagram, sans relire les échanges précédents. Elle s'appuie sur le post de référence du 30 novembre 2026 (saint André).

## 1. Le projet en bref

- **Quoi** : une publication par jour qui présente le saint ou la fête du jour (calendrier français des fêtes) et les prénoms fêtés avec leur signification.
- **Où** : Facebook et Instagram, même contenu, hashtags adaptés.
- **Ton** : un peu spirituel et fun. Chaleureux, bienveillant, jamais moralisateur ni bigot. Une pensée douce, un sourire, une anecdote qui surprend.
- **Format** : carrousel de 5 slides carrées 1080 × 1080 + une légende.

## 2. Méthode chaque jour

1. **Trouver la fête du lendemain** (le post est préparé la veille) dans le calendrier français des fêtes : sources fiables comme nominis.cef.fr, ou le calendrier des postes. Vérifier deux sources en cas de doute.
2. **Aussi fêtés aujourd'hui** : relever dans le Martyrologe romain (via nominis.cef.fr, rubrique des saints du jour) 2 ou 3 autres saints ou bienheureux de la date, de préférence ceux dont le prénom est porté aujourd'hui. Ne retenir que ceux confirmés par la source.
2 bis. **Lister les prénoms fêtés** : le prénom principal, ses formes féminines et ses variantes courantes (4 à 7 prénoms, pas plus).
3. **Trouver l'étymologie et l'origine** du prénom principal (langue d'origine, mot d'origine, sens, cheminement jusqu'au français, variantes étrangères, et si possible sa popularité en France d'après l'INSEE) et **le caractère** traditionnellement associé au prénom : 3 traits positifs, tirés des livres et sites de prénoms (onomastique populaire). C'est présenté avec légèreté (« on dit des André qu'ils sont… »), jamais comme une vérité scientifique, et toujours bienveillant.
4. **Choisir l'anecdote fun** : un fait vrai, vérifiable et surprenant (patronage insolite, symbole connu, tradition, dicton, lien avec un objet du quotidien). Jamais d'invention.
5. **Écrire la pensée spirituelle** : une question ou une phrase courte et ouverte, inspirée de la vie du saint, qui parle à tout le monde (croyant ou non).
6. **Remplir le fichier JSON** du jour (voir section 5) et **générer les slides** avec `generer_carrousel.py`.
7. **Écrire la légende** selon le modèle (section 3).
8. **Relire** : orthographe, accords (saint ou sainte, il ou elle), dates, aucune invention.

Si le jour n'est pas un saint mais une fête (Noël, Toussaint, Pâques…), garder la même structure : slide 2 « Que fête-t-on ? », prénoms liés (Noël, Noëlle…).

## 3. La légende (modèle exact)

```
✨ Ce [jour] [date], on fête [saint / sainte X] ✨

[2 ou 3 phrases sur sa vie, simples et vivantes.] [Une phrase de pensée douce, terminée par un emoji en lien avec l'histoire.]

😉 Le saviez-vous ? [Anecdote fun en 1 ou 2 phrases, avec un emoji.]

🕊️ Prénoms fêtés aujourd'hui
[Prénom 1], [Prénom 2], [Prénom 3], …
🙏 Aussi fêtés aujourd'hui : saint(e) [X], saint(e) [Y]

💡 Signification : du [langue] [mot d'origine], « [sens] ». [Petite chute légère, avec un emoji.]

🗺️ Origine : [cheminement du prénom, ex. du grec Andreas au latin, puis André en français]. Autour du monde, on dit [variante 1], [variante 2], [variante 3] 🌍

🌟 Caractère : on dit des [Prénom] qu'ils/elles sont [trait 1], [trait 2] et [trait 3]. [Petite touche complice, avec un emoji.]

👉 Glissez pour découvrir son histoire !

💬 Vous connaissez un(e) [Prénom] ? Taguez-les en commentaire pour leur souhaiter une belle fête 🎉

[hashtags]
```

**Hashtags**
- Instagram (8) : `#saintdujour #bonnefete #saint[nom] #[prenom] #prenom #signification #ephemeride #spiritualite` (`#sainte[nom]` pour une sainte, sans accent ni espace).
- Facebook (3) : `#saintdujour #bonnefete #saint[nom]`.

**Emojis** : toujours les repères ✨ 😉 🕊️ 💡 👉 💬 🎉, plus 2 ou 3 emojis libres liés au saint (🌊 🐟 💪…). Pas plus de 12 au total.

**À éviter** : le jargon religieux, les sermons, les blagues moqueuses sur la foi, les faits non vérifiés, les dates de mort ou détails macabres mis en avant (mentionnés sobrement si c'est l'anecdote, comme la croix en X d'André).

## 4. Le visuel (charte fixe)

- **5 slides carrées 1080 × 1080**, numérotées 1/5 à 5/5 en haut à droite.
- **Fond** : dégradé radial bleu nuit (#2c4a8c au centre vers #14234a), halo or doux en haut, cadre fin doré arrondi à 44 px du bord.
- **Couleurs** : bleu nuit #14234a, or #e8c46e (petits titres, mots mis en valeur), ivoire #f6efe0 (texte).
- **Polices** : Cormorant Garamond (date, titres, nom du saint), Inter (textes et prénoms).
- **Contenu des slides**
  1. **Couverture** : date en italique doré, nom du saint en très grand, « Bonne fête à tous les [4 premiers prénoms]… », un trait doré puis en plus petit « Aussi fêtés ce jour : [2 ou 3 saints du Martyrologe] », en bas « Glissez pour découvrir son histoire ➜ ».
  2. **Qui était-il / elle ?** : un titre court et accrocheur (un surnom, une qualité), 1 ou 2 phrases d'histoire (max 160 caractères), un trait doré, la pensée spirituelle en italique.
  3. **Le saviez-vous ?** : l'anecdote en titre exclamatif (max 50 caractères), puis 1 ou 2 phrases d'explication (max 140 caractères), mots clés en or.
  4. **Carte d'identité du prénom** : le prénom principal en grand, puis un encadré doré à lignes : **Origine** (langue, mot d'origine et sens), **Son voyage** (cheminement jusqu'au français, ex. grec Andreas → latin Andreas → français André), **Autour du monde** (4 ou 5 variantes étrangères avec la langue), **En France** (facultatif : popularité d'après le fichier des prénoms de l'INSEE, uniquement si le chiffre est vérifié). Chaque ligne fait 2 lignes de texte maximum. Dessous, en petit : « Fêtés aujourd'hui : [liste des prénoms] ». Une ligne sans source fiable est simplement retirée.
  5. **Le caractère des [Prénom]** : 3 traits, chacun avec un mot en grand (doré) et une phrase courte (max 55 caractères), puis « Taguez votre [Prénom] préféré(e) 👇 », en bas « ✦ Bonne fête à tous les … ✦ ».
- Sur Facebook, publier les 5 images en album (ou la slide 1 seule si besoin).

## 5. Générer les slides

Fichiers dans ce dossier : `generer_carrousel.py` (le gabarit) et `exemple-2026-11-30.json` (le modèle à copier).

```
python3 generer_carrousel.py jour.json dossier_de_sortie
```

Il faut google-chrome installé (rendu headless). Le script produit `slide-1.png` à `slide-5.png`.

Champs du JSON :

| Champ | Exemple (30 novembre) | Remarque |
|---|---|---|
| date_texte | Lundi 30 novembre | |
| nom_saint | Saint André | « Sainte … » pour une sainte |
| prenom_principal | André | |
| accord | préféré | « préférée » pour un prénom féminin |
| bonne_fete_a | tous les André(e)s | « toutes les Catherine » pour une sainte |
| qui | Qui était-il ? | « Qui était-elle ? » ou « Que fête-t-on ? » |
| prenoms | ["André", "Andrée", …] | 4 à 7 prénoms |
| titre_histoire | Le Premier appelé | court, 3 à 5 mots |
| histoire | Pêcheur sur le lac… frère **Pierre**. | `**mot**` = en or |
| pensee | Et si on osait, nous aussi, … ? | une phrase |
| anecdote_titre | La croix du drapeau écossais, c'est la sienne ! | |
| anecdote | … patron de l'**Écosse**… | `**mot**` = en or |
| signification | Du grec __andreios__, « courageux, viril ». Un prénom porté… | `__mot__` = italique |
| aussi_fetes | ["saint Tugdual (évêque breton)"] | 2 ou 3 saints du Martyrologe, vérifiés |
| carte | {"origine": "Du grec __andreios__…", "voyage": "Grec **Andreas** → latin **Andreas** → français **André**.", "monde": "Andrew (anglais), Andrés (espagnol)…", "france": ""} | france facultatif (INSEE vérifié) ; une clé vide = ligne retirée |
| caractere_titre | Le caractère des André | « Le caractère des Catherine » |
| traits | [["Courageux", "Fidèle à son prénom, il fonce quand il le faut."], …] | exactement 3 paires [mot, phrase] |
| picto (facultatif) | ⚓ | un emoji au-dessus de l'anecdote |

## 6. Exemple de référence complet (30 novembre 2026)

Légende Instagram :

```
✨ Ce lundi 30 novembre, on fête saint André ✨

Simple pêcheur au bord du lac de Tibériade, André est le premier à avoir suivi Jésus, avant même son frère Pierre. On l'appelle d'ailleurs « le Premier appelé ». Une jolie invitation à oser répondre quand la vie nous fait signe 🌊

😉 Le saviez-vous ? La croix blanche en X du drapeau écossais, c'est la sienne ! André est le saint patron de l'Écosse… et des pêcheurs 🐟

🕊️ Prénoms fêtés aujourd'hui
André, Andrée, Andréa, Andy, Andrew, Andreas

💡 Signification : du grec andreios, « courageux, vaillant ». Un prénom qui a du cran 💪

🗺️ Origine : du grec Andreas, passé par le latin avant de devenir André en français. Autour du monde, on dit Andrew, Andrés, Andrea ou Andreï 🌍

🌟 Caractère : on dit des André qu'ils sont courageux, loyaux et généreux. Le genre d'ami qu'on garde toute sa vie 🤝

👉 Glissez pour découvrir son histoire !

💬 Vous connaissez un André ou une Andréa ? Taguez-les en commentaire pour leur souhaiter une belle fête 🎉

#saintdujour #bonnefete #saintandre #andre #prenom #signification #ephemeride #spiritualite
```

Slides de référence : générées à partir de `exemple-2026-11-30.json`.

---

# Rendez-vous hebdomadaire : « Le voyage d'un prénom »

Chaque **dimanche à 18 h**, en plus du post quotidien, un carrousel raconte l'histoire d'un prénom. Il ne dépend pas du saint du jour : on choisit un prénom porté aujourd'hui (classique, tendance ou rétro qui revient) dont l'histoire est étonnante.

**Choix du prénom** : jamais un prénom déjà traité (liste dans `voyages/deja-faits.txt`, à compléter). Varier les origines (grecque, hébraïque, latine, germanique, celtique, arabe, etc.) et alterner prénoms féminins et masculins.

**Contenu, uniquement vérifiable** (dictionnaires de prénoms reconnus, Wiktionnaire, INSEE pour la popularité) :
1. **Couverture** : « Le voyage d'un prénom », le prénom en grand, une accroche courte.
2. **3 à 5 étapes** : d'où il vient (langue, mot, sens), comment il a voyagé (personnages, langues, époques), comment il est arrivé en France, et si possible un chiffre INSEE vérifié (année record, nombre de naissances).
3. **Autour du monde** : 4 ou 5 variantes étrangères avec la langue, puis une question pour faire commenter.

**Légende** :
```
🗺️ Le voyage d'un prénom : [Prénom]

[3 à 5 phrases qui racontent le voyage, avec 2 ou 3 emojis.]

🌍 Autour du monde : [variantes]

💬 [Question] Dites-le-nous en commentaire 👇
```
Hashtags Instagram (8) : `#prenom #originedesprenoms #signification #[prenom] #histoire #etymologie #lepetitsaintdujour #bebe2027` ; Facebook (3) : `#prenom #originedesprenoms #[prenom]`.

**Génération** : `python3 charte/generer_voyage.py voyage.json voyages/AAAA-MM-JJ-[prenom]` (format du JSON en tête du script). Mettre les images dans `voyages/AAAA-MM-JJ-[prenom]/`.
