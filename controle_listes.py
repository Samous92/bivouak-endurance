#!/usr/bin/env python3
"""Contrôle courses.json et materiel.json avant toute mise en ligne (l'app Bivouak les télécharge).

Usage : python3 controle_listes.py [--base REF] [--sources sources.json] [--ecrire]
  --base     version en ligne à laquelle comparer (origin/main par défaut)
  --sources  {"ID de course ou « Marque Nom »": "https://page officielle lue"} pour chaque date changée ou confirmée et chaque ajout
  --ecrire   remet courses.json en forme (tri, compteur) avant de contrôler
Affiche le résumé des changements. Code 0 : publiable. Code 1 : à ne pas publier.
"""
import argparse, datetime, json, re, subprocess, sys
from urllib.parse import urlparse

CHAMPS = {"id": str, "name": str, "disciplineRaw": str, "formatId": str, "date": str, "city": str,
          "country": str, "website": str, "dateConfirmed": bool}
FORMATS = {"tri-s", "tri-m", "tri-l", "tri-xl", "tri-swimrun", "tri-duathlon", "tri-aquathlon", "run-5k", "run-10k", "run-half",
           "run-marathon", "run-ultra", "run-other", "trail-21", "trail-42", "trail-50", "trail-80", "trail-100", "bike-gran",
           "bike-gravel", "swim-ow-1000", "swim-ow-2500", "swim-ow-3800", "swim-ow-5000", "swim-ow-10000", "swim-other"}
PREFIXE = {"triathlon": "tri-", "run": "run-", "trail": "trail-", "bike": "bike-", "swim": "swim-"}
MAX_DATES, MAX_AJOUTS, MAX_AUTRES = 40, 15, 40   # au-delà, un humain relit

a = argparse.ArgumentParser(); a.add_argument("--base", default="origin/main"); a.add_argument("--sources"); a.add_argument("--ecrire", action="store_true")
o = a.parse_args()
err, res = [], []
def base(f): return json.loads(subprocess.run(["git", "show", f"{o.base}:{f}"], capture_output=True, check=True).stdout)
def hote(u): return (urlparse(u).hostname or "").lower().removeprefix("www.")
def url_ok(u): return isinstance(u, str) and u.startswith("https://") and "." in hote(u)

try:
    new = json.load(open("courses.json", encoding="utf-8")); mat = json.load(open("materiel.json", encoding="utf-8"))
    src = json.load(open(o.sources, encoding="utf-8")) if o.sources else {}
    old, omat = base("courses.json"), base("materiel.json")
except Exception as e:
    print("REFUSÉ : fichier illisible :", e); sys.exit(1)

if o.ecrire:
    new["races"].sort(key=lambda r: (r["date"], r["name"])); new["count"] = len(new["races"])
    with open("courses.json", "w", encoding="utf-8") as f: json.dump(new, f, ensure_ascii=False, separators=(",", ":"))

# Courses
if new.get("version") != 1 or set(new) != {"version", "count", "races"} or new["count"] != len(new["races"]): err.append("courses.json : en-tête ou compteur faux")
for r in new["races"]:
    i = r.get("id")
    if set(r) != set(CHAMPS) or any(type(r.get(k)) is not t for k, t in CHAMPS.items()): err.append(f"{i} : champ manquant, en trop ou mal typé"); continue
    if not all(r[k].strip() for k in ("id", "name", "city", "country")): err.append(f"{i} : champ vide")
    try: ok = re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]) and datetime.date.fromisoformat(r["date"])
    except ValueError: ok = False
    if not ok: err.append(f"{i} : date illisible {r['date']}")
    if r["formatId"] not in FORMATS or not r["formatId"].startswith(PREFIXE.get(r["disciplineRaw"], "?")): err.append(f"{i} : format inconnu des versions installées ({r['formatId']})")
    if r["website"] and not re.match(r"https?://", r["website"]): err.append(f"{i} : adresse du site invalide")
if err: print("REFUSÉ :\n- " + "\n- ".join(err)); sys.exit(1)
O, N = {r["id"]: r for r in old["races"]}, {r["id"]: r for r in new["races"]}
if len(N) != len(new["races"]): err.append("identifiants en double")
if set(O) - set(N): err.append("courses effacées : " + ", ".join(sorted(set(O) - set(N))[:10]))

def source(i, r):
    u = src.get(i)
    if not url_ok(u): err.append(f"{i} : pas de source officielle pour {r['name']}"); return "?"
    if r["dateConfirmed"] and hote(r["website"]) != hote(u): err.append(f"{i} : la source n'est pas le site officiel de la course ({hote(u)} / {hote(r['website'])})")
    return u
nd = na = nx = 0
lim = datetime.date.today() + datetime.timedelta(days=730)
for i, r in N.items():
    p = O.get(i)
    if p is None:
        na += 1; u = source(i, r)
        if not r["dateConfirmed"]: err.append(f"{i} : course ajoutée sans date confirmée")
        res.append(f"Ajout : {r['name']}, {r['city']}, {r['date']} ({u})")
    elif p != r:
        if p["date"] != r["date"]:
            nd += 1; u = source(i, r)
            if r["date"] < datetime.date.today().isoformat(): err.append(f"{i} : nouvelle date déjà passée")
            res.append(f"Date : {r['name']}, {p['date']} → {r['date']}{'' if r['dateConfirmed'] else ' (à confirmer)'} ({u})")
        elif r["dateConfirmed"] and not p["dateConfirmed"]: nx += 1; res.append(f"Confirmée : {r['name']}, {r['date']} ({source(i, r)})")
        elif p["dateConfirmed"] and not r["dateConfirmed"]: nx += 1; res.append(f"Repassée à confirmer : {r['name']}")
        d = [k for k in ("name", "city", "country", "website", "disciplineRaw", "formatId") if p[k] != r[k]]
        if d: nx += 1; res.append(f"Fiche : {p['name']}, " + ", ".join(f"{k} « {p[k]} » → « {r[k]} »" for k in d))
    if r["date"] > lim.isoformat() and p != r: err.append(f"{i} : date trop lointaine")
if nd > MAX_DATES or na > MAX_AJOUTS or nx > MAX_AUTRES: err.append(f"trop de changements d'un coup ({nd} dates, {na} ajouts, {nx} autres) : à relire par Samuel")

# Matériel
if set(mat) != {"version", "groupsets", "tires"} or mat["version"] != 1: err.append("materiel.json : en-tête faux")
else:
    for k, types in (("groupsets", {"brand": str, "name": str, "speeds": int, "electronic": bool}), ("tires", {"brand": str, "name": str})):
        cle = lambda e: f"{e['brand']} {e['name']}"
        if any(set(e) != set(types) or any(type(e[c]) is not t for c, t in types.items()) for e in mat[k]): err.append(f"materiel.json : {k} mal formé"); continue
        A, B = {cle(e): e for e in omat[k]}, {cle(e): e for e in mat[k]}
        if len(B) != len(mat[k]): err.append(f"materiel.json : doublon dans {k}")
        if set(A) - set(B): err.append("matériel effacé : " + ", ".join(sorted(set(A) - set(B))))
        if k == "groupsets" and any(not 7 <= e["speeds"] <= 14 for e in mat[k]): err.append("materiel.json : nombre de vitesses invraisemblable")
        ch = [c for c in B if A.get(c) != B[c]]
        if len(ch) > 15: err.append(f"trop de changements dans {k}")
        for c in ch:
            if not url_ok(src.get(c)): err.append(f"{c} : pas de source officielle")
            res.append(f"Matériel {'ajouté' if c not in A else 'corrigé'} : {c} ({src.get(c, '?')})")

autres = [f for f in subprocess.run(["git", "diff", "--name-only", o.base], capture_output=True, text=True, check=True).stdout.split("\n") if f and f not in ("courses.json", "materiel.json")]
if autres: err.append("autres fichiers modifiés : " + ", ".join(autres[:10]))

print(f"{len(N)} courses, {sum(r['dateConfirmed'] for r in N.values())} dates confirmées ; {nd} dates changées, {na} ajouts, {nx} autres changements")
print("\n".join("- " + x for x in res) or "Aucun changement.")
if err: print("\nREFUSÉ :\n- " + "\n- ".join(err)); sys.exit(1)
print("\nCONTRÔLE OK")
