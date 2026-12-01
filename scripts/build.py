"""Generate a buildless GitHub Pages portfolio using only Python's standard library."""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://lmlukoseviciute.github.io/everything-data-2.0/'
PROJECTS = json.loads((ROOT / 'content/projects.json').read_text())
EMAIL = 'lmlukoseviciute@gmail.com'
CATEGORIES = ['All', 'Data engineering', 'Analytics engineering', 'Data analysis', 'ML & AI']

def art(kind='analysis', big=False):
    if big:
        return '''<svg class="hero-art" viewBox="0 0 420 340" fill="none" aria-hidden="true"><rect x="76" y="78" width="156" height="236" fill="#e3e3d8"/><rect x="202" y="39" width="92" height="97" fill="#a5b39a"/><rect x="142" y="271" width="214" height="39" fill="#506a56"/><path d="M33 282H393M222 11V321M92 310C92 178 148 80 275 67" stroke="#343d30" stroke-width="1.2"/><circle cx="296" cy="93" r="68" stroke="#343d30" stroke-width="1.2"/><path d="M271 151V328M281 151V328M291 151V328M301 151V328M95 183H245M95 193H245M95 203H245M95 213H245M95 223H245" stroke="#343d30" stroke-width="1"/></svg>'''
    drawings = {
      'pipeline':'<rect x="10" y="49" width="40" height="44" fill="#c6cdbd"/><rect x="66" y="58" width="36" height="36" fill="#5a725e"/><path d="M8 62h40v40H8zM36 31h37v40H36zM65 12h36v47H65z" stroke="#495841" fill="none"/>',
      'model':'<rect x="17" y="13" width="69" height="27" fill="#c6cdbd"/><rect x="66" y="13" width="27" height="27" fill="#536d57"/><path d="M15 49h80M15 60h80M15 71h80M15 82h80M15 93h80M15 49v44M95 49v44M58 49v44" stroke="#55664a"/>',
      'agent':'<circle cx="54" cy="55" r="24" fill="#d5dcca"/><circle cx="54" cy="55" r="40" stroke="#74846a" fill="none"/><path d="M14 55h80M54 15v80" stroke="#52634a"/><rect x="45" y="46" width="18" height="18" fill="#526b56"/><circle cx="54" cy="15" r="5" fill="#526b56"/><circle cx="94" cy="55" r="5" fill="#526b56"/>',
      'analysis':'<rect x="15" y="36" width="66" height="62" fill="#d2d7c8"/><path d="M18 97L78 37L97 97Z" fill="#9fac96"/><circle cx="79" cy="19" r="9" fill="#536b56"/><path d="M17 25v74h82M17 99l62-62" stroke="#4b5e46"/>'
    }
    return f'<svg class="project-art" viewBox="0 0 112 112" fill="none" aria-hidden="true">{drawings.get(kind,drawings["analysis"])}</svg>'

def shell(title, description, body, path='index.html', current=''):
    prefix = '../' * (len(Path(path).parts)-1)
    nav = ''.join(f'<a href="{prefix}{href}"'+(' aria-current="page"' if key==current else '')+(' class="contact-link"' if key=='contact' else '')+f'>{label}</a>' for key,href,label in [('projects','projects.html','Projects'),('about','about.html','About'),('gallery','gallery.html','Gallery'),('contact','contact.html','Get in touch')])
    canonical = BASE + ('' if path=='index.html' else path)
    structured = {'@context':'https://schema.org','@type':'WebSite','name':'Laima | Everything Data','url':BASE,'description':description,'author':{'@type':'Person','name':'Laima Lukoseviciute','url':BASE+'about.html'}}
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)} | Everything Data</title><meta name="description" content="{escape(description,quote=True)}"><meta name="theme-color" content="#f6f4ef"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)} | Everything Data"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{BASE}assets/social-preview.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/site.css"><script defer src="{prefix}assets/site.js"></script><script type="application/ld+json">{json.dumps(structured)}</script></head>
<body><a class="skip-link" href="#main">Skip to content</a><div class="wrap"><header class="site-header"><a class="brand" href="{prefix}index.html" aria-label="Laima, Everything Data home"><span class="brand-name">Laima</span><span class="brand-divider">/</span><span class="brand-subtitle">Everything Data</span></a><button class="menu-toggle" aria-expanded="false" aria-controls="navigation" hidden>Menu</button><nav class="nav" id="navigation" aria-label="Main navigation">{nav}</nav></header><main id="main">{body}</main><footer class="footer"><p>Curiosity, with a little structure.<br><span class="small">© 2026 Laima Lukoseviciute</span></p><div class="footer-links"><a href="https://github.com/lmlukoseviciute">GitHub</a><a href="https://www.linkedin.com/in/laima-lukoseviciute">LinkedIn</a><a href="mailto:{EMAIL}">Email</a></div></footer></div><dialog class="lightbox" id="image-viewer" aria-label="Expanded visualization"><button type="button">Close image</button><img alt=""><p></p></dialog></body></html>'''

def write(path, title, description, body, current=''):
    target=ROOT/path; target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(shell(title,description,body,path,current))

def project_path(p): return f'projects/{p["slug"]}/{p["slug"]}.html'

def rows(projects):
    out=[]
    for p in projects:
        search=escape(' '.join([p['title'],p['summary'],*p['stack'],*p['categories']]).lower(),quote=True)
        out.append(f'''<article class="project-row" data-project data-categories="{escape('|'.join(p['categories']),quote=True)}" data-search="{search}">{art(p['kind'])}<div class="project-info"><h3><a class="project-title" href="{project_path(p)}">{escape(p['title'])}</a></h3><p>{escape(p['summary'])}</p></div><div class="project-meta"><span class="category">{escape(p['categories'][0])}</span><span class="stack">{escape(' · '.join(p['stack'][:4]))}</span></div></article>''')
    return '<div class="project-list">'+''.join(out)+'</div>'

def filters():
    return '<div class="filters" role="group" aria-label="Filter projects by discipline" data-filter-controls hidden>'+''.join(f'<button type="button" class="filter" data-filter="{escape(c,quote=True)}" aria-pressed="{str(c=="All").lower()}">{escape(c)}</button>' for c in CATEGORIES)+'</div>'

def page_hero(eyebrow,title,intro):
    return f'<header class="page-hero"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p class="lead">{intro}</p></header>'

def build():
    homepage=f'''<section class="hero"><div><p class="eyebrow">Data · Systems · Insight</p><h1>Thoughtful systems.<em>Meaningful insights.</em></h1><p class="intro">I’m Laima. I work across data analysis, engineering, and automation—connecting raw data to useful outcomes.</p><div class="button-row"><a class="button" href="#selected-work">View selected work</a><a class="text-link" href="about.html">A little about me</a></div></div>{art(big=True)}</section>
<section id="selected-work" aria-labelledby="selected-title"><div class="section-head"><h2 id="selected-title">Selected projects</h2><a class="text-link" href="projects.html">Explore all {len(PROJECTS)} projects</a></div>{rows([PROJECTS[0],PROJECTS[1],PROJECTS[3]])}<div class="under-list"><p class="small">A selection across the data lifecycle.</p><a class="text-link" href="projects.html?category=ML+%26+AI">Explore machine learning &amp; AI</a></div></section>
<section class="capabilities" aria-label="Areas of work"><div><p class="eyebrow">Collect &amp; connect</p><h2>Data engineering</h2><p>Scraping, ingestion, and orchestration. Building a dependable path from source records to usable data.</p></div><div><p class="eyebrow">Model &amp; validate</p><h2>Analytics engineering</h2><p>SQL transformations, shared definitions, and data quality checks. Making reporting easier to trust and reproduce.</p></div><div><p class="eyebrow">Explore &amp; explain</p><h2>Analysis &amp; machine learning</h2><p>Exploratory analysis, experiments, predictive models, and visualizations. Asking better questions of the data.</p></div></section>
<section class="about-strip"><h2>A scientific mind.<br><em>A builder’s curiosity.</em></h2><div><p>My background in Systems Biology and Microbiology shaped the way I work: start with a question, examine the evidence, and make the reasoning clear. Today, that curiosity extends to data pipelines, analytical models, and useful tools.</p><a class="text-link" href="about.html">More about my background</a></div></section>'''
    write('index.html','Laima — Data, systems & insight','A portfolio of data engineering, analytics engineering, data analysis, and machine learning projects by Laima Lukoseviciute.',homepage)
    catalog=page_hero('The project collection','Work, from source<br>to insight.','Pipelines, analytical models, experiments, and visual stories. Explore the questions, the process, and the details behind each project.')
    catalog+=f'''<section class="catalog" data-catalog aria-label="Project collection"><div class="search-row"><div class="search-control" data-filter-controls hidden><label for="project-search">Search</label><input id="project-search" type="search" placeholder="Try Python, dbt, or public health" autocomplete="off"></div><p class="results-count" data-count aria-live="polite">{len(PROJECTS)} projects</p></div>{filters()}{rows(PROJECTS)}<div class="empty-state" data-empty hidden><h2>No projects match these filters.</h2><p>Try a different search or explore the full collection.</p><button class="button secondary" data-reset>Clear filters</button></div><noscript><p>All projects are shown. Enable JavaScript to search and filter the collection.</p></noscript></section>'''
    write('projects.html','Projects','Explore all projects in data engineering, analytics engineering, data analysis, and machine learning. Filter by discipline or search by technology.',catalog,'projects')
    for index,p in enumerate(PROJECTS):
        text=(ROOT/p['article']).read_text()
        headings=[]
        def heading(match):
            name=re.sub('<[^>]+>','',match.group(1)); slug=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
            if slug in [s for s,n in headings]: slug+=f'-{len(headings)}'
            headings.append((slug,name)); return f'<h2 id="{slug}">{match.group(1)}</h2>'
        text=re.sub('<h2>(.*?)</h2>',heading,text,flags=re.S)
        # Retain images at full fidelity and make the original plots easy to inspect.
        if p['slug']!='support_analytics':
            text=re.sub(r'(<img\b[^>]*src="([^"]+)"[^>]*>)',lambda m:f'<a href="{m[2]}" data-lightbox>{m[1]}</a>',text)
        actions=''
        if p.get('demo'): actions+=f'<a class="button" href="../../{p["demo"]}">Open interactive dashboard</a>'
        if p['access']=='public': actions+=f'<a class="button'+(' secondary' if actions else '')+f'" href="{p["repo"]}">View repository</a>'
        elif p['access']=='request': actions+=f'<a class="button" href="{p["repo"]}">Request code access</a>'
        else: actions+=f'<a class="button" href="mailto:{EMAIL}?subject=Project%20walkthrough%3A%20{p["slug"]}">Request a walkthrough</a>'
        contents=''.join(f'<li><a href="#{slug}">{name}</a></li>' for slug,name in headings)
        code_label={'private':'Private · walkthrough on request','public':'Public repository','request':'Code access on request'}[p['access']]
        body=f'''<header class="page-hero case-hero"><a class="breadcrumb" href="../../projects.html">All projects</a><p class="eyebrow">{' / '.join(escape(x) for x in p['categories'])}</p><h1>{escape(p['title'])}</h1><p class="lead">{escape(p['summary'])}</p><div class="button-row">{actions}</div></header><dl class="case-meta"><div><dt>Toolkit</dt><dd>{escape(' · '.join(p['stack']))}</dd></div><div><dt>Focus</dt><dd>{escape(' & '.join(p['categories']))}</dd></div><div><dt>Explore the code</dt><dd>{code_label}</dd></div></dl><div class="case-layout"><aside class="case-sidebar" aria-label="On this page"><p class="eyebrow">In this study</p><ul>{contents}</ul></aside><article class="case-body"><div class="note"><p>{escape(p['note'])}</p></div>{text}</article></div>'''
        next_p=PROJECTS[(index+1)%len(PROJECTS)]
        body+=f'<nav class="case-next" aria-label="More projects"><a href="../../projects.html">Back to all projects</a><a href="../../{project_path(next_p)}">Next: {escape(next_p["title"])}</a></nav>'
        write(project_path(p),p['title'],p['summary'],body,'projects')
    about=page_hero('A little about me','Curiosity is<br>the common thread.','I’m Laima—a scientist at heart, with a growing body of work across data analysis, engineering, and machine learning.')
    about+='''<div class="about-layout"><article class="prose"><h2>From biology to data</h2><p>I have degrees in Systems Biology and Microbiology. Before moving into data, I spent 3.5 years working in sales of high-tech medical instruments for microbiology laboratories.</p><p>That combination taught me to understand complex subjects, ask precise questions, and explain technical ideas in a way that helps someone make a decision.</p><h2>What I build</h2><p>My portfolio spans exploratory analysis, statistical experiments, machine learning, and the systems that make analysis possible: data collection, PostgreSQL pipelines, SQL transformations, and automated workflows.</p><p>I enjoy working through the whole problem—from understanding a source and checking its quality to building something useful with the results.</p><h2>How I approach a project</h2><p>Start with a clear question. Make the data’s limitations visible. Keep the workflow reproducible. Explain the choices and trade-offs, alongside the result.</p><div class="button-row"><a class="button" href="projects.html">Explore my work</a><a class="text-link" href="contact.html">Let’s connect</a></div></article><aside><img class="profile-image" src="images/pic01.webp" alt="Illustrated portrait of Laima" width="2771" height="1308"><div class="skill-group"><h3>Collect &amp; store</h3><p>Python · Web scraping · PostgreSQL · SQL</p></div><div class="skill-group"><h3>Transform &amp; orchestrate</h3><p>dbt · Airflow · Docker · Data quality</p></div><div class="skill-group"><h3>Analyze &amp; build</h3><p>pandas · scikit-learn · Plotly · Streamlit · LangGraph · LangSmith</p></div></aside></div>'''
    write('about.html','About Laima','Meet Laima: a scientific background in Systems Biology and Microbiology, with projects spanning data analysis, engineering, and machine learning.',about,'about')
    contact=page_hero('Get in touch','Let’s talk<br>about useful data.','For a project walkthrough, a collaboration, or a conversation about data and engineering, email is a good place to start.')
    contact+=f'''<section class="contact-panel"><div><p class="eyebrow">Say hello</p><a class="email-link" href="mailto:{EMAIL}">{EMAIL}</a><p>Interested in a private project? Mention its name and I can share more about the approach.</p></div><div><ul class="contact-list"><li><a href="https://www.linkedin.com/in/laima-lukoseviciute">Connect on LinkedIn</a></li><li><a href="https://github.com/lmlukoseviciute">Explore my GitHub</a></li><li><a href="https://www.kaggle.com/laimalukoeviit">Find my work on Kaggle</a></li></ul></div></section>'''
    write('contact.html','Contact','Contact Laima Lukoseviciute about data projects, collaborations, and engineering walkthroughs.',contact,'contact')
    gallery=page_hero('Visual notes','When the data<br>takes shape.','A closer look at visualizations from the project collection. Select an image to inspect it at full size.')
    gallery_items=[('images/gallery/knn_surface_only.webp','KNN decision surface','How a K-nearest neighbors classifier separates travel-insurance examples by age and income.','travel_insurance'),('images/gallery/svm_surface_only.webp','SVM decision surface','A different classification boundary, using the same two features.','travel_insurance'),('images/projects/lithuania_suicide/bar_line_plot.webp','Public health over time','Annual counts and population-adjusted rates, with comparisons by gender.','lithuania_suicide'),('images/projects/cats/ret_times.webp','Retention after the experiment','Comparing retention measures and uncertainty between game variants.','cats'),('images/projects/spotify/genres.webp','The genres behind the hits','Genre representation in Spotify’s top 50 most-streamed tracks of 2020.','spotify'),('images/projects/coursera/course_rat_by_diff.webp','Course ratings by difficulty','A view of rating distributions in the Coursera course dataset.','coursera')]
    gallery+='<section class="gallery-grid" aria-label="Visualization gallery">'
    for image,title,description,slug in gallery_items:
        gallery+=f'<figure class="gallery-card"><a href="{image}" data-lightbox data-caption="{escape(title,quote=True)}"><img src="{image}" alt="{escape(title,quote=True)}" loading="lazy"></a><figcaption><h2>{title}</h2><p>{description}</p><a href="projects/{slug}/{slug}.html">Read the project</a></figcaption></figure>'
    gallery+='</section>'
    write('gallery.html','Visualization gallery','Explore visualizations from statistical experiments, machine learning, public health, music, and online learning projects.',gallery,'gallery')
    body='<section class="not-found"><p class="eyebrow">Page not found</p><h1>A small detour.</h1><p>This page may have moved. The project collection is a good place to start.</p><div class="button-row"><a class="button" href="'+BASE+'projects.html">Explore projects</a><a href="'+BASE+'">Return home</a></div></section>'
    # Absolute assets make GitHub Pages' custom error page work at arbitrary depths.
    error=shell('Page not found','Find your way back to Everything Data.',body,'404.html')
    error=error.replace('href="assets/','href="'+BASE+'assets/').replace('src="assets/','src="'+BASE+'assets/')
    for name in ['index.html','projects.html','about.html','gallery.html','contact.html']: error=error.replace('href="'+name+'"','href="'+BASE+name+'"')
    (ROOT/'404.html').write_text(error)
    urls=['', 'projects.html','about.html','gallery.html','contact.html']+[project_path(p) for p in PROJECTS]
    (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{p}</loc></url>' for p in urls)+'</urlset>\n')
    (ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    (ROOT/'.nojekyll').touch()
    print(f'Built {len(PROJECTS)} project pages and 6 main pages.')

if __name__=='__main__': build()
