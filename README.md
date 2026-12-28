# Viola Creative — studio site

The marketing site for Viola Creative, a design and engineering studio. The
homepage and project pages are static HTML, CSS, and JavaScript. Vercel serves
the checked-in files without a build step.

Live: https://www.violacreative.com

---

## Run it locally

Any static file server will do. There is nothing to install and nothing to compile.

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

Open it over `http://`, not `file://` — the page loads `main.js` and
`assets/anime.min.js` as separate files, and `file://` origins block that in some
browsers.

## Layout

```
index.html      homepage, including the generated portfolio cards
ecommerce.html  merchant services, portfolio and consultations (/ecommerce)
assets/site.css  shared content width and footer styles
tools/footer.html  footer markup for all public pages
assets/commerce.css, assets/commerce.js  page styles, storefront gallery and consultation form
api/lead.js     studio inbox notifications for both forms
main.js         all behaviour (~500 lines of vanilla DOM code), loaded with defer
work/           generated project pages
404.html        standalone error page
robots.txt
sitemap.xml
assets/
  svc/                      illustrations for the e-commerce services
  case-studies/             portfolio PDFs linked from cards and project pages
  work/                     portfolio covers and product screenshots
  work/m/                   alternate covers for narrow screens
  logo-dark.webp            wordmark for light backgrounds
  logo-light.webp           wordmark for the dark footer
  og.png                    2400x1260 link-unfurl card (stays PNG — some
                            unfurlers still do not accept WebP)
  anime.min.js              anime.js 3.2.1, vendored (see below)
design/
  Viola Creative.dc.html    the approved design file this site was extracted from
```

### Why no build step

The page is a single document with about 500 lines of vanilla DOM code. A bundler
or a framework would add a toolchain, a lockfile and a CI step without changing a
single pixel. Editing `index.html` and reloading is the whole developer loop.

### Why the styles are inline

The design was authored in a design tool that emits `style` attributes on every
element. Those were kept as-is rather than lifted into classes: the brief required
a pixel-identical result, and rewriting several hundred inline declarations is a
large surface for a silent visual regression with no user-facing benefit. The
shared rules — resets, `@keyframes`, the responsive `@media` blocks and the
`:focus-visible` ring — live in the single `<style>` block in `index.html`.

Do not rename or remove `data-*` attributes. `main.js` selects on nearly all of
them (`data-reveal`, `data-svc-item`, `data-hub-chip`, `data-org-node`,
`data-magnetic`, `data-tilt`, and more).

## Update the footer or portfolio

Edit `tools/narratives.json` for project order, copy, and image references.
Place a study's PDF at `assets/case-studies/<slug>.pdf` when adding its
`caseStudy` content. Edit the shared footer in `tools/footer.html`.
Run `python3 tools/build-work-pages.py` to update the footer on every page,
the homepage cards, project pages and sitemap. Commit the generated files
with their sources.

Use `.container` once per full-width section. It sets the side padding for a
centered content area up to 1,440 pixels wide. Set vertical spacing with
`padding-block` so page styles preserve the shared side margins.

Vercel serves project URLs without `.html`. With Python's static server, open
detail pages directly by filename, for example `/work/eduviola.html`.

Set `"listed": false` in a project record to keep its direct URL available while
omitting it from the homepage, related projects and sitemap.

## E-commerce consultations

Open `/ecommerce.html` on the static server to review the page. The server does
not run the contact API. Only production accepts consultation requests. A preview
returns an explicit error before reaching the provider.

The form posts to `/api/lead` and sends one consultation request to the shared
studio inbox. It collects no marketing consent. The handler ignores any signup
fields sent by older copies of the page.

## Where the assets came from

| Asset | Source |
|---|---|
| `logo-dark.webp`, `logo-light.webp` | Viola Creative wordmark, supplied with the design as PNG |
| `og.png` | Generated for this build: the VC mark and hero line on the brand's near-black `#15130E` ground. Rendered at 2400x1260 (2x of the 1.91:1 spec) and composed with no small type, so it stays legible when an unfurl shrinks it to ~340px wide. Regenerate by editing the template and re-capturing at `deviceScaleFactor: 2`. |
| `anime.min.js` | [anime.js 3.2.1](https://github.com/juliangarnier/anime), MIT. Vendored deliberately — the design file hotlinked jsDelivr, and a third-party CDN is an availability and privacy dependency a marketing site does not need. Pinned; re-vendor by hand to change the version. |
| `assets/platforms/` | Original wordmarks from [Shopify](https://www.shopify.com/brand-assets), [SHOPLINE](https://www.shoplineapp.com/en), [Medusa](https://medusajs.com/medusa-logo-black.svg) and [Woo](https://woocommerce.com/brand-and-logo-guidelines/) |
| `assets/work/` | Product screenshots and captures of published sites, encoded as WebP |
| `assets/case-studies/` | The original Viola Creative case-study PDFs |
| `assets/svc/*` | Original SVG illustrations for the six e-commerce services |
| Fonts | Space Grotesk, Space Mono and Instrument Serif from Google Fonts, loaded via `<link>` with `preconnect` |

The two wordmarks were converted from the design's PNGs to **lossless** WebP —
same pixels, verified maximum per-channel difference of zero, less than half the
bytes. The originals are in git history and in the design project. Everything
below the fold carries `loading="lazy" decoding="async"`; the nav wordmark does
not, since it is in the first paint.

## How the page behaves

`main.js` exports nothing and runs one class, `VCSite`, on `DOMContentLoaded`.
Two properties of the original design are load-bearing and should survive any
future edit:

- **Markup ships visible.** The reveal animations work by having JS *hide* the
  elements and then animate them back in, with a 4-second safety timer that
  reveals everything unconditionally. A JS failure therefore degrades to a fully
  readable page — it can never blank the content. Keep that order.
- **Scroll is polled, not evented.** A single `requestAnimationFrame` loop reads
  `scrollTop`. Scroll *events* do not fire in every embedding context; reading the
  value always works. The loop reschedules itself *before* doing any work, so one
  throwing frame cannot kill scroll tracking for the rest of the session.

With JavaScript disabled the page still reads completely: a `<noscript>` block
unfolds the services accordion. Project pages and PDFs use ordinary links.
With `prefers-reduced-motion: reduce` every animation goes static.

## Deploy

Hosted on Vercel, deployed from `main` on push.

- Framework preset: **Other**
- Build command: none
- Output directory: repo root
- Install command: none

```bash
vercel --prod        # manual production deploy
vercel               # preview deploy
```

DNS is managed in Cloudflare. `www.violacreative.com` is canonical; the apex
redirects to it.

## Known gaps

The design is complete; some of the content is not. See `HANDOFF.md` for the
current list of what still needs real material before this is a finished site.
