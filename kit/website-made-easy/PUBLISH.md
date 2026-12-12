# Putting a client's website online

Each client's website is their `clients/<client>/site` folder. Publishing means uploading that folder to a host. Both options below have free plans and give you a web address right away; you can connect your own domain (like yourname.com) afterwards.

Ask Claude **"Help me publish <client>'s website"** and it walks you through these steps one at a time.

## Option A: Netlify (easiest)

1. Go to app.netlify.com/drop and sign up (free). Use your client's own account, or create one with them, so they own their site.
2. Drag the client's **`site`** folder (not the whole kit) onto the page.
3. Your site is live at a netlify.app address in a few seconds.
4. To update later: open your site in Netlify, go to **Deploys**, and drag the `site` folder in again.
5. Your own domain: **Domain management → Add a domain**, then follow the steps it shows for where you bought your domain.

## Option B: Cloudflare Pages

**Step-by-step guide with tick boxes:** open `guides/host-on-cloudflare.html`. In short:

1. Sign up at dash.cloudflare.com, ideally in your client's name so they own the site.
2. **Workers & Pages → Create application → Get started** next to **Drag and drop your files**.
3. Name the project (for example `bayside-bakery`, which becomes `bayside-bakery.pages.dev`).
4. Drag in the client's **`site`** folder and select **Deploy site**.
5. To update later: open the project → **Create a new deployment** → Production → drag the whole `site` folder in → **Save and Deploy**.
6. Own domain: project → **Custom domains → Set up a domain**. For `bakery.com` the domain must be added to Cloudflare (change its nameservers); for `www` only, a CNAME at the domain company works. The guide walks through both.

## Contact form

Plain websites can't send emails on their own. Pick one:

- **Netlify Forms** (if you used Netlify): ask Claude to "set up Netlify Forms on my contact form". Messages arrive in your Netlify dashboard and by email.
- **Formspree** (any host): sign up at formspree.io, create a form, copy the form address it gives you, and ask Claude to put it in your contact form.
- **No form:** keep the phone, email and booking links. That works well too.

## Before you publish

Ask Claude to **"Run the final checklist for <client>"**. It checks phone and desktop layouts, links, photos, contrast and leftover example text.

## Domain tips

- Buy your domain from any registrar (Cloudflare, Namecheap, Squarespace Domains, GoDaddy).
- It can take from a few minutes up to 24 hours for a new domain to start working everywhere.
