# Writes the data files into tracker/index.html, each between its own markers (LEVERS, BENEFITS, LOUNGES, AWARDS, SHOPPING, OFFERS).
import json, os, re

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
page = os.path.join(root, "tracker", "index.html")
html = open(page).read()


def load(name):
    return json.load(open(os.path.join(root, "data", name)))


def embed(marker, data):
    global html
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    new = f'<!--{marker}-START--><script id="{marker.lower()}-data" type="application/json">{blob}</script><!--{marker}-END-->'
    html, k = re.subn(rf"<!--{marker}-START-->.*?<!--{marker}-END-->", lambda m: new, html, flags=re.S)
    assert k == 1, f"Marker missing: {marker}"


levers, ben, lou, awards, shop, offers = (load(f"mm-{x}.json") for x in ("levers", "benefits", "lounges", "awards", "shopping", "offers"))
embed("LEVERS", {"levers": levers["levers"]})
embed("BENEFITS", {"benefits": ben["benefits"], "extra": ben["extra_benefits"]})
m = lou["_meta"]
embed("LOUNGES", {"checked": m["last_verified"], "access": m["access"], "fallback": m["fallback"], "star": m["star_alliance"], "airports": lou["airports"]})
m = {k: v for k, v in awards["_meta"].items() if k not in ("note", "trip", "confidence")}
embed("AWARDS", {"meta": m, "regions": awards["regions"], "airports": awards["airports"], "names": awards["names"]})
embed("SHOPPING", {"checked": shop["_meta"]["last_verified"], "card_rate": shop["card_rate"], "ways": shop["ways"], "categories": shop["categories"]})
embed("OFFERS", {"checked": offers["_meta"]["last_verified"], "offers": offers["offers"]})
open(page, "w").write(html)
print("tracker updated,", len(levers["levers"]), "levers,", len(ben["benefits"]), "benefits,", len(lou["airports"]), "airports with lounges,", len(awards["regions"]), "award regions,", len(shop["categories"]), "purchase categories,", len(offers["offers"]), "offers")
