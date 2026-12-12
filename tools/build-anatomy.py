# Builds menus/website-anatomy.html and guides/website-anatomy.md from one list, so they always match.
import html, os, sys
K = os.path.join(os.path.dirname(__file__), "..", "kit", "website-made-easy")
PARTS = [
 # (number, name, also called, what it is, what makes it work, kit section)
 ("1","Header","Top bar, navigation bar","The strip across the top with the logo, menu links and one button. It follows the visitor down the page.","Five links or fewer. One button for the main action. Stays readable over photos.","header"),
 ("2","Logo","Wordmark, brand mark","The business name or symbol, top left. Clicking it goes back to the home page.","Sharp file (SVG or large PNG). A text logo in the brand font is fine.","header"),
 ("3","Navigation","Menu, nav links","The links to the main pages or sections. On phones it folds into a menu button.","Plain words people expect: About, Services, Homes, Contact.","header"),
 ("4","Hero","Above the fold, banner","The first full screen. Visitors decide in about 5 seconds whether to stay.","Says who, what, where and what to do next. One strong photo or the client's face.","hero-photo / hero-split"),
 ("5","Headline","H1, main heading","The biggest words on the page. There is exactly one per page.","Under 8 words. Speaks to the customer's goal, not the business's.","hero"),
 ("6","Subheadline","Supporting line, lede","One or two sentences under the headline that add the detail.","Who it's for, where, and what's different.","hero"),
 ("7","Call to action","CTA, main button","The button that asks for the one thing the site exists for: call, book, buy, enquire.","Says what happens (\"Book a call\"). Same words everywhere. Repeated through the page.","hero / cta"),
 ("8","Trust bar","Social proof strip, logo bar","A slim row right under the hero: ratings, years, press logos, areas served.","Only real proof. Short and calm.","band / stats"),
 ("9","Value statement","Intro, positioning","One big sentence on why this business, in the customer's language.","Answers \"why you?\" in a breath.","statement"),
 ("10","Services","Offers, what we do","Cards for each thing the client sells, with a line or two each.","Three or four cards. Each links to more detail or the CTA.","services"),
 ("11","Featured work","Portfolio, listings, case studies","Examples: homes, projects, before and after, menus.","Real photos, real details, each one leads to contact.","listings / feature"),
 ("12","About","Meet the owner, our story","The face and story behind the business.","A real photo, a human story, a reason to trust.","about"),
 ("13","Process","How it works, steps","3 to 5 steps from first contact to result.","Removes the fear of the unknown. Each step one line.","steps"),
 ("14","Testimonials","Reviews, client stories","Real words from real customers, with permission.","Name, area or business, specific results. Never invented.","quote"),
 ("15","FAQ","Questions","The questions customers ask before buying, answered plainly.","Handles objections: price, time, \"is this for me?\".","faq"),
 ("16","Final call to action","Closing CTA, contact band","A last, bold invitation before the footer.","Restates the offer and removes risk (free call, quick reply).","cta"),
 ("17","Contact","Enquiry form, booking","Phone, email, booking link and a short form.","Few fields. Says when they'll hear back.","contact"),
 ("18","Footer","Bottom of page","Contact details, links, socials, legal lines, copyright.","Everything someone scrolling to the bottom is looking for.","footer"),
]
HIDDEN = [
 ("Page title","The words in the browser tab and the blue link on Google. Each page gets its own, under 60 characters."),
 ("Meta description","The two lines under the link on Google. Under 155 characters, says what the page offers."),
 ("Share preview","Open Graph image and text: what shows when the link is shared in a text or on Facebook."),
 ("Favicon","The little icon in the browser tab and on a phone's home screen."),
 ("Alt text","A description of each image for people using screen readers and for Google."),
 ("Domain","The address, like yourname.com. Bought from a registrar, renewed yearly."),
 ("Hosting","Where the site files live online (Netlify, Cloudflare Pages)."),
 ("SSL","The padlock (https). Free with good hosting; never launch without it."),
 ("404 page","The page people see if a link is broken. Should lead them back home."),
 ("Analytics","Counts visitors and clicks (for example Google Analytics or Plausible). Needs a privacy note."),
]
def esc(s): return html.escape(s, quote=True)

md = ["# Parts of a website","","Use these names with clients and with Claude (\"make the hero shorter\", \"add a trust bar\"). The drawing is in `menus/website-anatomy.html`.","","| # | Part | Also called | What it is | What makes it work | Kit section |","| --- | --- | --- | --- | --- | --- |"]
for p in PARTS: md.append("| " + " | ".join(p).replace("\\\"","\"") + " |")
md += ["","## Parts you can't see on the page","","| Part | What it is |","| --- | --- |"] + [f"| {a} | {b} |" for a,b in HIDDEN]
os.makedirs(K+"/guides", exist_ok=True)
open(K+"/guides/website-anatomy.md","w").write("\n".join(md)+"\n")

items = "".join(f'<li id="p{n}" data-n="{n}"><span class="n">{n}</span><div><b>{esc(name)}</b><span class="aka">Also called: {esc(aka)}</span><p>{esc(what)}</p><p class="good"><b>Works when:</b> {esc(good)}</p><span class="sec">Kit section: {esc(sec)}</span></div></li>' for n,name,aka,what,good,sec in PARTS)
hidden = "".join(f"<div class=\"card\"><b>{esc(a)}</b><p>{esc(b)}</p></div>" for a,b in HIDDEN)
page = open(os.path.join(os.path.dirname(__file__),"anatomy-template.html")).read().replace("{{ITEMS}}",items).replace("{{HIDDEN}}",hidden)
open(K+"/menus/website-anatomy.html","w").write(page)
print("built", len(PARTS), "parts")
