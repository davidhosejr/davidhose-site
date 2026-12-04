import json, re, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content.json')))
E = html.escape

# Small line icons (24x24, drawn with the text colour)
ICON_MAIL = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5 12 13l8.5-6.5"/></svg>'
ICON_LINKEDIN = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.25v.01M12 17v-6.5M12 13.5c0-1.8 1.2-3 2.75-3S17 11.5 17 13.5V17"/></svg>'
ICON_INSTAGRAM = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.25 6.75v.01"/></svg>'


def paras(h):
    h = (h or '').replace('<br>', '</p><p>')
    out = [html.unescape(re.sub(r'<[^>]+>', '', x)).replace('\xa0', ' ').strip()
           for x in re.findall(r'<p>(.*?)</p>', h, re.S)]
    return [x for x in out if x]


def parse_desc(h):
    """Split the Squarespace description into labelled parts."""
    ps = paras(h)
    parts, cur = [], None
    for p in ps:
        if p.endswith(':') and len(p) < 20:
            cur = [p[:-1].strip(), []]
            parts.append(cur)
        elif cur:
            cur[1].append(p)
        else:
            parts.append([None, [p]])
    return parts


PAGES = []  # every page, for sitemap.xml


def person_ld():
    p = seo.PERSON
    return {
        '@context': 'https://schema.org', '@type': 'Person', '@id': seo.SITE + '/#david',
        'name': p['name'], 'jobTitle': p['job'], 'description': p['description'], 'url': seo.SITE + '/',
        'image': seo.SITE + p['image'], 'email': 'mailto:' + p['email'],
        'address': {'@type': 'PostalAddress', 'addressLocality': p['city'], 'addressRegion': p['region'], 'addressCountry': 'US'},
        'knowsAbout': p['knows_about'], 'sameAs': p['same_as'],
    }


def ld_tag(data):
    return '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def page(title, desc, active, body, path, ld=None):
    if path != '/404/':
        PAGES.append(path)
    nav = ''.join(
        f'<a href="{href}"{" aria-current=\"page\"" if active == key else ""}>{label}</a>'
        for key, label, href in [('work', 'Work', '/'), ('fun', 'Personal', '/personal/'),
                                 ('about', 'About', '/about/'), ('resume', 'Resume', '/David_Hose_Resume.pdf')])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="https://www.davidhose.com{path}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://www.davidhose.com{path}">
<meta property="og:image" content="https://www.davidhose.com/images/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png">{ld_tag(ld) if ld else ""}
<link rel="preload" href="/fonts/instrument-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
<script src="/js/cursor.js" defer></script>
</head>
<body>
<div class="wrap">

<header class="site-header">
  <a class="brand" href="/">
    <span class="brand-name">david hose</span>
    <span class="brand-tag">visual designer and illustrator</span>
  </a>
  <nav class="nav">{nav}</nav>
</header>

<main>
{body}
</main>

<footer class="site-footer">
  <span>&copy; David Hose</span>
  <nav class="social">
    <a href="https://www.linkedin.com/in/david-hose-41046a10" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn">{ICON_LINKEDIN}</a>
    <a href="https://instagram.com/davidhose333" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram">{ICON_INSTAGRAM}</a>
    <a href="mailto:david_hose@comcast.net" aria-label="Email" title="Email">{ICON_MAIL}</a>
  </nav>
</footer>

</div>
</body>
</html>
'''


def write(path, content):
    f = ROOT + path + 'index.html'
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w').write(content)


def client_of(p):
    for label, ps in parse_desc(p['description']):
        if label == 'Client':
            return ps[0] if ps else ''
    return ''


def dims(wh):
    return f' width="{wh[0]}" height="{wh[1]}"' if wh else ''


def grid(projects, photo, heading):
    cards = []
    for i, p in enumerate(projects):
        meta = client_of(p)
        cls = 'card-media photo' if photo(p) else 'card-media'
        cards.append(f'''  <a class="card" href="/{p['slug']}/">
    <div class="{cls}"><img src="{p['thumb_file']}"{dims(p.get('thumb_wh'))} alt="" loading="{'eager' if i < 4 else 'lazy'}"></div>
    <h2 class="card-title">{E(p['title'])}</h2>{f"""
    <p class="card-meta">{E(meta)}</p>""" if meta else ''}
  </a>''')
    # The page title is hidden on screen (the nav already shows where you are)
    # but read by screen readers and search engines.
    return f'<h1 class="visually-hidden">{E(heading)}</h1>\n<div class="grid">\n' + '\n'.join(cards) + '\n</div>'


PHOTO_SETS = {'beach', 'clouds', 'night', 'sunset', 'ubc-team-kit'}
is_photo = lambda p: p['slug'] in {'beach', 'clouds', 'night', 'sunset', 'wallpaper'}

home = d['sections']['home']
fun = d['sections']['fun']
home_desc = paras(home['description'])[0]

# Work (home page)
write('/', page(seo.HOME_TITLE, seo.HOME_DESC, 'work',
                 grid(home['projects'], is_photo, 'David Hose, icon designer and illustrator: selected work'), '/',
                 [person_ld(), {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'David Hose',
                                'url': seo.SITE + '/', 'author': {'@id': seo.SITE + '/#david'}}]))

# Fun
fun_desc = paras(fun['description'])[0]
write('/personal/', page(seo.PERSONAL_TITLE, fun_desc, 'fun', grid(fun['projects'], is_photo, 'Personal projects'), '/personal/'))

# Project pages
for section, key in [(home, 'work'), (fun, 'fun')]:
    ps = section['projects']
    for i, p in enumerate(ps):
        parts = parse_desc(p['description'])
        facts = [(l, ps_[0]) for l, ps_ in parts if l in ('Client', 'Role') and ps_]
        story = [(l, ps_) for l, ps_ in parts if l not in ('Client', 'Role')]
        facts_html = ''
        if facts:
            facts_html = '\n    <dl class="facts">\n' + '\n'.join(
                f'      <dt>{E(l)}</dt><dd>{E(v)}</dd>' for l, v in facts) + '\n    </dl>'
        story_html = ''
        for l, ps_ in story:
            if l:
                story_html += f'\n    <h2>{E(l)}</h2>'
            story_html += ''.join(f'\n    <p>{E(x)}</p>' for x in ps_)
        figs = []
        for n, it in enumerate(p['items']):
            cap = ' '.join(paras(it['body'])) or it.get('title', '')
            alt = cap or seo.ALTS.get(it['file'].split('?')[0]) or f"{p['title']}, image {n + 1}"
            figs.append(f'''  <figure>
    <img src="{it['file']}"{dims(it.get('wh'))} alt="{E(alt)}" loading="{'eager' if n < 2 else 'lazy'}">{f"""
    <figcaption>{E(cap)}</figcaption>""" if cap else ''}
  </figure>''')
        fig_cls = 'figures photos' if p['slug'] in PHOTO_SETS else 'figures'
        prev_p, next_p = ps[i - 1] if i > 0 else None, ps[i + 1] if i < len(ps) - 1 else None
        back_href, back_label = ('/', 'All work') if key == 'work' else ('/personal/', 'All personal projects')
        def pcard(q, cls, label):
            return (f'\n  <a class="{cls}" href="/{q["slug"]}/"><img src="{q["thumb_file"]}" alt="" loading="lazy">'
                    f'<span>{label}</span><strong>{E(q["title"])}</strong></a>')
        pager = '<nav class="pager">'
        pager += pcard(prev_p, 'prev', 'Previous') if prev_p else '\n  <span class="prev"></span>'
        pager += f'\n  <a class="all" href="{back_href}">{back_label}</a>'
        pager += pcard(next_p, 'next', 'Next') if next_p else '\n  <span class="next"></span>'
        pager += '\n</nav>'
        crumb = f'<a class="crumb" href="{back_href}">&larr; {back_label}</a>'

        first_text = next((x for _, ps_ in story for x in ps_), home_desc)
        body = f'''<article>
{crumb}
<header class="project-head">
  <div>
    <h1>{E(p['title'])}</h1>{facts_html}
  </div>
  <div class="text">{story_html}
  </div>
</header>

<div class="{fig_cls}">
{chr(10).join(figs)}
</div>

{pager}
</article>'''
        write(f"/{p['slug']}/", page(f"{seo.TITLES.get(p['slug'], p['title'])} | David Hose",
                                     seo.DESCS.get(p['slug'], first_text[:155]), key, body, f"/{p['slug']}/",
                                     {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': p['title'],
                                      'url': f"{seo.SITE}/{p['slug']}/", 'creator': person_ld()}))

# About
about_body = '''<div class="about">
  <img src="/images/david-hose-portrait-2.webp" width="392" height="393" alt="David Hose">
  <div>
    <h1>Hello, I’m David</h1>
    <p>I’m a Seattle-based visual designer and illustrator who creates product icons and icon systems that are clear, consistent, and thoughtfully designed. I’m passionate about the craft of iconography, and I love the challenge of making a small symbol say exactly the right thing.</p>
    <p><strong>Systems.</strong> I audit, define, and maintain icon libraries at scale, including a set of more than 4,500 icons. I write the guidelines that keep a large set coherent.</p>
    <p><strong>Craft.</strong> I design for pixel precision and optimize each icon across sizes, from first sketch to production-ready assets. Every detail matters to me, and I never tire of refining a form until it feels right.</p>
    <p><strong>Collaboration.</strong> I work closely with product teams, engineers, and stakeholders to make products feel clear and friendly.</p>
    <p>In a world where AI can generate an image in seconds, I believe judgment, taste, and empathy still make the difference in a symbol this small.</p>
    <p>Outside of work, I ride with a local race team, spend quality time with my family, and cook a mean chili.</p>
    <div class="contact">
      <h2>Contact</h2>
      <ul class="contact-list">
        <li>''' + ICON_MAIL + '''<a href="mailto:david_hose@comcast.net">david_hose@comcast.net</a></li>
        <li>''' + ICON_LINKEDIN + '''<a href="https://www.linkedin.com/in/david-hose-41046a10" target="_blank" rel="noopener">LinkedIn</a></li>
        <li>''' + ICON_INSTAGRAM + '''<a href="https://instagram.com/davidhose333" target="_blank" rel="noopener">Instagram</a></li>
      </ul>
    </div>
  </div>
</div>'''
write('/about/', page(seo.ABOUT_TITLE, seo.ABOUT_DESC, 'about', about_body, '/about/',
      {'@context': 'https://schema.org', '@type': 'ProfilePage', 'mainEntity': person_ld()}))

# 404
write('/404/', page('Page not found | David Hose', home_desc, None,
      '<div class="intro"><h1>Page not found</h1><p>That page has moved or no longer exists. <a href="/">Back to work</a>.</p></div>', '/404/'))
os.replace(ROOT + '/404/index.html', ROOT + '/404.html'); os.rmdir(ROOT + '/404')

# Sitemap and robots.txt, so search engines find every page
open(ROOT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{seo.SITE}{u}</loc></url>\n' for u in PAGES) + '</urlset>\n')
open(ROOT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {seo.SITE}/sitemap.xml\n')
print('ok')
