#!/usr/bin/env python3
"""Audit production HTML; advisory findings are separate from hard failures."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.lang=''; self.canonical=[]; self.alternates=[]; self.scripts=[]; self.styles=[]; self.images=[]; self.redirect=False; self.ids=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag=='html': self.lang=a.get('lang','')
        if tag=='meta' and a.get('http-equiv','').lower()=='refresh': self.redirect=True
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href',''))
        if tag=='link' and a.get('rel')=='alternate' and a.get('hreflang'): self.alternates.append((a['hreflang'],a.get('href','')))
        if tag=='script' and a.get('src'): self.scripts.append(a['src'])
        if tag=='link' and a.get('href') and 'stylesheet' in a.get('rel','').split(): self.styles.append(a['href'])
        if tag=='img': self.images.append(a)

def audit(root, analytics_expected=False):
    pages={}; errors=[]; notices=[]; external=Counter()
    for path in sorted(root.rglob('*.html')):
        p=Page(); p.feed(path.read_text(encoding='utf-8')); p.close()
        if p.redirect: continue
        rel=path.relative_to(root).as_posix(); pages[rel]=p
        expected='ru' if rel.startswith('ru/') else 'en'
        if p.lang!=expected: notices.append(f'{rel}: html lang={p.lang!r}, expected {expected}')
        if len(p.canonical)!=1: notices.append(f'{rel}: canonical count {len(p.canonical)}')
        for a in p.images:
            if 'alt' not in a: notices.append(f'{rel}: missing alt on {a.get("src","")}')
        for s in p.scripts:
            host=urlsplit(s).hostname
            if host: external[host]+=1
        trackers=sum('gc.zgo.at/count.js' in s for s in p.scripts)
        expected_trackers=int(analytics_expected and rel not in ('404.html','ru/404.html'))
        if trackers!=expected_trackers: errors.append(f'{rel}: GoatCounter scripts {trackers}, expected {expected_trackers}')
        if rel in ('index.html','ru/index.html','research/index.html','ru/research/index.html'):
            if any('katex' in s.lower() for s in p.scripts+p.styles): errors.append(f'{rel}: unnecessary KaTeX')
        if rel in ('index.html','ru/index.html'):
            if not any(a.get('src','').endswith('/images/profile-528.jpg') for a in p.images): errors.append(f'{rel}: reduced portrait missing')
        duplicates=[x for x,c in Counter(p.ids).items() if c>1]
        if duplicates: notices.append(f'{rel}: duplicate ids {duplicates}')
    for rel in ('index.html','ru/index.html'):
        if rel not in pages: errors.append(f'{rel}: missing home page')
    print(f'Checked {len(pages)} non-redirect HTML files')
    print('External script hosts:', dict(external))
    print(f'Advisory findings: {len(notices)}')
    for n in notices: print('NOTE:',n)
    for e in errors: print('ERROR:',e)
    return len(errors)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--site-dir',type=Path,required=True); p.add_argument('--analytics',action='store_true'); a=p.parse_args()
    raise SystemExit(bool(audit(a.site_dir,a.analytics)))
