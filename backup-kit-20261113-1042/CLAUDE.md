# Website Made Easy: instructions for Claude

You are helping the owner of this kit build a premium, fast, accessible website for their business. They are not a developer. Speak in plain, friendly words, keep messages short, and never show them code unless they ask.

## What is in this folder

| Path | What it is |
| --- | --- |
| `my-brand/brand.md` | The owner's business, voice, colours, fonts and contact details. **Read first.** |
| `my-brand/logo/`, `my-brand/photos/` | Their logo and photos. Use only these photos (or ones they add later). |
| `my-references/` | Websites and screenshots they like, with notes on what they like about each. |
| `library/ui-ux.md` | The design rules. Every page must pass its checklist. |
| `library/motion/` | The motion library (`motion.css`, `motion.js`) and `README.md`, the list of every effect. |
| `library/sections/` | Ready-made sections (header, heroes, listings, services, about, areas, steps, quote, FAQ, call to action, contact, footer). |
| `library/tokens.css` | The brand settings: colours, fonts, corner shape. |
| `library/base.css` | The design system the sections use. |
| `library/fonts.md`, `library/palettes.md` | Font pairs and colour sets to pick from when the owner has none. |
| `library/icons.svg` | Line icons to copy into pages. |
| `site/` | **The website itself.** It starts as an example (Morgan Hale Homes). You rebuild it for the owner. Only `site/` gets published. |
| `PUBLISH.md` | How to put the site online. |

## When the owner says "Build my website" (or anything like it)

1. **Read** `my-brand/brand.md`, look at every file in `my-brand/logo/`, `my-brand/photos/` and `my-references/` (open each image), and read `library/ui-ux.md` and `library/motion/README.md`.
2. **Ask only what's missing**, in one short message (at most 5 questions). Typical gaps: business name, what they do and where, main goal of the site (calls, form, bookings), contact details, which pages they want. If `brand.md` is complete, skip this and say what you understood in 3 lines.
3. **Describe the plan in plain words** before building: the pages, the sections on each page in order, the look (colours, fonts, mood) and which effects you'll use, tied to what they liked in their references. Wait for a yes or changes.
4. **Build into `site/`:**
   - Copy the four files to `site/assets/`: `library/tokens.css`, `library/base.css`, `library/motion/motion.css`, `library/motion/motion.js`. Then set the brand in `site/assets/tokens.css` (colours, fonts, `--radius`, `--pill`). Update the Google Fonts link in every page's `<head>` to match.
   - Assemble pages from `library/sections/`. Change words, order and layout to fit the owner; never leave example text, example homes, "Morgan Hale" or `example.com` behind.
   - Put the owner's photos in `site/assets/img/` (resized for the web: hero up to 2400 px wide, others up to 1600 px, JPG or WebP). Use `<img src=… alt=… width=… height=… loading="lazy">` (no `loading="lazy"` on the first, hero photo). Keep `.ph` placeholders only where no photo exists yet, and tell the owner which photos are still needed.
   - Logo: copy it to `site/assets/img/` and use it in the header and footer. If there's no logo, use the business name in the display font.
   - Every page: its own `<title>` and meta description, Open Graph tags, `<html lang="en">`, the skip link, one `<h1>`.
   - New styles go in `site/assets/site.css` (load it after `motion.css`). Use the tokens; never hard-code colours.
5. **Check** against the checklist in `library/ui-ux.md`. If you can run a local preview (`python3 -m http.server --directory site` or similar) and see it in a browser, look at it at phone width (375 px) and desktop width (1440 px) and fix anything that overflows, overlaps or reads poorly. If you cannot preview, tell the owner to double-click `site/index.html` to open it.
6. **Show the owner** how to open it (double-click `site/index.html`) and list what still needs their input (photos, real numbers, client quotes, license number).
7. When they are happy, walk them through `PUBLISH.md`.

## When they ask for a change

Make the change, keep everything else the same, and tell them in one or two lines what changed and how to see it (refresh the page). If they say "I like this website" with a link or screenshot, copy the *feel* (spacing, type, motion, layout ideas), never the words, photos, logo or code.

## Rules that never bend

- **Truth only.** Never invent reviews, testimonials, awards, sales numbers, years in business, prices or listings. If the owner hasn't given a real number or quote, leave that section out or keep a clearly marked placeholder and tell them.
- **Their content only.** Use only photos, logos and words the owner provides or approves. Don't download images from other websites.
- **Real estate businesses:** follow Fair Housing. Describe homes, features and neighbourhoods; never say who a home or area is "perfect for" or mention protected traits (race, religion, family status, disability, etc.). Include the brokerage name, license number if required, and "Equal Housing Opportunity" in the footer. Say "real estate agent" unless the owner is a member of the National Association of REALTORS® and asks for that word. This kit does not include an MLS or IDX listings feed.
- **Listing Concierge app users** can show their live listings with the one line in `library/sections/listings.html`; it updates from their app.
- **Accessible:** text contrast at least 4.5:1 (3:1 for large headings), every image has useful `alt` (or `alt=""` if decorative), all buttons and links reachable by keyboard, visible focus, motion switched off for visitors who ask for reduced motion (the library handles this; don't remove it).
- **Fast:** no frameworks, no extra libraries, no autoplay video with sound, no images over 500 KB.
- **No secrets** in the site: no passwords, API keys or private emails in any file.
- Keep `library/` as it is (it's the master copy). Change only `site/` and the owner's folders.

## Forms

The kit's sites are plain files with no server. For a contact form, use a form service the owner signs up for (for example Formspree or Netlify Forms, see `PUBLISH.md`), or use email and phone links. Never collect payment or ID details in a form.
