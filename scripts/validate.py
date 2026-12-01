"""Check generated content, local links, assets, anchors, and catalog integrity."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=[]; self.h1=0; self.titles=0; self.missing_alt=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='h1': self.h1+=1
        if tag=='title': self.titles+=1
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag=='img' and 'alt' not in attrs: self.missing_alt+=1
        for key in ['href','src']:
            if attrs.get(key): self.links.append(attrs[key])

def main():
    catalog=json.loads((ROOT/'content/projects.json').read_text())
    errors=[]; pages={}
    files=list(ROOT.glob('*.html'))+list((ROOT/'projects').glob('*/*.html'))
    for path in files:
        page=Page(); page.feed(path.read_text()); pages[path.resolve()]=page
        if path.name.startswith('plot'): continue
        if page.h1!=1: errors.append(f'{path.relative_to(ROOT)}: expected one h1, got {page.h1}')
        if page.titles!=1: errors.append(f'{path.name}: expected one title')
        if len(page.ids)!=len(set(page.ids)): errors.append(f'{path.name}: duplicate IDs')
        if page.missing_alt: errors.append(f'{path.name}: missing image alt text')
    links=0
    for path,page in pages.items():
        for link in page.links:
            parsed=urlsplit(link)
            if parsed.scheme or parsed.netloc: continue
            target=(path.parent/unquote(parsed.path)).resolve() if parsed.path else path
            if not target.is_relative_to(ROOT): errors.append(f'{path.name}: link escapes site: {link}')
            elif not target.exists(): errors.append(f'{path.relative_to(ROOT)}: missing {link}')
            elif parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
                errors.append(f'{path.name}: missing anchor {link}')
            links+=1
    if len(catalog)!=len({p['slug'] for p in catalog}): errors.append('Duplicate project slugs')
    for p in catalog:
        path=ROOT/f'projects/{p["slug"]}/{p["slug"]}.html'
        if not path.exists(): errors.append(f'Missing project page: {p["slug"]}')
        if p['access']=='private' and f'href="{p["repo"]}"' in path.read_text(): errors.append(f'Private repository exposed as working public link: {p["slug"]}')
    for required in ['assets/site.css','assets/site.js','assets/favicon.svg','assets/social-preview.png','sitemap.xml','robots.txt','.nojekyll','demos/support-dashboard.html']:
        if not (ROOT/required).exists(): errors.append(f'Missing {required}')
    if errors:
        print('\n'.join(errors)); return 1
    print(f'PASS: {len(catalog)} projects, {len(pages)} HTML pages, {links} local links, unique anchors, image alt text, and required assets.')
    return 0

if __name__=='__main__': sys.exit(main())
