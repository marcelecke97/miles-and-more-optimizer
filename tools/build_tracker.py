# Writes data/mm-levers.json into tracker/index.html (between the LEVERS markers).
import json, os, re
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
data = json.load(open(os.path.join(root, "data", "mm-levers.json")))
blob = json.dumps({"levers": data["levers"]}, ensure_ascii=False).replace("</", "<\\/")
p = os.path.join(root, "tracker", "index.html")
html = open(p).read()
new = '<!--LEVERS-START--><script id="levers-data" type="application/json">' + blob + '</script><!--LEVERS-END-->'
html, k = re.subn(r"<!--LEVERS-START-->.*?<!--LEVERS-END-->", lambda m: new, html, flags=re.S)
assert k == 1, "Marker missing"
open(p, "w").write(html)
print("tracker updated,", len(data["levers"]), "levers")
