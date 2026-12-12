# Builds menus/motion-menu.html from the list below. Edit here, then run: python3 tools/build-motion-menu.py
import html, os
K = os.path.join(os.path.dirname(__file__), "..", "kit", "website-made-easy")
def esc(s): return html.escape(s, quote=True)
PH = '<div class="ph"></div>'

CATS = [
 ("scroll", "On scroll", "Plays once as the part scrolls into view. The dashed outline shows where it ends up. Each card replays itself every few seconds."),
 ("while", "While scrolling", "Moves with the visitor's scroll. Use one or two per page."),
 ("hover", "On hover", "Responds to the mouse. Never shown on phones; only on things people can click."),
 ("sliders", "Sliders and galleries", "Let visitors browse photos, compare, or read several quotes in a small space."),
 ("float", "Floating and always on", "Gentle movement that runs by itself. One or two per page keeps it premium."),
 ("built", "Built in", "Small helpers already in the sections."),
]

# (code, name, category, stage HTML, what you see, good for, code to copy, replays?)
FX = [
 ("M01","Rise in","scroll",'<div class="ghost"></div><div class="demo-card" data-reveal><span></span><span></span></div>',"Starts 28 px lower and invisible, then glides up into place while fading in.","Almost anything: text blocks, cards, photos.",'data-reveal',True),
 ("M02","Soft focus","scroll",'<div class="ghost"></div><div class="demo-card" data-reveal="blur"><span></span><span></span></div>',"Starts blurred and a little lower, then sharpens as it rises.","Hero sentences and quotes.",'data-reveal="blur"',True),
 ("M03","Fade only","scroll",'<div class="ghost"></div><div class="demo-card" data-reveal="fade"><span></span><span></span></div>',"Doesn't move at all: it simply fades from invisible to visible.","Small print, captions, quiet details.",'data-reveal="fade"',True),
 ("M04","Slide from the side","scroll",'<div class="pair"><div class="ghost sm" style="grid-column:1"></div><div class="ghost sm" style="grid-column:2"></div><div class="demo-sq" style="grid-column:1" data-reveal="left"></div><div class="demo-sq" style="grid-column:2" data-reveal="right"></div></div>',"The left box slides in from the left, the right box from the right; they meet in the middle.","Two columns: photo on one side, words on the other.",'data-reveal="left"  /  data-reveal="right"',True),
 ("M05","Grow in","scroll",'<div class="ghost"></div><div class="demo-card" data-reveal="scale"><span></span><span></span></div>',"Starts slightly smaller and invisible, then grows to full size.","The closing call-to-action panel.",'data-reveal="scale"',True),
 ("M06","Photo unveil","scroll",'<div class="ghost wide"></div><div class="demo-photo" data-reveal="clip">'+PH+'</div>',"The photo is uncovered from top to bottom, like a curtain rising.","Portraits and feature photos.",'data-reveal="clip"',True),
 ("M07","One after another","scroll",'<div class="row3" data-stagger="0.18"><div></div><div></div><div></div></div>',"Three boxes rise one by one, each a beat after the last.","Card grids, lists, stats.",'data-stagger  (on the parent)',True),
 ("M08","Letters rise","scroll",'<div class="demo-word" data-split>Morgan.</div>',"Each letter rises up from behind an invisible line, left to right.","The hero name or a short headline (under 25 letters).",'data-split',True),
 ("M09","Words rise","scroll",'<div class="demo-word sm" data-split="words">Homes you\'ll love coming back to.</div>',"Each word rises in turn, like the sentence is being spoken.","Section headings and one big statement.",'data-split="words"',True),
 ("M10","Colour sweep","scroll",'<div class="demo-word">Right <span data-sweep>now.</span></div>',"The highlighted word fills with the accent colour from left to right.","One phrase per heading, at most.",'<span data-sweep>words</span>',True),
 ("M11","Count up","scroll",'<div class="demo-word big"><span data-count="140" data-suffix="+"></span></div>',"The number counts from 0 up to its value, slowing down at the end.","The client's real numbers only.",'<b data-count="140" data-suffix="+"></b>',True),
 ("M12","Line draws","scroll",'<svg data-draw viewBox="0 0 260 90" width="240" fill="none" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"><path d="M10 60c20-40 40-50 50-20s-10 30 0 10 30-40 40-10 0 20 20 0 30-30 40 0 20 10 40-10 30-20 50 0"/></svg>',"A line draws itself from start to end, like a pen writing.","A signature, an underline, an icon.",'<svg data-draw>…</svg>',True),
 ("M28","Marker highlight","scroll",'<div class="demo-word sm">The <mark data-mark>easiest way</mark> to move.</div>',"A highlighter stroke slides under the words from left to right.","One key phrase in a paragraph or heading.",'<mark data-mark>words</mark>',True),
 ("M13","Slow photo (parallax)","while",'<div class="tall ph" data-parallax="0.3"></div><div class="tag-note">Scroll the page</div>',"As you scroll the page, the photo moves more slowly than everything else, which adds depth.","Hero backgrounds and big photos.",'data-parallax="0.12"',False),
 ("M14","Progress bar","while",'<div class="bar-demo"><span></span></div><div class="tag-note">See the top of this page</div>',"A thin line at the very top of the page fills up as you read.","Long pages.",'<div data-progress></div>',False),
 ("M15","Tuck-away header","while",'<div class="fake-header m-float"><span>Logo</span><i></i></div>',"The menu bar slides out of the way when scrolling down and comes back when scrolling up.","Every site (already in the header section).",'data-header="hide"',False),
 ("M16","Endless row","while",'<div class="mq" data-marquee data-speed="12"><span>Cedar Hills</span><i></i><span>Harbor Point</span><i></i><span>Maple Grove</span><i></i></div>',"Words glide sideways forever. Hovering pauses them.","Areas served, services, press names.",'data-marquee data-speed="36"',False),
 ("M33","Stacking cards","while",'<div class="stack-box"><div data-stack style="--stack-top:12px"><div class="stack-card">Step 1: Talk</div><div class="stack-card c2">Step 2: Plan</div><div class="stack-card c3">Step 3: Move in</div></div></div><div class="tag-note">Scroll inside the box</div>',"As you scroll, each card slides up and stacks on top of the one before.","Process steps, services, a short story.",'data-stack  (on the parent)',False),
 ("M34","Words light up","while",'<p class="demo-word sm" data-scrub>Every word lights up as you scroll down the page.</p>',"The words start faint and light up one by one as you scroll down.","One big statement sentence.",'<p data-scrub>…</p>',False),
 ("M17","Card lean with glow","hover",'<div class="card-demo m-glow" data-tilt><b>Buying</b><p>Hover me</p></div>',"The card tilts toward your mouse and a soft light follows it.","Service cards, area tiles.",'data-tilt class="m-glow"',False),
 ("M18","Magnetic button","hover",'<a class="btn" href="#" data-magnetic onclick="return false">Book a call<span class="arrow"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></span></a>',"The button leans toward your mouse and the arrow turns.","The main button or two.",'data-magnetic',False),
 ("M19","Photo zoom","hover",'<div class="demo-photo m-zoom">'+PH+'</div>',"The photo slowly zooms in inside its frame.","Listing, project and product photos.",'class="m-zoom"  (on the frame)',False),
 ("M20","Growing underline","hover",'<a class="m-line demo-word sm" href="#" onclick="return false">About me</a>',"A line grows under the link from left to right.","Menu links and text links.",'class="m-line"',False),
 ("M29","Image slider","sliders",'<div class="slider-demo" data-slider data-autoplay="4" aria-label="Sample photos"><div class="ph"><b>1</b></div><div class="ph"><b>2</b></div><div class="ph"><b>3</b></div></div>',"Photos slide sideways. Use the arrows, the dots, a swipe on phones or the arrow keys. Can play by itself.","Listing photos, portfolio, before you scroll on.",'<div data-slider data-autoplay="5"> slides </div>',False),
 ("M30","Before and after","sliders",'<div class="compare-demo" data-compare><div class="before"></div><div class="ph"></div></div>',"Drag the handle to wipe between the before and after photos.","Renovations, makeovers, staging, cleaning.",'<div data-compare> before, after </div>',False),
 ("M31","Quote rotator","sliders",'<div class="rotate-demo" data-rotate data-interval="3.5"><p>"Best decision we made."<small>Jenna, Harbor Point</small></p><p>"Explained every step."<small>Marcus, Cedar Hills</small></p><p>"Sold in nine days."<small>Lee, Maple Grove</small></p></div>',"Client quotes fade from one to the next. Hovering pauses; the dots jump to a quote.","Several real reviews in a small space.",'<div data-rotate data-interval="6"> quotes </div>',False),
 ("M32","Swipe gallery","sliders",'<div class="m-snap snap-demo"><div class="ph"></div><div class="ph"></div><div class="ph"></div><div class="ph"></div><div class="ph"></div></div>',"A row of cards you swipe or scroll sideways; each one snaps into place.","Areas, products, team, a gallery on phones.",'class="m-snap"  (on the row)',False),
 ("M21","Gentle float","float",'<div class="demo-pill m-float">Taking new clients</div>',"Bobs slowly up and down, like it's floating.","A badge on the hero photo.",'class="m-float"  (or m-float-x to drift)',False),
 ("M22","Live dot","float",'<div class="pulse-demo"><span class="m-pulse"></span>Open house today</div>',"A dot sends out a soft ring, again and again.","\"New\", \"Open now\", \"Live\". One at a time.",'<span class="m-pulse"></span>',False),
 ("M25","Floating shapes","float",'<div class="m-blobs"><i></i><i></i><i></i></div><div class="demo-word sm">Your section</div>',"Soft blurred shapes drift slowly behind the section.","Hero or call-to-action backgrounds.",'<div class="m-blobs"><i></i><i></i><i></i></div>',False),
 ("M26","Slow zoom","float",'<div class="demo-photo m-kenburns">'+PH+'</div>',"The photo zooms in very slowly and drifts, then back again (the \"Ken Burns\" effect).","A hero photo that should feel alive.",'class="m-kenburns"  (on the frame)',False),
 ("M27","Rotating words","float",'<div class="demo-word sm">We help you <span data-words="buy|sell|invest" data-interval="2">buy</span>.</div>',"One word swaps to the next on a loop, sliding up and out.","Headlines with several audiences or services.",'<span data-words="buy|sell|invest">buy</span>',False),
 ("M35","Shine button","float",'<a class="btn m-shine" href="#" onclick="return false">Book a call<span class="arrow"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></span></a>',"A soft light sweeps across the button every few seconds.","The one main button on the page.",'class="m-shine"',False),
 ("M36","Orbiting icons","float",'<div class="m-orbit orbit-demo" style="--orbit-r:78px;--orbit-time:12s"><div class="center">You</div><div class="m-sat"><span>★</span></div><div class="m-sat"><span>♥</span></div><div class="m-sat"><span>✓</span></div></div>',"Small icons circle slowly around a photo or word.","Around a headshot or logo: reviews, awards, services.",'<div class="m-orbit"> centre + <div class="m-sat">…</div> </div>',False),
 ("M37","Moving gradient text","float",'<div class="demo-word big m-gradient">Bayside</div>',"The word's colour shifts slowly between the brand colours.","One word in a hero or footer. Check it stays readable.",'class="m-gradient"',False),
 ("M23","Phone menu","built",'<div class="fake-header"><span>Menu</span><i></i></div>',"On phones the menu becomes one button that opens a full-screen menu.","Every site (already in the header section).",'data-menu-toggle  +  data-menu',False),
 ("M24","Current year","built",'<div class="demo-word sm">© <span data-year></span></div>',"Shows this year and updates itself every January.","Footer copyright line.",'<span data-year></span>',False),
]

cards = {c[0]: [] for c in CATS}
for code, name, cat, stage, see, good, snippet, replay in FX:
    rb = '<button class="replay" type="button">Replay</button>' if replay else ""
    cards[cat].append(f'''<article class="fx" id="{code}"{' data-loop' if replay else ''}><div class="stage">{rb}{stage}</div>
<div class="info"><span class="num">{code}</span><b>{esc(name)}</b><p class="see"><strong>What you see:</strong> {esc(see)}</p><p><strong>Good for:</strong> {esc(good)}</p><div class="code"><code>{esc(snippet)}</code><button type="button">Copy</button></div></div></article>''')

body = ""
for cid, title, intro in CATS:
    body += f'<section class="cat" data-cat="{cid}"><h2>{esc(title)}</h2><p>{esc(intro)}</p><div class="fx-grid">' + "".join(cards[cid]) + "</div></section>"
filters = '<button type="button" data-f="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-f="{c}" aria-pressed="false">{esc(t)}</button>' for c, t, _ in CATS)
tpl = open(os.path.join(os.path.dirname(__file__), "motion-menu-template.html")).read()
open(os.path.join(K, "menus", "motion-menu.html"), "w").write(tpl.replace("{{FILTERS}}", filters).replace("{{BODY}}", body).replace("{{COUNT}}", str(len(FX))))
print("built", len(FX), "effects")
