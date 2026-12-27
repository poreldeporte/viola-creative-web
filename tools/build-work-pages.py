"""Render the static portfolio cards, project pages, and sitemap."""
import html
import json
import pathlib
from string import Template

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = 'https://www.violacreative.com'
FACES = (ROOT / 'tools/fontface.css').read_text().rstrip().replace('url(assets/', 'url(../assets/')
DATA = json.loads((ROOT / 'tools/narratives.json').read_text())

LISTED = [project for project in DATA if project.get('listed', True)]
PROJECTS = {project['slug']: project for project in DATA}

esc = lambda s: html.escape(str(s), quote=True)
txt = lambda s: html.escape(str(s), quote=False)

CSS = """
  *{box-sizing:border-box}
  html,body{margin:0;padding:0}
  html{scroll-behavior:smooth}
  body{background:#F1ECE2;color:#15130E;font-family:'Space Grotesk',sans-serif;
    -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;overflow-x:clip}
  ::selection{background:#FF3D23;color:#fff}
  a{color:#BE2D18}
  :focus-visible{outline:2.5px solid #FF3D23;outline-offset:3px;border-radius:4px}
  img{max-width:100%}
  .mono{font-family:'Space Mono',monospace}
  .ital{font-family:'Instrument Serif',serif;font-weight:400;font-style:italic}

  .vc-skip{position:absolute;left:-9999px;top:8px;z-index:9999;background:#15130E;color:#F1ECE2;
    padding:12px 18px;border-radius:8px;font-size:14px;font-weight:600;text-decoration:none}
  .vc-skip:focus{left:16px!important}

  nav.site{position:sticky;top:0;z-index:400;display:flex;align-items:center;
    justify-content:space-between;gap:16px;padding:18px 5vw;
    background:rgba(241,236,226,.86);backdrop-filter:blur(10px);
    -webkit-backdrop-filter:blur(10px);border-bottom:1px solid rgba(21,19,14,.1)}
  nav.site .cta{text-decoration:none;background:#15130E;color:#F1ECE2;padding:11px 20px;
    border-radius:999px;font-weight:600;white-space:nowrap;font-size:14.5px}

  /* the wipe panel is added by JS, so with no JS the media is simply visible */
  .media{position:relative;overflow:hidden;display:block}
  .vc-cover{position:absolute;inset:0;background:#E4DCCB;z-index:2;display:block}

  .topbar{display:flex;justify-content:space-between;align-items:baseline;gap:20px;
    flex-wrap:wrap;padding:34px 5vw 16px;font-size:11.5px;letter-spacing:.14em;color:#6E675B}
  .topbar a{color:#6E675B;text-decoration:none}
  .topbar a:hover{color:#BE2D18}
  .rule{height:1px;margin:0 5vw;display:block;overflow:hidden}
  .rule i{display:block;height:100%;width:100%;background:rgba(21,19,14,.18)}

  .hero{width:100%;height:clamp(300px,64vh,660px);margin-top:26px}
  .hero picture{display:block;height:100%}
  .hero img{width:100%;height:100%;object-fit:cover;object-position:50% 0%;display:block}

  .band{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.62fr) minmax(0,1.55fr);
    gap:clamp(28px,4vw,72px);padding:clamp(52px,8vh,110px) 5vw;align-items:start}
  /* the narrative is long; hold the name and the rail alongside it rather than
     leaving a column of dead space */
  .band > .who,.band > .meta{position:sticky;top:104px}
  /* sized to fit the rail: "The Mindful Network" wraps, "Moen" does not, and
     neither may spill past the column and get clipped by .clip */
  h1{font-size:clamp(38px,4.1vw,68px);font-weight:700;letter-spacing:-.038em;
    line-height:.94;margin:0;overflow-wrap:break-word;hyphens:none}
  .clip{display:block;overflow:hidden;padding-bottom:.08em}
  .kicker{font-size:11.5px;letter-spacing:.16em;color:#BE2D18;margin:0 0 20px}

  .meta dl{margin:0}
  .meta dt{font-size:10.5px;letter-spacing:.15em;color:#BE2D18;margin:0 0 6px}
  .meta dd{margin:0 0 22px;font-size:15px;line-height:1.5;color:#15130E}
  .meta dd span{display:block;color:#5d574c}
  .meta a{color:#15130E;text-decoration:underline;text-underline-offset:3px;
    text-decoration-color:rgba(21,19,14,.3)}

  .story p{margin:0 0 22px;font-size:clamp(16.5px,1.25vw,19px);line-height:1.6;
    color:#3c382f;text-wrap:pretty;max-width:62ch}
  .story p:last-child{margin-bottom:0}

  .quote{display:grid;grid-template-columns:1.25fr .75fr;gap:clamp(28px,5vw,80px);
    align-items:center;padding:clamp(46px,7vh,96px) 5vw}
  .quote blockquote{margin:0;font-size:clamp(26px,3.4vw,52px);line-height:1.12;
    letter-spacing:-.028em;text-wrap:balance}
  .quote.solo{grid-template-columns:1fr;justify-items:center;text-align:center}
  .quote.solo blockquote{max-width:22ch}
  /* a bare screenshot in a rounded box read as unfinished and ran off the
     bottom of the section; give it a real handset and a fixed aspect so every
     project frames identically */
  .quote .device{width:100%;max-width:284px;margin-left:auto;aspect-ratio:9/19.5;
    background:#15130E;border-radius:36px;padding:9px;
    box-shadow:0 34px 80px rgba(21,19,14,.24),0 0 0 1px rgba(21,19,14,.1)}
  .quote .screen{position:relative;overflow:hidden;width:100%;height:100%;
    border-radius:28px;background:#0d0c0a;display:block}
  .quote .screen img{width:100%;height:100%;object-fit:cover;object-position:50% 0%;
    display:block}
  .quote .notch{position:absolute;top:9px;left:50%;transform:translateX(-50%);
    width:58px;height:5px;border-radius:3px;background:rgba(241,236,226,.32);z-index:3}

  .next{padding:clamp(46px,7vh,96px) 5vw clamp(60px,9vh,120px)}
  .next h2{font-size:11.5px;letter-spacing:.16em;color:#BE2D18;font-weight:400;margin:0 0 26px}
  .next ul{list-style:none;margin:0;padding:0;display:grid;
    grid-template-columns:1fr 1fr;gap:clamp(20px,3vw,46px)}
  .next a{text-decoration:none;color:inherit;display:block}
  .next .media{border-radius:16px;border:1px solid rgba(21,19,14,.14);
    aspect-ratio:16/9;background:#0d0c0a}
  .next picture{display:block;height:100%}
  .next .media img{width:100%;height:100%;object-fit:cover;object-position:50% 0%;display:block}
  .next h3{font-size:clamp(21px,2.2vw,31px);font-weight:700;letter-spacing:-.028em;
    margin:16px 0 4px}
  .next p{margin:0;font-size:11.5px;letter-spacing:.12em;color:#6E675B}
  .next a:hover h3{color:#BE2D18}

  .cta{background:#15130E;color:#F1ECE2;padding:clamp(52px,8vh,110px) 5vw}
  .cta h2{font-size:clamp(30px,4.4vw,64px);font-weight:700;letter-spacing:-.035em;
    line-height:1.02;margin:0 0 30px;max-width:18ch}
  .cta .acts{display:flex;gap:12px;flex-wrap:wrap}
  .primary{display:inline-flex;align-items:center;gap:10px;text-decoration:none;
    background:#BE2D18;color:#fff;padding:16px 30px;border-radius:999px;
    font-weight:600;font-size:15.5px}
  .ghost{display:inline-flex;align-items:center;gap:10px;text-decoration:none;
    color:#F1ECE2;padding:16px 28px;border-radius:999px;font-weight:600;font-size:15.5px;
    border:1.5px solid rgba(241,236,226,.32)}

  footer{background:#15130E;color:rgba(241,236,226,.56);padding:26px 5vw 34px;
    font-size:11px;letter-spacing:.08em;display:flex;justify-content:space-between;
    flex-wrap:wrap;gap:14px;border-top:1px solid rgba(241,236,226,.14)}
  footer a{color:rgba(241,236,226,.76);text-decoration:underline;
    text-underline-offset:3px;text-decoration-color:rgba(241,236,226,.4)}

  @media (max-width:1000px){
    .band{grid-template-columns:1fr;gap:34px}
    .band > .who,.band > .meta{position:static}
    .quote{grid-template-columns:1fr;gap:34px}
    .quote .device{margin:0 auto;max-width:250px}
    .next ul{grid-template-columns:1fr}
    .hero{height:clamp(240px,44vh,420px)}
  }
  @media (prefers-reduced-motion:reduce){
    html{scroll-behavior:auto}
    *{animation-duration:.001ms!important;transition-duration:.001ms!important}
  }
"""


CASE_CSS = """
  .case-intro{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);
    gap:clamp(24px,5vw,80px);align-items:center;padding:clamp(30px,5vh,66px) 5vw 36px}
  .case-intro h1{font-size:clamp(46px,6.15vw,96px);line-height:.98;letter-spacing:-.05em;
    text-wrap:balance}
  .case-intro .kicker{margin:0 0 14px}
  .case-lead p{margin:0 0 18px;max-width:54ch;color:#3c382f;
    font-size:clamp(17px,1.45vw,22px);line-height:1.5;text-wrap:pretty}
  .case-pdf{display:inline-flex;align-items:center;gap:10px;min-height:46px;padding:0 18px;
    border:1px solid #BE2D18;border-radius:999px;text-decoration:none;font-weight:600;font-size:15px}
  .case-pdf:hover{color:#fff;background:#BE2D18}

  .case-hero{margin:0 5vw}
  .case-hero .media{padding:clamp(12px,3vw,44px);background:#E1D8C9;border-radius:20px}
  .case-hero picture{display:block;overflow:hidden;max-width:1160px;margin:auto;
    border-radius:10px;box-shadow:0 8px 28px rgba(21,19,14,.14)}
  .case-hero img,.case-image img{display:block;width:100%;height:auto}
  .case-note,.case-image figcaption{color:#5d574c;font-size:13px;line-height:1.45}
  .case-note{margin:12px 0 0}

  .case-body{display:grid;grid-template-columns:minmax(150px,1fr) minmax(0,4.5fr);
    gap:clamp(26px,5vw,86px);align-items:start;padding:clamp(44px,8vw,112px) 5vw}
  .case-body .meta{position:sticky;top:102px}
  .case-section + .case-section{border-top:1px solid rgba(21,19,14,.18);
    margin-top:clamp(38px,6vw,78px);padding-top:clamp(36px,5vw,64px)}
  .case-section h2{margin:0 0 14px;font-size:clamp(26px,3.25vw,48px);
    line-height:1.08;letter-spacing:-.038em;text-wrap:balance}
  .case-section p{margin:0 0 22px;max-width:64ch;color:#3c382f;
    font-size:clamp(16px,1.3vw,19px);line-height:1.6;text-wrap:pretty}
  .case-images{display:flex;align-items:flex-start;gap:clamp(12px,2vw,28px)}
  .case-image{flex:1;min-width:0;margin:0}
  .case-image.portrait{flex:0 0 clamp(140px,19vw,245px)}
  .case-image a{display:block;scroll-margin-top:90px;border:1px solid rgba(21,19,14,.18);border-radius:10px;
    overflow:hidden;background:#E1D8C9}
  .case-image a:hover{border-color:#BE2D18}
  .case-image figcaption{margin-top:8px}

  @media (max-width:760px){
    .case-intro,.case-body{grid-template-columns:1fr}
    .case-body .meta{position:static}
    .case-body .meta dl{display:grid;grid-template-columns:auto minmax(0,1fr);
      align-items:baseline;gap:12px 18px}
    .case-body .meta dt,.case-body .meta dd{margin:0}
    .case-images{flex-direction:column}
    .case-image{width:100%;flex:none}
    .case-image.portrait{width:min(72%,245px);flex:none;align-self:center}
  }
"""


def picture(project, *, mobile, eager=False):
    source = (f'<source media="(max-width:760px)" srcset="/{esc(project["mobile"])}">'
              if mobile else '')
    priority = 'fetchpriority="high"' if eager else 'loading="lazy"'
    width, height = project.get('width', 1400), project.get('height', 700)
    return (f'<picture>{source}<img src="/{esc(project["img"])}" width="{width}" height="{height}" '
            f'decoding="async" {priority} alt="{esc(project["alt"])}"></picture>')


def pdf_link(project, label, css_class):
    return (f'<a class="{css_class}" href="/assets/case-studies/{esc(project["slug"])}.pdf" '
            f'target="_blank" rel="noopener" aria-label="Read the {esc(project["name"])} case study (PDF)">'
            f'{label} <span aria-hidden="true">↗</span></a>')


def case_study(project, study, meta):
    sections = []
    for section in study['sections']:
        figures = []
        for view in section['images']:
            portrait = ' portrait' if view['height'] > view['width'] else ''
            src = f'/{esc(view["src"])}'
            figures.append(f'''          <figure class="case-image{portrait}">
            <a href="{src}" target="_blank" rel="noopener" aria-label="View full-size image of {esc(view['alt'])}">
              <img src="{src}" width="{view['width']}" height="{view['height']}"
                   alt="{esc(view['alt'])}" loading="lazy" decoding="async">
            </a>
            <figcaption>{txt(view['caption'])}</figcaption>
          </figure>''')
        gallery = '\n'.join(figures)
        sections.append(f'''        <section class="case-section">
          <h2>{txt(section['title'])}</h2>
          <p>{txt(section['text'])}</p>
          <div class="case-images">
{gallery}
          </div>
        </section>''')
    story = '\n'.join(sections)
    return f'''    <header class="case-intro">
      <div>
        <p class="kicker mono">{txt(project['kicker'])}</p>
        <h1>{txt(project['name'])}</h1>
      </div>
      <div class="case-lead">
        <p>{txt(study['intro'])}</p>
        {pdf_link(project, 'Read the case study (PDF)', 'case-pdf')}
      </div>
    </header>
    <figure class="case-hero">
      <div class="media" data-cover>{picture(project, mobile=True, eager=True)}</div>
      <figcaption class="case-note">{txt(study['note'])}</figcaption>
    </figure>
    <div class="case-body">
      <aside class="meta" aria-label="Project details"><dl>
{meta}
      </dl></aside>
      <div>
{story}
      </div>
    </div>'''


def project_summary(p, meta):
    name = p['name']
    m_img = f"../{p['phone']}" if p.get('phone') else None
    story = '\n'.join(f'        <p>{txt(par)}</p>' for par in p['paragraphs'])
    solo = '' if m_img else ' solo'
    device = (f'''      <div class="device">
        <span class="screen media" data-cover data-delay="120">
          <span class="notch"></span>
          <img src="{m_img}" width="620" height="1344" loading="lazy" decoding="async"
               alt="{esc(name)} on a phone">
        </span>
      </div>''' if m_img else '')

    return f'''    <div class="hero media" data-cover>
      {picture(p, mobile=True, eager=True)}
    </div>

    <div class="band">
      <div class="who">
        <p class="kicker mono">{esc(p['kicker'])}</p>
        <h1><span class="clip"><span data-line style="display:block">{txt(name)}</span></span></h1>
      </div>
      <div class="meta">
        <dl>
{meta}
        </dl>
      </div>
      <div class="story">
{story}
      </div>
    </div>

    <span class="rule"><i data-rule></i></span>
    <div class="quote{solo}">
      <blockquote><span class="ital">&ldquo;</span>{txt(p['pullQuote'])}<span class="ital">&rdquo;</span></blockquote>
{device}
    </div>'''


def page(p, nxt):
    slug, name = p['slug'], p['name']
    url = f'{SITE}/work/{slug}'
    study = p.get('caseStudy')
    desc = study['intro'] if study else p['paragraphs'][0][:290]

    rows = []
    if not study or p.get('client'):
        rows.append(('CLIENT', txt(p.get('client', name))))
    rows.extend([
        ('SECTOR', txt(p['sector'])),
        ('SERVICES', ''.join(f'<span>{txt(service)}</span>' for service in p['services'])),
    ])
    if p.get('status'):
        rows.append(('STATUS', txt(p['status'])))
    visit = ''
    if p.get('url'):
        external = f'href="{esc(p["url"])}" target="_blank" rel="noopener noreferrer"'
        rows.append(('SITE', f'<a {external}>{esc(p["host"])} &#8599;</a>'))
        visit = f'      <a class="ghost" {external}>Visit {esc(p["host"])} &#8599;</a>'
    for resource in p.get('resources', []):
        rows.append((txt(resource['label']),
                     f'<a href="{esc(resource["url"])}" target="_blank" rel="noopener noreferrer">'
                     f'{txt(resource["name"])} &#8599;</a>'))
    for related in p.get('related', []):
        project = PROJECTS[related['slug']]
        rows.append((txt(related['label']), f'<a href="/work/{project["slug"]}">{txt(project["name"])}</a>'))
    meta = '\n'.join(f'          <dt class="mono">{label}</dt><dd>{value}</dd>' for label, value in rows)
    content = case_study(p, study, meta) if study else project_summary(p, meta)

    nxt_items = '\n'.join(f'''          <li><a href="/work/{n['slug']}">
            <span class="media" data-cover data-delay="{i * 90}">{picture(n, mobile=bool(n.get('caseStudy')))}</span>
            <h3>{txt(n['name'])}</h3><p class="mono">{esc(n['oneLiner']).upper()}</p>
          </a></li>''' for i, n in enumerate(nxt))

    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Work', 'item': f'{SITE}/#work'},
            {'@type': 'ListItem', 'position': 3, 'name': name}]},
        {'@type': 'CreativeWork', '@id': f'{url}#work', 'name': name, 'headline': name,
         'description': desc, 'url': url, 'image': f'{SITE}/{p["img"]}',
         'about': p['sector'], 'keywords': ', '.join(p['services']),
         'creator': {'@type': 'Organization', 'name': 'Viola Creative',
                     '@id': f'{SITE}/#organization'}}]}

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{txt(name)}, {txt(p['sector'])} | Viola Creative</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(name)}, {esc(p['sector'])} | Viola Creative">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Viola Creative">
<meta property="og:image" content="{SITE}/{p['img']}">
<meta property="og:image:alt" content="{esc(p['alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/{p['img']}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#F1ECE2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="../assets/fonts/space-grotesk-400.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="../assets/fonts/space-grotesk-700.woff2">
<style>
{FACES}
{CSS}{CASE_CSS if study else ''}</style>
<script src="../assets/work.js" defer></script>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
  <a href="#main" class="vc-skip">Skip to content</a>
  <nav class="site">
    <a href="/" aria-label="Viola Creative, home" style="text-decoration:none;display:flex;align-items:center"><img src="../assets/logo-dark.webp" alt="Viola Creative" width="842" height="207" style="height:26px;width:auto;display:block"></a>
    <a class="cta" href="/#contact">Start a project</a>
  </nav>

  <main id="main">
    <nav class="topbar mono" aria-label="Breadcrumb">
      <span><a href="/">HOME</a> / <a href="/#work">WORK</a> / <span aria-current="page" style="color:#15130E">{esc(name).upper()}</span></span>
    </nav>
    <span class="rule"><i data-rule></i></span>

{content}

    <span class="rule"><i data-rule></i></span>

    <section class="next">
      <h2 class="mono">MORE WORK</h2>
      <ul>
{nxt_items}
      </ul>
    </section>
  </main>

  <section class="cta">
    <h2>Tell us what you&rsquo;re <span class="ital" style="color:#FF3D23">building.</span></h2>
    <div class="acts">
      <a class="primary" href="/#contact">Start {esc(p['start'])} &rarr;</a>
{visit}
    </div>
  </section>
  <footer>
    <span>&copy; 2026 VIOLA CREATIVE &nbsp;&middot;&nbsp; <a href="/privacy">PRIVACY</a></span>
    <span><a href="/#work">ALL WORK</a></span>
  </footer>
</body>
</html>
'''


def build_home():
    template = Template((ROOT / 'tools/work-card.html').read_text().rstrip())
    cards = []
    for project in LISTED:
        study = project.get('caseStudy')
        action = 'Read case study' if study else 'View project'
        pdf = ('\n              ' + pdf_link(project, 'PDF', 'work-pdf')) if study else ''
        cards.append(template.substitute(
            slug=esc(project['slug']), name=txt(project['name']), summary=txt(project['cardText']),
            picture=picture(project, mobile=bool(study)), action=action,
            action_label=esc(f"{action}: {project['name']}"), pdf=pdf,
        ))
    home = ROOT / 'index.html'
    start = '      <!-- project cards -->'
    end = '      <!-- end project cards -->'
    before, region = home.read_text().split(start)
    _, after = region.split(end)
    home.write_text(before + start + '\n' + '\n'.join(cards) + '\n' + end + after)


def build():
    build_home()
    directory = ROOT / 'work'
    directory.mkdir(exist_ok=True)
    for i, project in enumerate(DATA):
        # Keep direct links to past projects while rotating only the current portfolio.
        others = DATA[i + 1:] + DATA[:i]
        following = [item for item in others if item.get('listed', True)][:2]
        (directory / f"{project['slug']}.html").write_text(page(project, following))
    print(f'wrote {len(DATA)} project pages')

    urls = [f'{SITE}/', f'{SITE}/ecommerce'] + [f"{SITE}/work/{project['slug']}" for project in LISTED]
    (ROOT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{url}</loc></url>\n' for url in urls)
        + '</urlset>\n'
    )
    print(f'sitemap.xml: {len(urls)} urls')


if __name__ == '__main__':
    build()
