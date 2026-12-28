# Launch state

Live at **https://www.violacreative.com** — apex 308-redirects to www, Let's
Encrypt certificate issued for both, Cloudflare DNS-only (grey cloud).

Lighthouse on the production domain:

| | Performance | Accessibility | Best Practices | SEO |
|---|---|---|---|---|
| Desktop | 100 | 100 | 100 | 100 |
| Mobile | 85 | 100 | 100 | 100 |

Total page weight 273 KB. Mobile performance varies run to run between roughly
79 and 86; one run in four snapshots the page mid reveal-fade and reports both a
lower performance number and a handful of false contrast failures (it measures
`#BE2D18` part-way through its fade to opacity 1, not a colour that exists on the
page). Three consecutive runs: 85 / 86 / 85, accessibility 100 each time. The remaining mobile gap is first contentful paint at
3.2s, and it is almost entirely the render-blocking Google Fonts stylesheet — a
cross-origin round trip to `fonts.googleapis.com` before anything can paint.
Self-hosting the three families would remove it and likely take mobile past 90.
That was deliberately **not** done: the brief said to keep the Google Fonts links
as they are, and it is a real change to the `<head>`. It would also resolve the
Google Fonts disclosure in the privacy page. Worth a decision.

**Contact forms.** Both forms notify the studio inbox. Only the general
project form copies a direct address. See items 5 and 6 for delivery status.

# What still needs real material

The design is finished and the site is built to it. These are the places where the
site is currently shipping a placeholder, an unverified claim, or a missing piece.
Nothing here was invented to fill a hole — the gaps are left visible on purpose.

## Visible to visitors right now

**1. Portfolio imagery — now filled, but with live screenshots.**
Every `DROP IMAGERY` placeholder is gone. All twelve work cards, all twelve case
study panels and all six service rows now carry real imagery, captured headless
from the live sites.

The **work cards and case studies** use screenshots — desktop captures at
`assets/work/`, and portrait mobile captures at `assets/work/m/` served under
760px through a `<picture>` source. They are screenshots, not art direction:
they will drift as those sites change, and several were captured through cookie
banners and newsletter modals dismissed programmatically. If you have designed
case-study imagery it should replace these, same filenames.

The **six service rows** are not screenshots. They are purpose-drawn SVG panels
in `assets/svc/`, sharing one visual system. Nothing to replace unless you want
different art.

**2. Case study "WHAT CHANGED" copy is an instruction to the client — on all twelve.**
Every case study ends with a note addressed to you, not to a visitor. This is live
text on the page. THE PROBLEM and WHAT WE BUILT for the eight new projects were
written from what those products verifiably are and do; **WHAT CHANGED was left as
a placeholder on purpose**, because a business outcome is a factual claim about
your engagement and is not something to generate. The four originals:

| Case study | Current text |
|---|---|
| Aeroterra USA | "Add the outcome you would defend in a room — hours saved per analysis, consultant spend removed, or time-to-answer before and after." |
| Por El Deporte | "Add the number here — release cadence, conversion, or cost per order versus the previous setup." |
| SpatioTerra | "Add the real figure — record count, query time, or reporting hours removed each month." |
| BMG Kids | "The +38% conversion claim belongs here with the measurement window and the baseline, or it should come off the site." |

The eight new ones follow the same pattern ("Add the outcome — …"). All twelve
need real numbers or the block should come out.

**2b. The eight new case studies need your factual review.** THE PROBLEM and WHAT
WE BUILT describe what each product is, inferred from the live site — not from any
record of what you were actually engaged to do. Before launch, confirm each one
matches your real scope on that project, particularly Moen and Aeroterra where the
site is large and your involvement may have been a specific slice of it.

**3. Claims that are yours to confirm.**
- "EVERYTHING WE MAKE IS YOURS — CODE, DESIGN FILES AND DATA, IN YOUR ACCOUNTS."
  and the matching FAQ answer ("assigned to you in the contract").
- "We reply within two working days" — stated twice, in the contact section and
  in the last FAQ answer.

**3b. The process section now contradicts itself.** The lede was changed to "We
have kicked off full custom platforms in under a month", but the four cards
directly beneath it still read `WEEK 1` → `2–3 WEEKS` → `8–14 WEEKS` → `ONGOING`.
A visitor sees both in one screen: the lede promises under a month, the cards add
up to three or four. The FAQ also still says "Most projects are a few months with
a small senior team."

Pick one story. Either the cards come down to match the fast path, or the lede
reads as the exception it probably is — something like "We have kicked off full
custom platforms in under a month" followed by what the *typical* engagement
looks like. Both numbers are yours; they just cannot both be the headline.

**4. No social links.** The footer has none, because none were supplied. There is
space for them under GET IN TOUCH.

**5. Studio inbox.** As of December 27, 2026, the MX record for
`violacreative.com` points to `smtp.google.com`. Delivery to
`hello@violacreative.com` needs separate verification.

## Built, but needs your input to finish

**6. Contact forms.** Both post to `api/lead.js`, a Vercel function that sends
through Resend. Spam controls include a honeypot field, a 2.5-second minimum
dwell time and a per-IP throttle. The general form offers a `mailto:` fallback
if delivery fails.

The earlier delivery check confirmed receipt of the general project form’s
direct copy. E-commerce requests go only to `hello@violacreative.com`.
The consultation form shows a confirmation after the provider accepts a
request and keeps the form available if submission fails.

## Not built, because it needs a decision or real content

**7. Privacy page.** The consultation form is for project inquiries only.
Keep the notice out of the sitemap pending review of the entity,
jurisdiction and retention policy. Use only a business mailing address approved
for public use in commercial messages.

**8. No analytics.** Nothing is installed and no vendor was chosen. If you want
page-level numbers, Vercel Web Analytics is a one-line script tag with no cookie
banner implication; anything session-based will need a consent decision first.

**9. Cost/benefit chart.** The behaviour brief lists "cost/benefit chart — line
draws in on intersection". **There is no such markup in the approved design file.**
`main.js` keeps the `setupChart()` handler, which finds zero `[data-chart-line]`
elements and no-ops safely. Either the chart was removed between design revisions
(it exists in `Viola Creative v3/v4`) or it was never carried into the final. If
you want it, it needs to come back from the design file first — it was not
reconstructed here.

## Deliberate deviations from the design file

Two changes were made that are not pure extraction. Both are noted in the code.

- **Skip link `:focus` rule.** The design used the design tool's `style-focus`
  attribute, which that tool compiles into a class rule. Because the inline styles
  were kept as-is here, the base `left:-9999px` is an inline declaration and
  outranks a plain class rule, so the rule needs `!important` to apply. Verified
  to behave identically to the design.
- **`<noscript>` block.** With JavaScript off, the services accordion and the four
  case studies are unreachable — they are opened by script. A `<noscript>` style
  block unfolds both inline. It has no effect when JavaScript runs, and page
  geometry with JS enabled is byte-identical to the design.
