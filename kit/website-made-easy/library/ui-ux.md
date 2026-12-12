# Premium UI/UX rules

What makes a site feel premium is restraint: big confident type, generous space, few colours, real photos, and motion that guides the eye instead of showing off. Every page built with this kit follows these rules and passes the checklist at the end.

**Start with `library/premium-standard.md`:** the art direction, the banned AI-slop list and the Premium review. These rules below are the details.

## 1. Layout and space

- One container width (`.wrap`, 1280 px max) and one narrow width for reading (`.wrap--narrow`, 820 px).
- Spacing comes from the 8-point scale (`--s1` to `--s8`). Sections use `.section` (big, even breathing room). Never squeeze sections together to "fit more in".
- One idea per section. If a section needs two headings, it's two sections.
- Alternate rhythm: a light section, then a dark or brand section, then light. Don't stack three dark sections.
- Left-align body text. Centre only short headings and single lines.
- On phones (375 px) everything stacks to one column, with 16 px side margins and nothing sideways-scrolling.

## 2. Type

- Two fonts at most: one for headings (`--font-display`), one for text (`--font-body`). Often one font is enough.
- Headings are big and tight: use `.d-xl` (hero name), `h1`, `h2`, `h3` as set in `base.css`. Don't invent sizes.
- Body text 17 px or more, line length 50 to 75 characters (`.lede` and `.wrap--narrow` handle this).
- Labels (`.label`) above headings set context in a few words: "About", "Homes", "How it works".
- Write short. Headlines under 8 words. Paragraphs under 3 sentences. Buttons say what happens: "Book a call", "See homes".

## 3. Colour

- One brand colour, one accent, neutrals. The accent is for small touches only: a highlighted word, a line, a dot.
- Text on backgrounds must reach contrast 4.5:1 (large headings 3:1). Set `--brand-ink` to white or near-black, whichever reads better on the brand colour.
- Never put body text on a busy photo without a dark gradient behind it (`.hero-photo` has one).

## 4. Photos

- Real photos beat everything. One great photo is better than five average ones.
- Same mood throughout: similar light and colour temperature.
- Crop with intent: `object-fit: cover` in a frame with a fixed shape (`.frame` with an `aspect-ratio`).
- Faces look into the page, not off the edge.
- Never use another website's photos.

## 5. Buttons and links

- One main action per screen (filled `.btn`), at most one secondary (`.btn--line`).
- Buttons are at least 48 px tall and easy to tap. The round arrow turns on hover.
- The same action has the same words everywhere ("Book a call" is never also "Schedule a consult").

## 6. Motion (see `library/motion/README.md`)

- Motion explains order: headings rise, then text, then the buttons. It never blocks reading.
- Use **one hero effect per page** (letters rising on the name, or the photo moving slowly) and quiet reveals elsewhere.
- Reveals: `data-reveal` on blocks, `data-stagger` on groups of cards, `data-split="words"` on section headings. Avoid splitting long paragraphs.
- Hover effects (`data-tilt`, `data-magnetic`) only on things you can click, and only a few per page.
- Durations stay between 0.4 s and 1.4 s. Nothing flashes, spins or bounces.
- Reduced motion is always respected. Never remove that part of the library.

## 7. Trust and clarity

- Within 5 seconds a visitor should know: who you are, what you do, where, and what to do next.
- Show a real face (headshot) on the home page.
- Contact details in the footer on every page. Phone and email are links (`tel:`, `mailto:`).
- Real estate: brokerage, license number where required, "Equal Housing Opportunity" in the footer.
- Only true claims. No made-up numbers or reviews.

## 8. Speed and basics

- No frameworks or extra libraries. Images resized (under 500 KB each, hero under 800 KB).
- Every page: unique `<title>` and description, Open Graph tags, `lang="en"`, one `h1`, headings in order (h1, h2, h3).
- Every image has `alt` text that says what's in it, or `alt=""` if it's decoration.
- Links to other websites open in the same tab unless it's a booking or map link.

## Checklist before showing the client

- [ ] Premium review in `library/premium-standard.md`: all twelve checks score 2, nothing from the banned list.

- [ ] No example text, example homes, "Morgan Hale" or `example.com` left anywhere.
- [ ] At 375 px wide: no sideways scrolling, no text overlapping, buttons easy to tap, menu opens and closes.
- [ ] At 1440 px wide: nothing stretched too wide, photos sharp.
- [ ] Headings in order, one `h1` per page, every image has `alt`.
- [ ] Text contrast passes (check light text on photos and on the brand colour).
- [ ] Keyboard: Tab through the page, focus is visible, the skip link works.
- [ ] Turn on "reduce motion" (or trust the library): everything is visible and still.
- [ ] Every link and button goes somewhere real; phone and email links work.
- [ ] Only real numbers, quotes and photos. Placeholders that remain are listed for the client.
- [ ] Footer: contact details, socials, legal lines, current year.
