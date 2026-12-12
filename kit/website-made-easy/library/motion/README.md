# Motion library

All 37 effects, numbered like the motion menu (`menus/motion-menu.html`). Every effect is switched on with a `data-` attribute or a class. No code to write.
Load both files on every page (they're already in the starter site):

```html
<link rel="stylesheet" href="assets/motion.css">   <!-- in <head>, after base.css -->
<script src="assets/motion.js"></script>             <!-- just before </body> -->
```

Visitors who turn on "reduce motion" on their phone or computer see everything still and fully visible. Phones never get mouse-only effects.

## On scroll (play once, when the element comes into view)

| Effect | How | Good for |
| --- | --- | --- |
| Rise in | `data-reveal` (or `data-reveal="up"`) | Any block: text, cards, photos |
| Soft focus | `data-reveal="blur"` | Hero text, quotes |
| Fade only | `data-reveal="fade"` | Quiet details |
| Slide from side | `data-reveal="left"` / `"right"` | Two-column layouts |
| Grow in | `data-reveal="scale"` | Call-to-action panels |
| Photo unveil | `data-reveal="clip"` | Portraits, feature photos (opens from top to bottom) |
| One after another | `data-stagger` on the parent (`data-stagger="0.12"` = gap in seconds) | Card grids, lists, stats |
| Letters rise | `data-split` | The hero name or a short headline (under 25 letters) |
| Words rise | `data-split="words"` | Section headings, one big sentence |
| Colour sweep | `<span data-sweep>words</span>` | One highlighted phrase in a heading |
| Count up | `<b data-count="140" data-suffix="+"></b>` (also `data-prefix="$"`, `data-duration="2"`) | Real numbers only |
| Line draws | `data-draw` on an `<svg>` | Signatures, underlines, icons |
| Delay | `style="--d:.2s"` on any of the above | Ordering things by hand |

## While scrolling

| Effect | How | Good for |
| --- | --- | --- |
| Slow photo (parallax) | `data-parallax="0.12"` (0.05 to 0.25) | Hero background, big photos. One or two per page |
| Progress bar | `<div data-progress></div>` right after `<body>` | Long pages |
| Header that tucks away | `data-header="hide"` on the header (`data-header` alone = only turns solid) | Every site |
| Endless row | `data-marquee` (`data-speed="36"` seconds per loop, `data-marquee="reverse"`) | Areas served, services, press names |

## On hover (mouse only)

| Effect | How | Good for |
| --- | --- | --- |
| Card lean | `data-tilt` (`data-tilt="4"` = gentler); add class `m-glow` for a soft light | Cards and tiles you can click |
| Magnetic button | `data-magnetic` (`data-magnetic="0.2"`) | The main button or two |
| Photo zoom | class `m-zoom` on the photo frame | Listing photos, project photos |
| Growing underline | class `m-line` on a link | Menu links, text links |

## Always on

| Effect | How |
| --- | --- |
| Gentle float | class `m-float` (a badge or a small photo) |
| Live dot | `<span class="m-pulse"></span>` ("New", "Open today") |
| Current year | `<span data-year></span>` in the footer |
| Phone menu | `data-menu-toggle` on the button, `data-menu` on the menu panel |

## Sliders and galleries

| Effect | How | Good for |
| --- | --- | --- |
| M29 Image slider | `<div data-slider data-autoplay="5" aria-label="Kitchen photos">` with one child per slide (leave out `data-autoplay` for manual only). Arrows, dots, swipe and arrow keys are added for you. | Listing or project photos |
| M30 Before and after | `<div data-compare data-before="Before" data-after="After">` with two images inside: before first, after second. | Renovations, makeovers, staging |
| M31 Quote rotator | `<div data-rotate data-interval="6">` with one child per quote. Pauses on hover; dots added for you. | Several real reviews |
| M32 Swipe gallery | class `m-snap` on a row of cards (`--snap-w` sets card width) | Areas, products, team on phones |

## Floating and always on (more)

| Effect | How | Good for |
| --- | --- | --- |
| M25 Floating shapes | `<div class="m-blobs"><i></i><i></i><i></i></div>` as the first thing inside a section with `position: relative` | Hero or CTA backgrounds |
| M26 Slow zoom | class `m-kenburns` on a photo frame | A hero photo that should feel alive |
| M27 Rotating words | `<span data-words="buy|sell|invest" data-interval="2.4">buy</span>` | Headlines for several audiences |
| M35 Shine button | class `m-shine` on the main button | The one main action |
| M36 Orbiting icons | `<div class="m-orbit" style="--orbit-r:120px">` with a centre element and `<div class="m-sat"><span>★</span></div>` for each icon | Around a headshot or logo |
| M37 Moving gradient text | class `m-gradient` | One word in a hero or footer |
| Drifting float | class `m-float-x` (sideways drift, M21 variant) | Decorative shapes, badges |

## More while scrolling

| Effect | How | Good for |
| --- | --- | --- |
| M28 Marker highlight | `<mark data-mark>words</mark>` | One key phrase |
| M33 Stacking cards | `data-stack` on the parent; each child sticks and stacks (`--stack-top` sets the gap from the top) | Process steps, services |
| M34 Words light up | `<p data-scrub>One big sentence.</p>` | A statement section |

## Recipes

**Premium hero:** `.hero-photo` with `data-parallax="0.12"` on the photo, `data-split` on the name, `data-reveal="blur"` on the sentence and buttons.

**Section heading:** `<span class="label" data-reveal>About</span>` then `<h2 data-split="words">Short heading <span data-sweep>with a highlight.</span></h2>`.

**Card grid:** `data-stagger` on the grid, `data-tilt` and class `m-glow` on each card.

**Numbers:** `data-stagger` on `.stats`, `data-count` on each number. Only real numbers.

## Don'ts

- Don't split long paragraphs into letters.
- Don't use more than two parallax elements per page.
- Don't put tilt on things you can't click.
- Don't remove the reduced-motion part of `motion.css`.
- Sliders and rotators that play by themselves pause on hover and never autoplay for visitors who reduce motion. Keep at most one autoplaying element per screen.
