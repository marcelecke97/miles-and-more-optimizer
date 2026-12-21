# Kopiert die gemeinsamen Dateien in jeden Skill-Ordner.
# Grund: Im Claude-Chat bekommt ein Skill nur seinen eigenen Ordner in die Sandbox,
# Dateien im Hauptordner des Plugins sind dort nicht erreichbar.
# Quelle bleibt der Hauptordner (data/, references/, tracker/). Nach jeder Änderung dort ausführen:
#   python3 tools/sync_skills.py          kopieren
#   python3 tools/sync_skills.py --check  nur prüfen, Exit 1 bei Abweichung
import filecmp, os, shutil, sys

root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMMON = ["references/output.md", "references/profile.md", "data/mm-rules.json", "data/mm-levers.json"]
EXTRA = {"mm-setup": [("tracker/index.html", "assets/cockpit.html")]}

check = "--check" in sys.argv
bad = []
for skill in sorted(os.listdir(os.path.join(root, "skills"))):
    sdir = os.path.join(root, "skills", skill)
    if not os.path.isfile(os.path.join(sdir, "SKILL.md")):
        continue
    pairs = [(p, p) for p in COMMON] + EXTRA.get(skill, [])
    for src, dst in pairs:
        s, d = os.path.join(root, src), os.path.join(sdir, dst)
        if os.path.exists(d) and filecmp.cmp(s, d, shallow=False):
            continue
        bad.append(f"skills/{skill}/{dst}")
        if not check:
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copyfile(s, d)

if check and bad:
    print("Nicht synchron:\n  " + "\n  ".join(bad) + "\nBitte python3 tools/sync_skills.py ausführen.")
    sys.exit(1)
print(("Geprüft" if check else "Synchronisiert") + f", {len(bad)} Datei(en) " + ("abweichend" if check else "aktualisiert"))
