# Builds doorlightpets.com/help from content.py: an index of the four groups, and one page for each, in English and
# Arabic. The look, header and footer come from rescue-terms.html, so the pages match the rest of the site.
# Run from the repo root: python3 _help-src/build.py
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '_help-src'))
from content import PERSONAS, UI  # noqa: E402

APP_AR = json.load(open(os.path.join(ROOT, '_help-src', 'app-ar.json'), encoding='utf-8'))
TEMPLATE = open(os.path.join(ROOT, 'rescue-terms.html'), encoding='utf-8').read()
STYLE = re.search(r'<style>(.*?)</style>', TEMPLATE, re.S).group(1)
LOCKUP = re.search(r'(<a class="lockup".*?</a>)', TEMPLATE, re.S).group(1)
FOOTER = re.search(r'(<footer>.*?</footer>)', TEMPLATE, re.S).group(1)
FOOTER = FOOTER.replace('<nav aria-label="Legal">', '<nav aria-label="Legal"><a href="/help/">Help</a>')

EXTRA = """
.bar .wrap nav{display:flex;gap:18px;align-items:center}
.langbtn{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:6px 14px;font:inherit;font-size:15px;cursor:pointer;min-height:40px}
html:not([data-lang="ar"]) .l-ar{display:none} html[data-lang="ar"] .l-en{display:none}
.l-ar{font-family:Alexandria,Tahoma,system-ui,sans-serif}
.crumb{color:var(--ink2);font-size:15px;margin:0 0 8px} .crumb a{color:var(--ink2)}
.lede{color:var(--ink2);font-size:19px;margin:0 0 28px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:8px 0 8px}
.card{display:block;text-decoration:none;color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px 20px 18px}
.card:hover{border-color:var(--amber)} .card h2{margin:0 0 6px!important;font-size:20px!important} .card p{margin:0;color:var(--ink2);font-size:15.5px}
.toc{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:14px 20px;margin:0 0 8px}
.toc p{margin:0 0 4px;font-weight:600} .toc ol{margin:0;padding-inline-start:22px} .toc li{margin:4px 0}
article{border-top:1px solid var(--line);padding-top:8px;margin-top:28px} article h2{margin-top:16px!important}
.ask{margin-top:44px;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.ask h2{margin:0 0 6px!important;font-size:19px!important} .ask p{margin:0}
.others{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px} .others a{border:1px solid var(--line);border-radius:999px;padding:6px 14px;text-decoration:none;color:var(--ink);font-size:15px;background:var(--surface)}
bdi{unicode-bidi:isolate;display:inline-block;max-width:100%}
.startnote{background:#FFEBC7;color:#13213C;border-radius:14px;padding:14px 18px;margin:0 0 24px} .startnote a{color:#13213C;font-weight:600}
"""

SCRIPT = """<script>
(function(){
  var q = new URLSearchParams(location.search).get('lang');
  var l = q === 'ar' || q === 'en' ? q : null;
  try { if (!l) l = localStorage.getItem('doorlight-lang'); } catch (e) {}
  function set(x){ var d = document.documentElement; d.dataset.lang = x; d.lang = x; d.dir = x === 'ar' ? 'rtl' : 'ltr';
    try { localStorage.setItem('doorlight-lang', x); } catch (e) {} }
  set(l === 'ar' ? 'ar' : 'en');
  document.addEventListener('DOMContentLoaded', function(){
    var b = document.getElementById('lang');
    if (b) b.addEventListener('click', function(){ set(document.documentElement.dataset.lang === 'ar' ? 'en' : 'ar'); });
  });
})();
</script>"""


def inline(text, lang):
    t = html.escape(text, quote=False)
    t = re.sub(r'\[\[(.+?)\]\]', r'<bdi dir="ltr" lang="en">\1</bdi>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'(?<![\w/>@])(hello@doorlightpets\.com)', r'<a href="mailto:\1">\1</a>', t)
    if lang == 'ar':
        t = re.sub(r'(<a href="mailto:[^"]+">)([^<]+)(</a>)', r'\1<bdi dir="ltr">\2</bdi>\3', t)
    return t


def blocks(text, lang):
    out = []
    for para in text.strip().split('\n\n'):
        lines = [x for x in para.split('\n') if x.strip()]
        i = 0
        while i < len(lines):
            line = lines[i]
            if re.match(r'^\d+\. ', line) or line.startswith('- '):
                ordered = bool(re.match(r'^\d+\. ', line))
                items = []
                while i < len(lines) and (re.match(r'^\d+\. ', lines[i]) if ordered else lines[i].startswith('- ')):
                    items.append(re.sub(r'^(\d+\. |- )', '', lines[i]))
                    i += 1
                tag = 'ol' if ordered else 'ul'
                out.append(f'<{tag}>' + ''.join(f'<li>{inline(x, lang)}</li>' for x in items) + f'</{tag}>')
            else:
                out.append(f'<p>{inline(line, lang)}</p>')
                i += 1
    return '\n'.join(out)


def article_text(a, lang):
    title, body = a[lang]
    if lang == 'ar' and body is None:
        body = APP_AR[a['id']]
    return title, body


def page(title_en, title_ar, desc, body_en, body_ar, depth):
    bar = (f'<header class="bar"><div class="wrap">{LOCKUP}<nav><a class="home" href="/">'
           f'<span class="l-en">{UI["en"]["home"]}</span><span class="l-ar">{UI["ar"]["home"]}</span></a>'
           f'<button class="langbtn" id="lang" type="button"><span class="l-en" lang="ar">{UI["en"]["lang"]}</span>'
           f'<span class="l-ar" lang="en">{UI["ar"]["lang"]}</span></button></nav></div></header>')
    return f"""<!doctype html> <html lang="en" dir="ltr"> <head> <meta charset="utf-8"> <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"> <title>{html.escape(title_en)} · Doorlight</title> <meta name="description" content="{html.escape(desc)}"> <meta name="theme-color" content="#13213C"> <link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"> {SCRIPT} <style>{STYLE}{EXTRA}</style> </head> <body> {bar} <main class="doc" id="main"><div class="wrap">
<div class="l-en" lang="en" dir="ltr">
{body_en}
</div>
<div class="l-ar" lang="ar" dir="rtl">
{body_ar}
</div>
</div></main> {FOOTER} </body> </html>
"""


START = {
    'en': '<p class="startnote"><strong>Joining Doorlight?</strong> <a href="/start/">Follow the step-by-step guide</a> to register and add your animals.</p>',
    'ar': '<p class="startnote"><strong>تنضمّون إلى دورلايت لأول مرة؟</strong> <a href="/start/">اتّبعوا الدليل خطوة بخطوة</a> لتسجيل جهة الإنقاذ وإضافة حيواناتكم.</p>',
}
START_PAGES = ('rescues', 'independent-rescuers')


def ask(lang):
    u = UI[lang]
    return (f'<section class="ask"><h2>{u["question"]}</h2><p>{u["email"]} '
            f'{inline("hello@doorlightpets.com", lang)}</p></section>')


def build():
    # Index
    parts = {}
    for lang in ('en', 'ar'):
        u = UI[lang]
        cards = ''.join(f'<a class="card" href="/help/{p["slug"]}/"><h2>{p[lang]["name"]}</h2><p>{p[lang]["card"]}</p></a>' for p in PERSONAS)
        parts[lang] = f'<h1>{u["title"]}</h1><p class="lede">{u["lede"]}</p>{START[lang]}<div class="cards">{cards}</div>{ask(lang)}'
    os.makedirs(os.path.join(ROOT, 'help'), exist_ok=True)
    open(os.path.join(ROOT, 'help', 'index.html'), 'w', encoding='utf-8').write(
        page(UI['en']['title'], UI['ar']['title'], 'Help for adopters, rescues and shelters, independent rescuers, and vets using Doorlight.', parts['en'], parts['ar'], 1))

    for p in PERSONAS:
        parts = {}
        for lang in ('en', 'ar'):
            u = UI[lang]
            arts = [(a['id'],) + article_text(a, lang) for a in p['articles']]
            toc = '<nav class="toc" aria-label="' + u['onThisPage'] + '"><p>' + u['onThisPage'] + '</p><ol>' + ''.join(
                f'<li><a href="#{lang}-{i}">{html.escape(t)}</a></li>' for i, t, _ in arts) + '</ol></nav>'
            body = ''.join(f'<article id="{lang}-{i}"><h2>{html.escape(t)}</h2>{blocks(b, lang)}</article>' for i, t, b in arts)
            others = ''.join(f'<a href="/help/{o["slug"]}/">{o[lang]["name"]}</a>' for o in PERSONAS if o is not p)
            parts[lang] = (f'<p class="crumb"><a href="/help/">{u["help"]}</a></p><h1>{p[lang]["name"]}</h1>'
                           f'<p class="lede">{inline(p[lang]["intro"], lang)}</p>{START[lang] if p["slug"] in START_PAGES else ""}{toc}{body}{ask(lang)}'
                           f'<p style="margin-top:28px;font-weight:600">{u["others"]}</p><div class="others">{others}</div>')
        d = os.path.join(ROOT, 'help', p['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
            page(f'Help for {p["en"]["name"].lower()}', p['ar']['name'], p['en']['intro'].split('[')[0].strip(), parts['en'], parts['ar'], 2))
    print('built', 1 + len(PERSONAS), 'pages')


if __name__ == '__main__':
    build()
