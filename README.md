# Intonate website

Bilingual (English and German) static website for Intonate, Prakash Paul's voice and executive speaking coaching. Plain HTML, one stylesheet and one small script. No framework and no build step.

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
- `site/en/`, `site/de/`: full home pages, plus placeholder pages for every menu item.
- `site/assets/`: `site.css` (brand colours and type) and `site.js` (mobile menu, language memory, form and button tracking hooks).
- `site/sitemap.xml`, `site/robots.txt`: SEO files for intonate.net.
- `netlify.toml`: publish folder, language redirect, redirects from the old WordPress addresses, headers.
- `build.py`: regenerates every page from one place. All copy for both languages lives here. Run `python3 build.py site` after editing it.

## Still to confirm with Prakash (marked "to confirm" on the pages)

- Logo source files (a stand-in microphone mark is used for now)
- 10 to 15 photos: hero, about and testimonials
- Location, WhatsApp or phone number and time zone to show
- Starting prices and next dates for each programme and workshop
- Permission, full names, roles and photos for the four testimonials taken from intonate.net
- Instagram, YouTube and Facebook links; Imprint and Privacy pages (required for a German site)
- A native read of the German home page

## Before launch

- Remove the "Preview draft" bar at the top of each page (in `build.py`, then rebuild).
- Connect the enquiry form (Netlify Forms or Resend) in `site/assets/site.js`.
- Add GA4, and self-host the two fonts for extra speed.
