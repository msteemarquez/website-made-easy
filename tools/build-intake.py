# Builds intake/client-intake.html (fillable, downloads the answers) and intake/client-intake.md (to copy into an email or print)
# from one list of questions, so both always match.
import html, os, json
K = os.path.join(os.path.dirname(__file__), "..", "kit", "website-made-easy")

# Each section: (id, title, why we ask, [questions]); each question: (key, label, type, hint or options)
# types: text, long, choice (one), multi (several), email, url
SECTIONS = [
 ("business", "1. Your business", "So the website says clearly who you are, what you do and where.", [
   ("biz_name", "Business name", "text", ""),
   ("contact_name", "Your name and role", "text", ""),
   ("contact_email", "Your email", "email", ""),
   ("contact_phone", "Your phone", "text", ""),
   ("industry", "What kind of business is it?", "choice", ["Real estate", "Coach or consultant", "Health or wellness clinic", "Beauty or salon", "Home services or trades", "Restaurant or café", "Creative (photo, design, events)", "Legal, finance or insurance", "Shop or products", "Other"]),
   ("what_you_do", "In one or two sentences, what do you do and for whom?", "long", "Example: I help first-time buyers find homes in Cedar Hills and Harbor Point."),
   ("service_area", "Where do you work? (cities, areas, online)", "text", ""),
   ("years", "How long have you been in business?", "text", ""),
   ("current_site", "Current website (if any)", "url", ""),
   ("socials", "Social media links", "long", "Instagram, Facebook, TikTok, LinkedIn, YouTube, Google Business Profile"),
 ]),
 ("goals", "2. What the website should do", "A website with one clear job works far better than one that tries to do everything.", [
   ("main_action", "The ONE thing you most want visitors to do", "choice", ["Call me", "Book a call or appointment", "Fill in an enquiry form", "Buy something", "See my listings or work", "Join my email list", "Visit my location", "Other"]),
   ("second_action", "A second thing that would also be good", "text", ""),
   ("success", "In 6 months, what would make this website a success?", "long", "Example: 5 enquiries a month from people in my area."),
   ("leads_now", "How do new customers find you today?", "multi", ["Referrals", "Instagram", "Facebook", "TikTok", "Google search", "Google Maps", "Ads", "Open houses or events", "Other websites or directories"]),
   ("not_working", "What isn't working with your current website or marketing?", "long", ""),
 ]),
 ("customers", "3. Your customers and their goals", "The website speaks to your customers, not about you. These answers shape every headline.", [
   ("ideal_customer", "Describe your best customer (the kind you want more of)", "long", "What stage of life or business are they at? What are they trying to do? Describe needs and situations, not personal traits."),
   ("customer_goal", "What are they hoping to achieve when they come to you?", "long", "Example: buy their first home without overpaying or missing out."),
   ("customer_problem", "What problem or frustration brings them to you?", "long", ""),
   ("customer_worries", "What worries them or holds them back before they say yes?", "long", "Price, time, trust, not knowing the process, a bad past experience…"),
   ("customer_questions", "The questions customers ask you most often", "long", "These become the FAQ."),
   ("customer_words", "Words or phrases your customers use to describe what they need", "long", "Their words, not industry words. Example: \"a starter home\", \"somewhere with a yard\"."),
   ("why_you", "Why do customers choose you over others?", "long", ""),
   ("decision", "How do they usually decide? (quickly, after comparing, with a partner…)", "text", ""),
   ("after", "How do they feel after working with you? What changes for them?", "long", ""),
 ]),
 ("trust", "4. Proof and trust", "People buy from businesses they trust. Only real proof goes on the site; nothing is made up.", [
   ("reviews", "Where do you have reviews, and roughly how many?", "text", "Google, Zillow, Facebook, Yelp…"),
   ("testimonials", "Paste 2 to 5 client quotes you have permission to use (with first name and area)", "long", ""),
   ("numbers", "Real numbers you're proud of", "long", "Years in business, clients helped, homes sold, average reply time"),
   ("credentials", "Licenses, certifications, memberships", "long", "Include license numbers that must be shown."),
   ("awards", "Awards, press or features", "long", ""),
   ("guarantee", "Any promise or guarantee you offer", "text", "Example: reply within one business day."),
   ("team_photos", "Do you have professional photos of yourself or your team?", "choice", ["Yes", "Some, not great", "No, I need them"]),
   ("case_study", "A story of one client you helped (problem, what you did, result)", "long", ""),
 ]),
 ("look", "5. Look and feel", "So the website looks like your brand and feels the way you want.", [
   ("logo", "Do you have a logo?", "choice", ["Yes, I'll send it", "Yes, but I want a refresh", "No"]),
   ("colours", "Brand colours (hex codes if you know them)", "text", ""),
   ("fonts", "Brand fonts (if any)", "text", ""),
   ("feel", "Pick the words that fit how the website should feel", "multi", ["Warm", "Calm", "Modern", "Luxury", "Bold", "Playful", "Minimal", "Classic", "Earthy", "Bright", "Professional", "Friendly"]),
   ("avoid", "Anything you don't want (colours, styles, words)", "long", ""),
   ("liked_sites", "Websites you like (links) and what you like about each", "long", "Any industry. Say what you like: the photos, the colours, how it moves, the layout."),
   ("competitors", "Competitors' websites", "long", ""),
 ]),
 ("content", "6. Pages and content", "What goes on the site and who provides it.", [
   ("pages", "Which pages do you need?", "multi", ["One long page", "Home", "About", "Services", "Listings or portfolio", "Pricing", "Reviews", "FAQ", "Blog", "Contact", "Booking"]),
   ("writing", "Who writes the words?", "choice", ["I'll write them", "Please write them from my answers", "A mix"]),
   ("photos", "Which photos and videos do you have?", "long", "Headshots, team, work, location, listings, videos"),
   ("features", "Anything special the site needs?", "multi", ["Booking calendar link", "Contact form", "Email list sign-up", "Live listings (Listing Concierge app)", "Google Map", "Video", "Instagram feed", "Multiple languages"]),
   ("booking_link", "Booking link (Calendly or similar), if any", "url", ""),
 ]),
 ("practical", "7. Practical details", "Timing, ownership and approvals.", [
   ("domain", "Do you own a domain (yourname.com)?", "choice", ["Yes", "No", "Not sure"]),
   ("domain_name", "Domain name and where it's registered", "text", ""),
   ("form_email", "Which email should enquiries go to?", "email", ""),
   ("deadline", "When do you need the site live?", "text", ""),
   ("approver", "Who approves the website (name)?", "text", ""),
   ("legal", "Legal lines that must appear (brokerage, disclaimers, license numbers)", "long", ""),
   ("anything_else", "Anything else I should know?", "long", ""),
 ]),
]

def esc(s): return html.escape(s, quote=True)

# ---------- markdown ----------
md = ["# Website intake questionnaire", "", "Answer what you can; skip what you don't know. Your answers shape every part of your new website.", ""]
for sid, title, why, qs in SECTIONS:
    md += [f"## {title}", "", f"*{why}*", ""]
    for key, label, typ, extra in qs:
        if typ in ("choice", "multi"):
            md.append(f"**{label}** ({'pick one' if typ == 'choice' else 'pick any'}): " + " / ".join(extra))
        else:
            md.append(f"**{label}**" + (f"  \n_{extra}_" if extra else ""))
        md += ["", "> ", ""]
os.makedirs(K + "/intake", exist_ok=True)
open(K + "/intake/client-intake.md", "w").write("\n".join(md))

# ---------- html form ----------
def field(key, label, typ, extra):
    hint = f'<span class="hint">{esc(extra)}</span>' if extra and typ not in ("choice", "multi") else ""
    if typ == "long":
        ctl = f'<textarea id="{key}" name="{key}" rows="3"></textarea>'
    elif typ in ("choice", "multi"):
        t = "radio" if typ == "choice" else "checkbox"
        ctl = '<div class="opts">' + "".join(f'<label class="opt"><input type="{t}" name="{key}" value="{esc(o)}"><span>{esc(o)}</span></label>' for o in extra) + "</div>"
        return f'<fieldset class="q" data-key="{key}" data-type="{typ}"><legend>{esc(label)}</legend>{ctl}</fieldset>'
    else:
        it = {"email": "email", "url": "url"}.get(typ, "text")
        ctl = f'<input id="{key}" name="{key}" type="{it}">'
    return f'<div class="q" data-key="{key}" data-type="{typ}"><label for="{key}">{esc(label)}</label>{hint}{ctl}</div>'

body = ""
nav = ""
for sid, title, why, qs in SECTIONS:
    nav += f'<a href="#{sid}">{esc(title)}</a>'
    body += f'<section class="sec" id="{sid}"><h2>{esc(title)}</h2><p class="why">{esc(why)}</p>' + "".join(field(*q) for q in qs) + "</section>"
labels = {q[0]: q[1] for s in SECTIONS for q in s[3]}
titles = [(s[0], s[1], [q[0] for q in s[3]]) for s in SECTIONS]
tpl = open(os.path.join(os.path.dirname(__file__), "intake-template.html")).read()
sample_path = os.path.join(os.path.dirname(__file__), "sample-bayside-answers.json")
sample = json.load(open(sample_path)) if os.path.exists(sample_path) else {}
page = tpl.replace("{{SAMPLE}}", json.dumps(sample, ensure_ascii=False)).replace("{{NAV}}", nav).replace("{{BODY}}", body).replace("{{LABELS}}", json.dumps(labels)).replace("{{TITLES}}", json.dumps(titles))
open(K + "/intake/client-intake.html", "w").write(page)
print("built", sum(len(s[3]) for s in SECTIONS), "questions in", len(SECTIONS), "sections")
