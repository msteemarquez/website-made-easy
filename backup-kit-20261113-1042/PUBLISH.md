# Putting your website online

Your website is the `site` folder. Publishing means uploading that folder to a host. Both options below have free plans and give you a web address right away; you can connect your own domain (like yourname.com) afterwards.

Ask Claude **"Help me publish my website"** and it walks you through these steps one at a time.

## Option A: Netlify (easiest)

1. Go to app.netlify.com/drop and sign up (free).
2. Drag the **`site`** folder (not the whole kit) onto the page.
3. Your site is live at a netlify.app address in a few seconds.
4. To update later: open your site in Netlify, go to **Deploys**, and drag the `site` folder in again.
5. Your own domain: **Domain management → Add a domain**, then follow the steps it shows for where you bought your domain.

## Option B: Cloudflare Pages

1. Sign up at dash.cloudflare.com (free).
2. Go to **Workers & Pages → Create → Pages → Upload assets** (Cloudflare sometimes moves these menu names; look for "Pages" and "upload").
3. Name the project, then upload the **`site`** folder.
4. Your site is live at a pages.dev address.
5. To update later: open the project and create a new deployment with the `site` folder.
6. Your own domain: **Custom domains → Set up a custom domain**.

## Contact form

Plain websites can't send emails on their own. Pick one:

- **Netlify Forms** (if you used Netlify): ask Claude to "set up Netlify Forms on my contact form". Messages arrive in your Netlify dashboard and by email.
- **Formspree** (any host): sign up at formspree.io, create a form, copy the form address it gives you, and ask Claude to put it in your contact form.
- **No form:** keep the phone, email and booking links. That works well too.

## Before you publish

Ask Claude to **"Run the final checklist"**. It checks phone and desktop layouts, links, photos, contrast and leftover example text.

## Domain tips

- Buy your domain from any registrar (Cloudflare, Namecheap, Squarespace Domains, GoDaddy).
- It can take from a few minutes up to 24 hours for a new domain to start working everywhere.
