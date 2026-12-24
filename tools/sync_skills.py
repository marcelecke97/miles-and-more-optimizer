# Copies the shared files into every skill folder.
# Reason: in the Claude chat a skill only gets its own folder in the sandbox,
# files in the main plugin folder are not reachable there.
# The source stays the main folder (data/, references/, tracker/). Run after every change there:
#   python3 tools/sync_skills.py          copy
#   python3 tools/sync_skills.py --check  check only, exit 1 on mismatch
# Also stamps the version from .claude-plugin/plugin.json into the cockpit, /mmupdate compares it.
import filecmp, json, os, re, shutil, sys

root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMMON = ["references/output.md", "references/profile.md", "data/mm-rules.json", "data/mm-levers.json", "data/mm-benefits.json", "data/mm-lounges.json",
          "data/mm-awards.json", "data/mm-shopping.json", "data/mm-offers.json"]
EXTRA = {"mm-setup": [("tracker/index.html", "assets/cockpit.html"), ("CHANGELOG.md", "references/changelog.md")]}

check = "--check" in sys.argv
bad = []

version = json.load(open(os.path.join(root, ".claude-plugin", "plugin.json"), encoding="utf-8"))["version"]
page = os.path.join(root, "tracker", "index.html")
html = open(page, encoding="utf-8").read()
stamped, n = re.subn(r'(<meta name="mm-cockpit-version" content=")[^"]*', lambda m: m.group(1) + version, html)
assert n == 1, "Version tag missing in tracker/index.html"
if stamped != html:
    bad.append("tracker/index.html (version)")
    if not check:
        open(page, "w", encoding="utf-8").write(stamped)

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
