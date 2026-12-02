# Chansons de la roda – Rueda de Sol

Appli web (PWA) pour apprendre les chansons et la musique de la capoeira, pour les élèves du groupe Rueda de Sol.

- **Piocher** : tire au hasard des chansons à travailler pour le prochain cours.
- **Chansons** : les paroles par niveau (débutants, intermédiaires, avancés), chœurs en gras, lien YouTube et refrain enregistré par le prof.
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
| `outils/ajouter_refrains.py` | Ajoute des enregistrements de refrains à `songs.json` |

### Ajouter des refrains

Nommer chaque fichier audio avec le titre de la chanson, puis :

```bash
python3 outils/ajouter_refrains.py DOSSIER_DES_ENREGISTREMENTS
```

## À venir

Comptes élèves (email et Google) et envoi des refrains depuis l'appli via Firebase.
