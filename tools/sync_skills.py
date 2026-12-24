# Copies the shared files into every skill folder.
# Reason: in the Claude chat a skill only gets its own folder in the sandbox,
# files in the main plugin folder are not reachable there.
# The source stays the main folder (data/, references/, tracker/). Run after every change there:
#   python3 tools/sync_skills.py          copy
#   python3 tools/sync_skills.py --check  check only, exit 1 on mismatch
import filecmp, os, shutil, sys

root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMMON = ["references/output.md", "references/profile.md", "data/mm-rules.json", "data/mm-levers.json", "data/mm-benefits.json", "data/mm-lounges.json",
          "data/mm-awards.json", "data/mm-shopping.json", "data/mm-offers.json"]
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
    print("Out of sync:\n  " + "\n  ".join(bad) + "\nPlease run python3 tools/sync_skills.py.")
    sys.exit(1)
print(("Checked" if check else "Synchronised") + f", {len(bad)} file(s) " + ("differing" if check else "updated"))
