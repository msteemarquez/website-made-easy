# Builds guides/step-by-step.html (tick-box checklist) and guides/step-by-step.md from one list.
import html, os, re
K = os.path.join(os.path.dirname(__file__), "..", "kit", "website-made-easy")
def esc(s): return html.escape(s, quote=True)

# (phase title, intro, [(step, details)])  `code` and **bold** allowed in details
PHASES = [
 ("Part 1. Download and set up", "Once, about 20 minutes.", [
  ("Open your download link", "Open the link from your purchase email and tap **Download the kit**. The link works **one time**, so let the download finish before closing the page."),
  ("Keep the zip safe", "Save `website-made-easy.zip` somewhere you'll find it, and keep a copy as a backup (for example in iCloud Drive, Google Drive or Dropbox)."),
  ("Unzip it", "Double-click the zip. You get a folder called **website-made-easy**."),
  ("Move the folder to Documents", "Drag **website-made-easy** into your Documents folder. This is your workspace for every client from now on."),
  ("Get Claude", "Go to claude.ai/download and install the **Claude desktop app** (or Claude Code in the terminal). You need a Claude plan that includes Claude Code."),
  ("Sign in", "Open the app and sign in to your Claude account."),
  ("Open the kit in Claude", "In the desktop app, open the **Code** tab and choose the **website-made-easy** folder. (Terminal: go into the folder and type `claude`.)"),
  ("Check Claude can see the kit", "Type: `What's in this kit?` Claude should describe the menus, intake, guides, library and clients."),
 ]),
 ("Part 2. Learn the kit", "About 30 minutes. Do this before your first client.", [
  ("Read START HERE", "Open `START HERE.md` in the kit folder."),
  ("Look at the example site", "Double-click `clients/example-morgan-hale/site/index.html`. Scroll slowly to see the motion."),
  ("Explore the motion menu", "Open `menus/motion-menu.html`. Turn on **Slow motion** and note the numbers of effects you like (M01 to M37)."),
  ("Learn the parts of a website", "Open `menus/website-anatomy.html` and tap each part. Use these names with clients and Claude."),
  ("Read the premium standard", "Open `library/premium-standard.md`. It's what every site must pass, and what Claude checks before showing you anything."),
  ("See a finished intake", "Open `intake/client-intake.html#sample` to see the bakery's answers in the questionnaire."),
  ("Practise with the bakery", "Tell Claude: `Build the website for sample-bayside-bakery`. Watch it plan, build and run the Premium review. Then try a change: `Make the hero headline shorter.`"),
  ("Skim the guides", "`guides/trust-builders.md`, `guides/industry-playbooks.md` and `guides/freelancer-process.md`. You'll use them on every project."),
 ]),
 ("Part 3. Win and start a client", "For each new client.", [
  ("Hold the discovery call", "20 to 30 minutes. Ask the questions in `guides/freelancer-process.md`: the one thing the site should do, their best customer, their customers' worries, sites they like, deadline."),
  ("Agree the project in writing", "What's included (pages, rounds of changes, who writes the words, who provides photos), timeline, price and deposit. The client owns their domain and hosting."),
  ("Create the client folder", "Tell Claude: `New client: <business name>`. A folder appears in `clients/`."),
  ("Send the questionnaire", "Email `intake/client-intake.html` to your client, or fill it in together on a call. They tap **Download answers** and send you the file."),
  ("File the answers", "Put the `intake-answers-….md` file into the client's folder."),
  ("Collect the brand", "Logo into `brand/logo/`, photos into `brand/photos/` (only photos they own), and any brand notes into `brand/brand.md`."),
  ("Collect sites they like", "Links and what they like about each in `references/references.md`; screenshots into `references/screenshots/`."),
 ]),
 ("Part 4. Plan and build", "Usually one sitting.", [
  ("Ask for the plan", "Tell Claude: `Plan the website for <client>`. You get the art direction, pages, sections in order, motion picks, trust builders and how the customers' goals shape the words."),
  ("Approve or adjust the plan", "Change anything you like (\"use the salon playbook\", \"add M29 for the gallery\"), then send the plan to your client to approve."),
  ("Build it", "Tell Claude: `Build the website for <client>`."),
  ("Check the Premium review", "Claude scores the site on 12 checks and fixes anything below perfect. Ask `Premium review <client>` any time to see the scores."),
  ("Look at it yourself", "Double-click `clients/<client>/site/index.html`. Scroll the whole page on your computer, then make the window narrow to see the phone layout."),
  ("List what's still needed", "Claude tells you which real photos, reviews, numbers or license details are missing. Ask your client for them."),
 ]),
 ("Part 5. Review with your client", "Two rounds of changes is a good standard.", [
  ("Option A: show it on a video call", "Open `clients/<client>/site/index.html` in Chrome or Safari, then start your Zoom or Google Meet call and choose **Share screen** → that browser window. Scroll slowly so the client sees the motion. To show the phone version, make the window narrow, or open it on your phone and share that screen."),
  ("Option B: send a preview link", "Tell Claude: `Prepare a preview of <client>'s site`. It adds a hidden \"don't show on Google\" tag to every page. Then upload the `site` folder the same way as the \"Create the account\" and \"Upload the site folder\" steps in Part 6 (Cloudflare, name it for example `bayside-preview`) and send the client the pages.dev address. Anyone with the link can open it, but it isn't listed anywhere and search engines skip it."),
  ("Collect feedback on the preview", "Ask the client to send all their changes in one message, using the part names from the anatomy guide (\"hero\", \"FAQ\", \"footer\")."),
  ("Make the changes", "Paste the list to Claude: `Here's my client's feedback: …`. Refresh the page to check each one."),
  ("Second round, then sign-off", "Repeat once more if needed, then get the client's written OK to launch."),
  ("Run the final checklist", "Tell Claude: `Run the final checklist for <client>`. It runs the Premium review and the design checklist and fixes what it can."),
 ]),
 ("Part 6. Launch", "About 15 minutes, plus waiting time for a domain.", [
  ("Open the Cloudflare guide", "Open `guides/host-on-cloudflare.html`. It has its own tick boxes for every click."),
  ("Create the account in the client's name", "Sign up at dash.cloudflare.com with the client (or have them add you as a member)."),
  ("Remove the preview tag", "If you made a preview, tell Claude: `Get <client>'s site ready for launch`. It removes the \"don't show on Google\" tag so the real site can be found."),
  ("Upload the site folder", "Workers & Pages → Create application → Drag and drop your files → name it → drag in `clients/<client>/site` → Deploy site."),
  ("Check the live site", "Open the pages.dev address on a phone and a computer. Test every button, link and the form."),
  ("Connect the domain", "Project → Custom domains → Set up a domain. Add both `name.com` and `www.name.com`. Follow the guide for where the domain was bought."),
  ("Set up the contact form", "Netlify Forms or Formspree (see `PUBLISH.md`), or keep phone, email and booking links. Send a test message."),
  ("Final look on the real address", "Padlock showing, photos loading, menu working on a phone, no example text anywhere."),
 ]),
 ("Part 7. Hand over and grow", "Finish well and earn more from each client.", [
  ("Send the handover note", "Use the note in `guides/freelancer-process.md`: the address, where the domain and hosting live (in the client's name), where enquiries go, how to ask for changes."),
  ("Collect the final payment", "As agreed in Part 3."),
  ("Ask for a review and permission to show it", "A short testimonial for your own website, and permission to show the site in your portfolio."),
  ("Offer a care plan", "Monthly updates, new photos or listings, seasonal refreshes, extra pages."),
  ("Back up the client folder", "Copy `clients/<client>` to your cloud drive. It holds everything needed to update the site later."),
  ("Next client", "Back to Part 3. Each one gets faster."),
 ]),
]

def md_inline(s): return s
def html_inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s

total = sum(len(p[2]) for p in PHASES)
# markdown
md = ["# Website Made Easy: step-by-step checklist", "", f"From your download link to a launched client website: {total} steps in 7 parts. The same list with tick boxes that remember your progress is in `guides/step-by-step.html`.", ""]
n = 0
for title, intro, steps in PHASES:
    md += [f"## {title}", "", f"_{intro}_", ""]
    for st, det in steps:
        n += 1; md.append(f"- [ ] **{n}. {st}.** {det}")
    md.append("")
open(os.path.join(K, "guides", "step-by-step.md"), "w").write("\n".join(md))

# html
body = ""; n = 0
for pi, (title, intro, steps) in enumerate(PHASES):
    items = ""
    for st, det in steps:
        n += 1
        items += f'<li><input type="checkbox" aria-label="Done: {esc(st)}"><div><b><span class="n">{n}</span>{esc(st)}</b><p>{html_inline(det)}</p></div></li>'
    body += f'<section class="part" id="part{pi+1}"><div class="ph-head"><h2>{esc(title)}</h2><span class="pc" data-part="{pi}"></span></div><p>{esc(intro)}</p><ol class="steps-list">{items}</ol></section>'
nav = "".join(f'<a href="#part{i+1}">{esc(t.split(". ",1)[1])}</a>' for i, (t, _, _) in enumerate(PHASES))
tpl = open(os.path.join(os.path.dirname(__file__), "checklist-template.html")).read()
open(os.path.join(K, "guides", "step-by-step.html"), "w").write(tpl.replace("{{BODY}}", body).replace("{{NAV}}", nav).replace("{{TOTAL}}", str(total)))
print("built", total, "steps")
