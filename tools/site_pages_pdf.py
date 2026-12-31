#!/usr/bin/env python3
"""Build docs/site-pages.pdf: every page on the Protocol site, what it's for,
whether it's on Google, and whether it needs a password.

Run from the repo root after adding, removing or renaming any page:
    python3 tools/site_pages_pdf.py
Needs Google Chrome (or Chromium) for the HTML-to-PDF step.
"""
import datetime, html, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'site-pages.pdf')
SITE = 'protocolcommercialcleaning.com'
SKIP_DIRS = {'_archive', '_build', 'node_modules', 'tools', 'docs', 'api', 'images', 'video', '.git'}

# Pages behind a login, and who signs in.
LOCKED = {
    '/team': ('Employees', 'Their own email + password (added on /team-admin)'),
    '/team-admin': ('Brenna only', 'ADMIN_PASSWORD (set in Vercel)'),
}
# Plain-English notes for pages whose meta description doesn't say enough.
NOTES = {
    '/team': 'Employee onboarding portal: first-week steps, handbook, how we clean, safety, keys and incidents, and the signed acknowledgment.',
    '/team-admin': 'Owner page to add employees, reset passwords, remove access, and see who signed the handbook.',
    '/team-login': 'Employee sign-in page. Linked as "Team Login" in the footer.',
    '/skills-quiz': 'Cleaning knowledge quiz for job applicants (80% to pass). Results are emailed to Brenna.',
    '/commercial-funnel': 'Ad landing page for the free walkthrough offer.',
    '/free-trial': 'QR code landing page: free walkthrough + free trial clean, how it works, sample checklist, booking form.',
    '/404': 'Shown when someone visits a page that doesn\'t exist.',
}
MAIN = ['/', '/about', '/commercial', '/contact', '/free-trial', '/service-areas', '/janitorial-services-tampa', '/blog']
INDUSTRY = ['/med-spa-cleaning', '/medical-dental-office-cleaning', '/restaurant-cleaning']
POLICY = ['/booking-policy', '/service-agreement', '/privacy-policy', '/terms-conditions']


def pages():
    sitemap = open(os.path.join(ROOT, 'sitemap.xml')).read() if os.path.exists(os.path.join(ROOT, 'sitemap.xml')) else ''
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
        for f in files:
            if not f.endswith('.html'):
                continue
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, ROOT)[:-5].replace(os.sep, '/')
            url = '/' if rel == 'index' else '/' + rel
            src = open(path, encoding='utf-8', errors='ignore').read()
            title = re.search(r'<title>(.*?)</title>', src, re.S)
            title = html.unescape(title.group(1).strip()) if title else url
            title = re.split(r'\s+\|\s+', title)[0]
            desc = re.search(r'<meta name="description" content="([^"]*)"', src)
            desc = html.unescape(desc.group(1)) if desc else ''
            noindex = bool(re.search(r'name="robots" content="[^"]*noindex', src, re.I))
            in_map = (f'{SITE}{url}<' in sitemap) or (url == '/' and f'{SITE}/<' in sitemap)
            yield {'url': url, 'title': title, 'desc': NOTES.get(url, desc), 'noindex': noindex, 'sitemap': in_map}


def group(p):
    u = p['url']
    if u in LOCKED: return 0
    if p['noindex']: return 1
    if u in MAIN: return 2
    if u in INDUSTRY: return 3
    if u.startswith('/commercial-cleaning-'): return 4
    if u.startswith('/blog/'): return 5
    if u in POLICY: return 6
    return 7

GROUPS = [
    ('Password required', 'Only people with a login can open these.'),
    ('Public, hidden from Google', 'Anyone with the link can open these, but they aren\'t in search results or the main menu.'),
    ('Main pages', 'Public and on Google.'),
    ('Industry pages', 'Public and on Google.'),
    ('City pages', 'Public and on Google.'),
    ('Blog posts', 'Public and on Google.'),
    ('Policies', 'Public and on Google.'),
    ('Other pages', 'Public.'),
]


def short(t, n=150):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '\u2026'


def build():
    allp = sorted(pages(), key=lambda p: (group(p), MAIN.index(p['url']) if p['url'] in MAIN else 0, p['url']))
    fonts = 'file://' + os.path.join(ROOT, 'tools', 'fonts') + '/'
    today = datetime.date.today().strftime('%B %-d, %Y')
    locked = sum(1 for p in allp if group(p) == 0)
    hidden = sum(1 for p in allp if group(p) == 1)
    public = len(allp) - locked - hidden

    sections = []
    for gi, (name, note) in enumerate(GROUPS):
        rows = [p for p in allp if group(p) == gi]
        if not rows:
            continue
        trs = []
        for p in rows:
            if gi == 0:
                who, how = LOCKED[p['url']]
                access = f'<span class="tag lock">Password</span><div class="sub">{html.escape(who)}: {html.escape(how)}</div>'
            elif p['noindex']:
                access = '<span class="tag hid">Public link</span><div class="sub">Not on Google</div>'
            else:
                access = '<span class="tag pub">Public</span><div class="sub">On Google' + ('' if p['sitemap'] else ' (not in sitemap)') + '</div>'
            trs.append(f'<tr><td class="pg"><b>{html.escape(p["title"])}</b><div class="url">{SITE}{html.escape(p["url"] if p["url"] != "/" else "")}</div></td>'
                       f'<td class="what">{html.escape(short(p["desc"]))}</td><td class="acc">{access}</td></tr>')
        sections.append(f'<section><h2>{name} <span class="count">{len(rows)}</span></h2><p class="note">{note}</p>'
                        f'<table><thead><tr><th style="width:34%">Page</th><th>What it\'s for</th><th style="width:22%">Access</th></tr></thead>'
                        f'<tbody>{"".join(trs)}</tbody></table></section>')

    doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Protocol website pages</title><style>
@font-face{{font-family:Playfair;src:url("{fonts}playfair-display-latin-700-normal.woff2")}}
@font-face{{font-family:Raleway;src:url("{fonts}raleway-latin-700-normal.woff2")}}
@font-face{{font-family:DMSans;src:url("{fonts}DMSans.ttf");font-weight:100 900}}
@page{{size:Letter;margin:0.6in 0.55in 0.7in}}
*{{box-sizing:border-box}}
body{{margin:0;font:9.6pt/1.45 DMSans,sans-serif;color:#2b2b2b}}
.cover{{background:#2e6d76;color:#fff;border-radius:14px;padding:26px 30px;position:relative;overflow:hidden;margin-bottom:18px}}
.cover:after{{content:"";position:absolute;top:18px;right:22px;width:96px;height:66px;background:radial-gradient(circle,#b2dddf 1.6px,transparent 2px) 0 0/14px 14px;opacity:.55}}
.cover img{{height:38px;display:block;margin-bottom:18px}}
.kick{{font:700 8pt Raleway,sans-serif;letter-spacing:1.4px;text-transform:uppercase;color:#b2dddf}}
h1{{font:700 25pt/1.1 Playfair,serif;margin:6px 0 8px}}
.cover p{{margin:0;font-size:10.5pt;opacity:.95}}
.stats{{display:flex;gap:10px;margin:0 0 20px}}
.stat{{flex:1;background:#e8f4f5;border-radius:10px;padding:10px 14px}}
.stat b{{display:block;font:700 18pt Playfair,serif;color:#1f5760}}
.stat span{{font:700 7.5pt Raleway,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#1f5760}}
section{{margin-bottom:16px}}
h2{{font:700 14pt Playfair,serif;margin:0 0 2px;color:#1f5760;break-after:avoid}}
.count{{font:700 8pt Raleway,sans-serif;background:#b2dddf;color:#1f5760;border-radius:99px;padding:2px 8px;vertical-align:middle;margin-left:4px}}
.note{{margin:0 0 6px;color:#6f6a60;font-size:9pt}}
table{{width:100%;border-collapse:collapse}}
thead{{display:table-header-group}}
th{{font:700 7pt Raleway,sans-serif;letter-spacing:1px;text-transform:uppercase;text-align:left;color:#1f5760;background:#e8f4f5;padding:6px 8px}}
td{{padding:7px 8px;border-bottom:1px solid #e2e2de;vertical-align:top}}
tr{{break-inside:avoid}}
.url{{color:#2e6d76;font-size:8.3pt;word-break:break-all}}
.what{{color:#3d3d3d;font-size:9pt}}
.tag{{display:inline-block;font:700 7pt Raleway,sans-serif;letter-spacing:.8px;text-transform:uppercase;border-radius:99px;padding:3px 8px}}
.lock{{background:#2e6d76;color:#fff}}.hid{{background:#f9eeda;color:#7a5410}}.pub{{background:#e5f4e4;color:#24672e}}
.sub{{font-size:8pt;color:#6f6a60;margin-top:3px}}
.foot{{margin-top:14px;color:#6f6a60;font-size:8pt;border-top:1px solid #e2e2de;padding-top:8px}}
</style></head><body>
<div class="cover"><img src="file://{ROOT}/images/protocol-logo-horizontal-white.svg"><div class="kick">Website page list</div>
<h1>Every page on {SITE}</h1><p>What each page is for, and who can open it. Updated {today}.</p></div>
<div class="stats"><div class="stat"><b>{len(allp)}</b><span>Total pages</span></div><div class="stat"><b>{locked}</b><span>Password required</span></div>
<div class="stat"><b>{hidden}</b><span>Public link, not on Google</span></div><div class="stat"><b>{public}</b><span>Public and on Google</span></div></div>
{"".join(sections)}
<div class="foot">Protocol Facility Services LLC &middot; Generated from the website code on {today}. Rebuilt whenever pages are added, removed or renamed.</div>
</body></html>'''

    chrome = next((shutil.which(c) for c in ('google-chrome', 'chromium', 'chromium-browser') if shutil.which(c)), None)
    if not chrome:
        sys.exit('Chrome or Chromium is needed to make the PDF.')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as t:
        t.write(doc)
    subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=3000', f'--print-to-pdf={OUT}', 'file://' + t.name],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.unlink(t.name)
    print(f'Wrote {OUT}: {len(allp)} pages ({locked} password, {hidden} hidden, {public} public)')


if __name__ == '__main__':
    build()
