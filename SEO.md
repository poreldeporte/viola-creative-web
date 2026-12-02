# SEO strategy

Built against [Google's SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
and every page it links to — Search Essentials, technical requirements, spam
policies, crawling and indexing, canonicalization, helpful content, title links
and snippets, crawlable links, Google Images, structured data, and Search
Console. Each area was read, turned into checkable rules, and audited against
the live site.

---

## Where the site actually stands

The technical foundation is **done and correct**. This is worth stating plainly,
because it means every remaining gain is content, structure or off-site — not
tags.

- Titles unique and descriptive, one `<h1>`, clean heading hierarchy
- 32 of 32 images carry descriptive alt text
- Canonicals self-reference and match the sitemap byte-for-byte
- `/index.html`, `//`, `/privacy/` and the whole apex all 308 to the canonical
- Valid HTTPS, no mixed content, security headers set
- Project content and links are in the served HTML. A `<noscript>` block opens
  the services accordion when JavaScript is disabled.
- Lighthouse SEO **100**, accessibility **100**, best practices **100**

## Three things that actually limit this site

### 1. Portfolio pages

The homepage links to 16 project pages with their own titles, descriptions,
canonical URLs, social previews, and structured data. Eight of those pages
include a case study with on-page screenshots and a link to the original PDF.
The project inventory in `tools/narratives.json` drives both the site navigation
and the sitemap.

### 2. The domain has a previous life in the index

Searching `site:violacreative.com` today returns **"Viola Creative Services —
Front-end, Fullstack, Backend, UX/UI Design"**. That is the old site. The DNS
zone was empty when this one was built, so Google has not yet recrawled.

Until it does, the search result for your own name describes a different
business. Search Console (below) is how you force the recrawl rather than wait.

### 3. There is no geographic signal anywhere

The work is visibly South Florida — Por El Deporte (Miami), Champy's (Miami)
and The Mindful Network (South Florida). The
site never says where the studio is, has no address, and carries no
`PostalAddress` in its structured data.

"web design studio miami" is a high-intent commercial query. The site currently
cannot compete for it, and the portfolio is already the proof.

---

## Applied in this pass

| Fix | Why it mattered |
|---|---|
| `.vercelignore` for `design/`, `dns/`, `tools/`, `HANDOFF.md` | `design/Viola Creative.dc.html` was served publicly at `/design/Viola%20Creative.dc` — 102KB carrying this page's exact `<title>` and `<h1>` with no canonical. A duplicate competing with the page it came from. |
| 24 generic anchors named | 12× "Visit the site" and 12× "Start something like this". Google asks for descriptive anchor text; these now name the destination and the discipline. |
| `/privacy` set `noindex, follow`, dropped from sitemap | It says "Draft — not yet reviewed" about itself and carries seven `[TO CONFIRM]` slots. A legal page in that state should not be indexed. **Reverse both once it is finished.** |
| `/404` no longer answers 200 | `cleanUrls` exposed `404.html` at `/404` — a soft 404. Real misses always returned a true 404 and still do. |
| Intrinsic `width`/`height` on 24 work images | Removes layout shift. |
| Twelfth mobile card image created | `assets/work/m/pordeporte-app.webp` did not exist; that card fell back to the desktop crop on phones. |
| Structured data trimmed to what the page shows | `knowsAbout` now matches the visible service names; `availableLanguage` drops `es` on a monolingual site; the JSON-LD `image` matches `og:image` exactly. |
| Sitemap cleaned | `changefreq` and `priority` removed — Google ignores both. |
| `og:` tags and a `BreadcrumbList` on `/privacy` | |
| 8 decorative SVGs marked `aria-hidden` | |
| Honeypot field renamed, dwell threshold raised | `HANDOFF.md` documented the anti-spam design by name, in a public repo. |

## A correction

I told you earlier that the `FAQPage` schema was "the one most likely to earn a
rich result." **That is no longer true.** Google restricted FAQ rich results to
government and health sites in 2023 and
[removed the feature entirely in June 2026](https://developers.google.com/search/docs/appearance/structured-data/faqpage).
The markup is still valid, still matches the visible copy, and costs nothing, so
it stays — but it will not produce anything in Google. The `Organization` node
is the one doing real work.

---

## What to do next, in order

**1. Verify Search Console.** Everything measurable depends on it and nothing
else substitutes. Add a *Domain* property for `violacreative.com`, put the TXT
record it issues into Cloudflare (connect the Cloudflare connector and I'll add
it), mirror it into `dns/violacreative.com.zone`, then submit `sitemap.xml` and
run URL Inspection on `/` to force the recrawl that replaces the old listing.

**2. Create the Google Business Profile.** Packet is paste-ready in
`GOOGLE-BUSINESS-PROFILE.md`. Needs your Google account and ends in a video
verification Google runs against you. Once it exists I wire `LocalBusiness`
schema, `sameAs`, and a review link.

**3. Send me the studio facts.** Legal entity, street address, city, phone,
founding year, principals and their background. That unblocks the About page,
the `LocalBusiness` and `founder` schema, and the geographic signal — three
items in one pass.

**4. Extend the remaining project summaries.** Use documented engagement dates,
scope, and measured outcomes where a project can support them.

**5. Finish `/privacy`, then tell me.** Six `[TO CONFIRM]` slots left — entity,
address, jurisdiction, retention, date. I remove the `noindex` and put it back
in the sitemap the moment they are filled. (The fonts placeholder is already
resolved.)

**6. Ask clients to link to their project page.** A footer credit or case-study
mention can link directly to the work.

## Deliberately not doing

- **Meta keywords, keyword density, keywords in the domain.** Google's guide
  lists these under "not worth focusing on."
- **A `BreadcrumbList` on the homepage.** A one-item trail fails the two-item
  minimum.
- **Image, video or news sitemap entries.** Every image is discovered from a
  single crawled page; there is no video on the site.
- **`hreflang`.** Monolingual, single route.
- **Removing the `FAQPage` node.** Ineligible, but valid and free.
