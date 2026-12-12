# Website Made Easy

**The kit for freelancers who build premium websites for their clients with Claude.** Sold on its own, delivered as one download through a link that works once.

By Tee Marquez · Listing Concierge

## What the buyer gets (one zip, about 92 KB)

| Folder or file | What it is |
| --- | --- |
| `START HERE.md` | Set up once, then 5 steps per client: New client → send intake → add brand → "Build the website for <client>" → review and publish. |
| `CLAUDE.md` | Claude's instructions: the commands (New client, Plan, Build, Check, Publish), how to turn intake answers into words, the rules (truth only, client's photos only, Fair Housing, regulated industries, accessibility, speed). Claude Code reads it automatically. |
| `menus/motion-menu.html` | **Motion menu:** all 37 effects playing live (M01 to M37): reveals, sliders, before/after, quote rotator, floating shapes, orbiting icons and more. Each card says exactly what moves, replays itself, and has a Slow-motion switch, the code to copy and recipes. |
| `menus/website-anatomy.html` | **Parts of a website:** a clickable drawing of a page with 18 numbered parts (header, hero, CTA, trust bar…), what each is called, what it does and what makes it work, plus 10 parts you can't see (title, meta, favicon, domain, SSL…). Text version in `guides/website-anatomy.md`. |
| `intake/client-intake.html` | **Client questionnaire:** 51 questions in 7 sections, including a full section on the client's customers (their goals, problems, worries, questions, own words, why they choose the client). Works offline as one file the freelancer emails to clients; saves as they type; downloads the answers as a file for the client's folder. `client-intake.md` is the same questions as text. |
| `guides/trust-builders.md` | The trust ladder, 20 trust builders with where each goes and what to watch out for, and how intake answers become trust. |
| `guides/industry-playbooks.md` | 9 industries: real estate, coach, clinic, salon, trades, restaurant, creative, legal/finance, shop. Main job, customer goals and worries, sections in order, trust, look, motion picks, rules. |
| `guides/freelancer-process.md` | The 7-step project process, what to agree in writing, discovery-call questions, writing words that work, handling changes, handover note, care plans. |
| `library/` | Motion library, 17 sections, design rules and checklist, tokens, 7 font pairs, 8 colour sets, 24 icons. |
| `clients/_template/` | The folder Claude copies for each new client: `brand/`, `references/`, `site/`. |
| `clients/example-morgan-hale/` | A finished example site. |
| `PUBLISH.md` | Publishing in the client's own Netlify or Cloudflare account, forms, domains. |
| `LICENSE.md` | Build sites for your clients and charge for them; don't resell the kit. (Draft: have it checked before selling.) |

Sites are plain HTML, CSS and JavaScript: nothing to install besides Claude.

## Videos

Scripts for 9 walkthrough videos (about 35 minutes) are in `docs/walkthrough-scripts.md`. Record them, upload them unlisted, then add the links under "Watch first" in `kit/website-made-easy/START HERE.md` and repack.

## Selling and sending it

1. **Edit the kit** in `kit/website-made-easy/` (never in `dist/`). The anatomy page and the intake form are generated: change `tools/build-anatomy.py` or `tools/build-intake.py` (and their templates), then run them with `python3`.
2. **Pack and upload the standard kit** (after any change):
   ```
   "/Users/Shared/Website Made Easy/tools/pack-kit.sh"
   cd "/Users/Shared/Listing Concierge App/listingconcierge" && tools/website-kit.sh upload-kit
   ```
3. **For each buyer, make a link:** `tools/website-kit.sh add "Jane Doe"`. Send the link it prints (`listingconcierge.app/website-kit#<code>`). It downloads once, then shows "This link has been used".
4. **Optional, a buyer's own kit** (for example with a client folder you prepared for them): put it in `buyers/<buyer>/clients/<client>/`, then
   ```
   "/Users/Shared/Website Made Easy/tools/pack-kit.sh" <buyer>
   tools/website-kit.sh attach-kit <code> "/Users/Shared/Website Made Easy/buyers/<buyer>/website-made-easy.zip"
   ```
5. **Download failed or file lost:** `tools/website-kit.sh reset <code>` (takes up to a minute). `list` shows everyone; `off <code>` stops a link.

Codes and kits live in the same Cloudflare KV store as Edit Made Easy, under their own keys (`scode:`, `sitekit:`, `sitekit`), so the two products never mix.

## Not done yet

- Record the walkthrough videos and add their links.
- Payment: links are made by hand after someone pays. A checkout (for example Stripe) that sends links automatically is a next step.
- A sales page for the kit.
- A test build of a real client site with the kit.
- Have the license checked.
