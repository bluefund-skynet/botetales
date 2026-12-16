# Bõte Tales website: build sources

This branch keeps the files that generate botetales.com. The published site itself is the `main` branch of this repository, served by GitHub Pages.

## What is here

- `make.py` builds the home page, the lyrics pages, `sitemap.xml` and `robots.txt`.
- `play.html` is the Drive Bõte game. `make.py` copies it to `play/index.html`.

## How the site is published

1. Run `python3 make.py`. It writes into a `site` folder (the paths at the top of the file point at the folder it was built in; change them to suit).
2. Copy the generated files over the `main` branch and push. GitHub Pages publishes within a minute or two.

Images and videos are not generated. They live in `img/` and `media/` on `main`.

## Switches in make.py

- `KNU_LIVE`: set to `True` to show the eleven-piece Knũ story playlist on the home page.
- `XMAS`: set to `False` to take off the Christmas dressing.

## Things to keep on main

- `CNAME` (holds `botetales.com`, the custom domain).
- `.nojekyll`.
- `google4a4629c5b65dbce0.html` (Google Search Console ownership file).
- The IndexNow key file (`1c67...aae.txt`).

## Domain records the site needs

Wherever the domain's DNS is managed, the website needs:

- `A` records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
- `CNAME` for `www`: `bluefund-skynet.github.io`

Email records (MX, SPF, DKIM, DMARC) are separate and belong to whichever service hosts the mailboxes.
