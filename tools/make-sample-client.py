# Makes clients/sample-bayside-bakery: a made-up bakery with a fully answered intake, brand sheet and references,
# so buyers (and demos) can see exactly what a ready client folder looks like. The answers file uses the same
# format the intake form downloads.
import os, sys, runpy, datetime, json
HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(HERE, "..", "kit", "website-made-easy")
SECTIONS = runpy.run_path(os.path.join(HERE, "build-intake.py"))["SECTIONS"]
C = os.path.join(K, "clients", "sample-bayside-bakery")

A = json.load(open(os.path.join(HERE, "sample-bayside-answers.json")))

keys = [q[0] for s in SECTIONS for q in s[3]]
missing = [k for k in keys if k not in A]
assert not missing, missing
labels = {q[0]: q[1] for s in SECTIONS for q in s[3]}

out = ["# Intake answers: Bayside Bakery", "",
       "SAMPLE CLIENT: Bayside Bakery, Rosa Delgado and every detail below are made up to show how the kit works. Nothing here is a real business, review or award.", "",
       "Filled in November 13, 2026", ""]
for sid, title, why, qs in SECTIONS:
    out += ["## " + title, ""]
    for k, *_ in qs:
        out += ["**" + labels[k] + "**", "", A[k] if A[k] else "_(not answered)_", ""]

for d in ["brand/logo", "brand/photos", "references/screenshots", "site/assets"]:
    os.makedirs(os.path.join(C, d), exist_ok=True)
open(os.path.join(C, "intake-answers-bayside-bakery.md"), "w").write("\n".join(out))

open(os.path.join(C, "brand", "brand.md"), "w").write("""# Brand sheet: Bayside Bakery (sample client)

Made-up business for demonstrations. Main details are in `intake-answers-bayside-bakery.md`.

- Business name: Bayside Bakery
- Colours: cream #F6EFE4 (page), cocoa #3B2A20 (brand, text), terracotta #C1663A (accent)
- Fonts: none yet. Suggested: Warm and friendly pair (Fraunces + Instrument Sans) from library/fonts.md
- Logo: none. Use "Bayside Bakery" in the heading font.
- Feel: warm, friendly, earthy, classic
- Things to avoid: neon, cold grey, chain-store feel, stock photos
- Voice: warm, simple, a little playful ("Bread's out of the oven by 7.")
- Words they always use: from scratch, small batch, fresh every morning
- Words they never use: artisanal, premium, world-class
- Notes from the discovery call: custom cake enquiries are the money maker; the site should make ordering feel easy and show prices "from". Hours and address must be easy to find on a phone.
""")
open(os.path.join(C, "brand", "photos", "PHOTOS NEEDED.md"), "w").write("""# Photos needed for the Bayside Bakery sample

Name the files exactly like this and drop them in this folder. Landscape = wider than tall. Send the biggest size you have.
Use photos you own or free-to-use stock (for example Unsplash or Pexels), with no other bakery's name or logo visible.

| File name | What it shows | Shape | Used in |
| --- | --- | --- | --- |
| hero.jpg | Bread and pastries on a counter or wooden table, warm morning light | Landscape, at least 2400 px wide | Top of the page |
| baker.jpg | A baker at work (hands in dough, or smiling in the kitchen) | Portrait (taller than wide) | About section |
| cake-wedding.jpg | A tiered wedding cake | Square or portrait | Custom cakes |
| cake-birthday.jpg | A colourful birthday cake | Square or portrait | Custom cakes |
| cake-celebration.jpg | Another celebration cake (floral, drip, or simple and elegant) | Square or portrait | Custom cakes |
| bread.jpg | Sourdough loaves | Landscape or square | Menu |
| pastries.jpg | Croissants or a pastry box | Landscape or square | Menu |
| shop.jpg | A bakery shop front or cosy interior | Landscape | Visit us |

Nice to have: coffee.jpg (a coffee with a pastry), detail.jpg (flour, dough, a close-up), tasting.jpg (cake slices for a tasting).
""")
open(os.path.join(C, "references", "references.md"), "w").write("""# Websites the client likes (sample)

| Website or screenshot | What they like about it |
| --- | --- |
| A café site with huge food photos | The food fills the screen; cream background; big friendly headings |
| A florist site | Simple service cards with a "from" price |
| A small hotel site | Words fade in slowly as you scroll; calm, not flashy |

Add screenshots of sites with this feel to `screenshots/` (optional for the sample).

## Things they don't want

Neon, cold grey, pop-ups, a chain-store feel.
""")
open(os.path.join(C, "site", "README.md"), "w").write("# Bayside Bakery website (sample)\n\nSay \"Build the website for sample-bayside-bakery\" and Claude builds it here.\n")
print("sample client ready:", os.path.relpath(C, K))
