#!/usr/bin/env python3
"""Ajoute les enregistrements de refrains à l'appli.

Usage :
    python3 outils/ajouter_refrains.py DOSSIER_DES_ENREGISTREMENTS [--dry-run]

Chaque fichier audio (m4a, mp3, wav, aiff, caf…) doit porter le titre de la
chanson, par exemple « A bananeira caiu.m4a ». Les majuscules, accents et la
ponctuation ne comptent pas ; une petite faute de frappe est tolérée.

Le script :
  1. retrouve la chanson correspondante dans songs.json ;
  2. convertit le son en AAC mono 64 kbit/s dans un fichier .mp4 (léger, lisible partout
     et accepté par tous les hébergeurs) dans audio/ ;
  3. ajoute le champ "a" à la chanson, dans tous les niveaux où elle apparaît.

Conversion : afconvert (macOS) si disponible, sinon ffmpeg.
"""
import difflib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SONGS = ROOT / "songs.json"
AUDIO = ROOT / "audio"
EXT = {".m4a", ".mp3", ".wav", ".aif", ".aiff", ".caf", ".aac", ".ogg", ".opus", ".mp4", ".qta", ".mov"}


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def slug(s):
    return norm(s).replace(" ", "-")


def convert(src, dst):
    if shutil.which("afconvert"):
        cmd = ["afconvert", str(src), str(dst), "-f", "mp4f", "-d", "aac", "-b", "64000", "-c", "1"]
    elif shutil.which("ffmpeg"):
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn", "-ac", "1", "-c:a", "aac", "-b:a", "64k", str(dst)]
    else:
        sys.exit("Il faut afconvert (macOS) ou ffmpeg pour convertir les sons.")
    subprocess.run(cmd, check=True)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    folder = Path(args[0]).expanduser()
    data = json.loads(SONGS.read_text(encoding="utf-8"))

    titles = {}
    for lv in data["levels"]:
        for s in lv["songs"]:
            titles.setdefault(norm(s["t"]), s["t"])
    keys = list(titles)

    AUDIO.mkdir(exist_ok=True)
    done, missed = {}, []
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() not in EXT:
            continue
        k = norm(f.stem)
        match = k if k in titles else (difflib.get_close_matches(k, keys, n=1, cutoff=0.8) or [None])[0]
        if not match:
            missed.append(f.name)
            continue
        out = AUDIO / (slug(titles[match]) + ".mp4")
        print(f"{f.name}  →  {titles[match]}  ({out.relative_to(ROOT)})")
        if not dry:
            convert(f, out)
        done[match] = "audio/" + out.name

    if not dry:
        for lv in data["levels"]:
            for s in lv["songs"]:
                if norm(s["t"]) in done:
                    s["a"] = done[norm(s["t"])]
        SONGS.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    print(f"\n{len(done)} refrain(s) ajouté(s)." + (" (essai, rien n'a été modifié)" if dry else ""))
    if missed:
        print("Pas de chanson trouvée pour : " + ", ".join(missed) + "\nRenomme ces fichiers avec le titre exact de la chanson.")


if __name__ == "__main__":
    main()
