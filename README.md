# Chansons de la roda – Rueda de Sol

Appli web (PWA) pour apprendre les chansons et la musique de la capoeira, pour les élèves du groupe Rueda de Sol.

- **Piocher** : tire au hasard des chansons à travailler pour le prochain cours.
- **Chansons** : les paroles par niveau (débutants, intermédiaires, avancés), chœurs en gras, lien YouTube et refrain enregistré par le prof.
  - **Favoris** : l’étoile sur chaque chanson ; le filtre « ★ Favoris » les regroupe. Synchronisés avec le compte, comme les statuts et les notes.
  - **Type et style** : corrido, ladainha, quadra, música… et Angola, Regional, Contemporânea, Maculelê, affichés sur la page de la chanson et filtrables dans la liste. Champs `type` et `style` de `songs.json`, renseignés seulement pour les chansons validées par le prof.
  - **Mémo** : masque les paroles (tout, les couplets ou les chœurs) ; on touche une ligne pour la révéler.
  - Glisser à gauche ou à droite pour changer de chanson ; l’écran reste allumé pendant la lecture (réglable) ; le bouton retour du téléphone ferme la chanson.
- **Toques** : les sons et les rythmes du berimbau.
- **Plus** : profil, paramètres, guide (types de chansons, prononciation).

## Lancer en local

```bash
python3 -m http.server 8765
```

Puis ouvrir http://localhost:8765.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `index.html` | L'appli entière (HTML, CSS, JS) |
| `songs.json` | Paroles, niveaux, guide et toques |
| `audio/` | Refrains enregistrés (AAC mono, `.mp4`) |
| `sw.js` | Service worker (cache hors ligne) |
| `manifest.webmanifest`, `icon-*.png`, `logo.png` | Installation sur téléphone |
| `firestore.rules` | Règles de sécurité Firestore |
| `outils/ajouter_refrains.py` | Ajoute des enregistrements de refrains à `songs.json` |

### Ajouter des refrains

Nommer chaque fichier audio avec le titre de la chanson, puis :

```bash
python3 outils/ajouter_refrains.py DOSSIER_DES_ENREGISTREMENTS
```

## Firebase

- **Comptes** : email/mot de passe et Google (Firebase Authentication).
- **Progression** : chaque élève a un document `users/{uid}` (statuts, prénom, niveau), lisible par lui seul.
- **Refrains du prof** : enregistrés depuis l'appli en mode prof, stockés dans `refrains/{titre}` avec un index `meta/refrains`. Tout le monde les écoute, seul le compte prof peut les publier.
- **Paroles corrigées** : en mode prof, « Modifier les paroles » enregistre le texte et les chœurs dans `edits/{titre}`, appliqués par-dessus `songs.json` pour tous les élèves.
- **Chansons ajoutées** : « Ajouter une chanson » (onglet Chansons, mode prof) crée un document `edits/{titre}` avec `add: true` et la liste des niveaux.
- **Comptes prof** : le compte administrateur (empreinte dans le code et les règles) donne ou retire les droits prof depuis Paramètres ; les empreintes des emails sont dans `meta/profs`.
- **Règles de sécurité** : `firestore.rules`, à copier dans la console Firebase (Firestore → Règles).
