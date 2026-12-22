# Intonate website

Bilingual (English and German) static website for Intonate, Prakash Paul's executive communication and leadership presence practice. Plain HTML, one stylesheet and one small script. No framework and no build step.

## Hosting on Netlify

1. In Netlify: Add new site > Import an existing project > GitHub > `VikramMAA/Intonate`.
2. Use these settings (they are also set in `netlify.toml`, so Netlify fills them in):
   - Branch to deploy: `main`
   - Base directory: leave empty
   - Build command: leave empty
   - Publish directory: `site`
3. Deploy. Every push to `main` redeploys the site.

The preview is kept out of Google with a `noindex` header in `netlify.toml`. Remove that block when the site goes live on intonate.net.

## What is in the repo

- `site/index.html`: sends visitors to `/en/` or `/de/` by browser language (Netlify also does this server side).
- `site/en/`, `site/de/`: 13 pages per language: home, Executive Power Speaking, Leadership Voice, Corporate, Approach, About, Request your assessment (enquiry form), Insights, Workshops, Voiceover and broadcasting, PowerSpeak Business English, Legal notice, Privacy notice.
- `site/assets/`: `site.css` (brand colours and type) and `site.js` (mobile menu, language memory, form and button tracking hooks).
- `site/sitemap.xml`, `site/robots.txt`: SEO files for intonate.net.
- `netlify.toml`: publish folder, language redirect, redirects from the old WordPress addresses, headers.
- `content_en.py`, `content_de.py`: all page copy. `[[text]]` shows as a dashed "to confirm" box; `{key|text}` links to another page.
- `build.py`: layout. Run `python3 build.py site` after editing any of these three files.

Methodology stays private: no curriculum, modules, frameworks, exercises or assessment criteria go on the site (Prakash's IP rules).

## Still to confirm with Prakash (dashed boxes on the pages)

- Enquiry email address; whether to show the Germany phone and India WhatsApp numbers
- Impressum: legal name, legal form, full Walldorf address, VAT ID; full privacy notice (have both checked before launch)
- 25+ years and 25,000+ trained, checked against records; exact credential titles, issuing bodies and years; advocate enrolment year
- Length of the assessment call
- Invoicing entity and currencies for corporate clients
- Permission, full names, roles and photos for the four testimonials taken from intonate.net
- Headshot, photos, logo files
- Workshop dates and whether the youth workshop continues
- Instagram, YouTube and Facebook links
- A native read of the German pages

## Before launch

- Remove the "Preview draft" bar at the top of each page (in `build.py`, then rebuild).
- Connect the enquiry form (Netlify Forms or Resend) in `site/assets/site.js`, sending to Prakash's confirmed email.
- Add GA4, and self-host the two fonts for extra speed.
