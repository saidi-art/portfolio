# The Technical Poetic: portfolio site

Architecture portfolio for Yacine Zairi, built from the development brief and
the approved reference build (`index.html`, `alpha.html`) in the brief's Drive
folder. Static HTML and CSS, with no build step, cookies or analytics.

Live at https://portfolio.kubeai.info (GitHub Pages). This site is separate
from Yacine's business websites.

## Run locally

    python3 -m http.server 8812
    # open http://localhost:8812/

## Layout

| Path | What it is |
|---|---|
| `index.html` | Home: header, hero, Work index, Method, Site → Studio, Contact |
| `alpha.html` | Alpha project page, and the template for Beta, Gamma and Delta (instructions in its head comment) |
| `fr/index.html`, `fr/alpha.html` | French versions, generated from the English pages (see below) |
| `practice.html` | The only place the business-site (Precision Services Immobiliers) address lives; every "Practice" link points here |
| `css/site.css` | All styles. Design tokens at the top; project colours are set by the body class (`p-alpha`, `p-beta`, ...) |
| `images/src/` | Original images, one per figure |
| `images/*-<width>.{avif,webp,jpg}` | Generated 1×/2× variants. Do not edit by hand |
| `tools/build_images.py` | Regenerates the variants (needs Pillow with AVIF support) |
| `fonts/` | Self-hosted fonts and `fonts.css` (SIL Open Font License). No requests go to Google Fonts |
| `favicon.svg` | Favicon |
| `CNAME` | Custom domain for GitHub Pages. Do not delete |

## Swapping an interim render for a final one

1. Replace the file in `images/src/`, keeping the same name.
2. Run `python3 tools/build_images.py` from the repository root.
3. If the image's origin changed, update its `<figcaption>` text. Every figure
   must keep a caption stating its origin.

Image slots have a fixed `aspect-ratio` and `object-fit: cover`, so a
different crop does not move the layout. If the new image has different pixel
dimensions, also update the `width`/`height` attributes on its `<img>` (they
only reserve space; the aspect ratio is fixed by CSS).

## French version

`fr/` mirrors the English pages, with an EN / FR switch in the header and
`hreflang` links between the pairs. The French copy is a **draft for Yacine's
review**. Qualification titles in the facts list stay in their original
English, and the site title "The Technical Poetic" is kept in English.

When an English page changes, mirror the change in its French page by hand
(same markup, French text). Asset paths in `fr/` start with `../`.

## Business-site link

The home pages carry a small "Practice / Activité" link under the email. It
points to `practice.html`, which holds the address in one place. Until the
Precision Services Immobiliers address is confirmed, that page says the
address is to come; the steps to switch it to a redirect are in its head
comment, marked `[URL pending]`.

## Adding Beta, Gamma or Delta

Copy `alpha.html` to `beta.html` (and `fr/alpha.html` to `fr/beta.html`) and follow the checklist in its head comment.
Then turn the matching row in `index.html`'s Work list from a `<div>` into an
`<a class="project-row" href="beta.html">`, and turn the matching entries in the
project nav and footer of the other project pages into links.

For Beta, Gamma and Delta, accent type (the italic title word and sequence
numbers) falls back to ink, because their project colours fail contrast on
paper. The colour still appears in the header band, swatches and nav marker.

## Differences from the reference build

At 1280 px the pages render identically to the reference, except for these
deliberate changes:

- The Portfolio PDF and CV buttons are disabled `<button>`s until the files
  exist (the brief says disabled or hidden). Enabling them is a one-line swap,
  shown in a comment beside them.
- The portrait caption carries an `[Origin to confirm]` placeholder, because
  every figure must state its origin and this one is still an open item.
- Beta, Gamma and Delta are no longer links back to the same page; they are
  plain rows and greyed nav entries until their pages exist. The Alpha footer's
  "Next" link is greyed with "soon" for the same reason.

Also added: a skip link, visible focus outlines, meta descriptions, Open Graph
tags, a favicon, AVIF/WebP with JPEG fallback, lazy loading below the hero,
and phone/tablet layouts.

## Verified

- No horizontal overflow at 375, 768, 1280 and 1440 px on both pages.
- Every image has alt text and an origin caption. Heading order is h1 → h2 → h3.
- Text colour pairs pass WCAG AA (grey-text on paper is 5.7:1, Alpha on paper
  is 5.7:1, muted on ink is 7.4:1).

## Deployment

GitHub Pages serves the `main` branch root at https://portfolio.kubeai.info.
The `CNAME` file holds the custom domain; DNS is a CNAME record
`portfolio.kubeai.info → saidi-art.github.io` in the kubeai.info zone.
Canonical and Open Graph URLs point at https://portfolio.kubeai.info. If the
address ever changes, update `CNAME`, every `canonical` link and every `og:*`
URL together.

## Open items

- Concept copy comes only from the v3 manifesto
  (THE_TECHNICAL_POETIC_A_Manifesto_of_Synthesis), verbatim. Earlier drafts,
  Portfolio.PDF and the Field Notebook are not sources for site copy.
- Waiting on Yacine: final renders, site location, sequence lines and
  workflow log, the PDF and CV,
  the portrait origin, and review of the French copy.
