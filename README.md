# Everything Data 2.0

Laima’s portfolio across data engineering, analytics engineering, data analysis, and machine learning. A warm editorial design with an ivory background, sage accents, serif headlines, and a responsive project collection.

## Publish on GitHub Pages

The site is already built: **no npm install, framework, or build service is required.**

1. Open this repository’s **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select **main**, choose **/ (root)**, and click **Save**.
4. Wait for GitHub’s Pages deployment to finish. The expected address is:
   `https://lmlukoseviciute.github.io/everything-data-2.0/`

This repository contains a validation workflow, not an automatic Pages-enablement workflow. Enable Pages in Settings once. Future pushes to `main` then update the published site.

## What is included

- Warm Editorial homepage with featured work and professional introduction.
- Searchable collection of **14 projects**, including all **11 original analysis projects**.
- Category filters with shareable URLs; content remains readable without JavaScript.
- Individual case studies with section navigation and repository/access links.
- About, Contact, visualization gallery, and custom 404 pages.
- All original project chart assets, losslessly converted to WebP.
- Four original interactive Plotly map documents.
- A working offline support analytics dashboard using the project’s synthetic sample.
- Keyboard navigation, skip link, mobile menu, reduced-motion support, and image viewer.
- Metadata, social preview, sitemap, favicon, and GitHub Pages subpath-safe links.

## Preview locally

From the repository directory, run:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`. Stop the server with Ctrl+C.

## Edit and rebuild

Python 3.10+ is sufficient; the build and validation scripts use only the standard library.

```bash
python scripts/build.py
python scripts/validate.py
```

Commit the regenerated HTML pages along with the source changes. The GitHub workflow checks that the committed pages match the build sources.

| File | Edit here |
| --- | --- |
| `content/projects.json` | Project titles, descriptions, categories, stack, access, and links |
| `content/articles/*.html` | Case-study body content |
| `scripts/build.py` | Shared page layouts, homepage, About, Contact, and gallery |
| `assets/site.css` | Colors, type, spacing, and responsive layouts |
| `assets/site.js` | Filtering, search, mobile navigation, image viewer |
| `images/` | Original portfolio visualization assets |
| `demos/support-dashboard.html` | Standalone generated support dashboard |

To add a project, add its metadata to `content/projects.json`, create its article file, then rebuild and validate. Use category values already in the catalog. `public` links to the repository; `request` links to an access-request page; `private` offers an email walkthrough request.

The `BASE` setting in `scripts/build.py` controls the canonical site URL, sitemap, social image URL, and 404 links. Change it if the repository or domain changes.

## Content provenance and scope

The original 11 studies, chart assets, gallery images, and map documents come from [EverythingData](https://github.com/lmlukoseviciute/EverythingData). This rebuild preserves their reported findings while fixing presentation and obvious copy errors. It does **not** rerun or independently validate the original statistical and machine-learning studies. Educational clinical classification examples are not diagnostic tools.

The support case study and demo come from [Strategic Customer Support Analytics](https://github.com/lmlukoseviciute/Strategic_Customer_Support_Analytics). Its data is a generated portfolio sample for a fictional Game Company. The local targets are SQLite and DuckDB/dbt; no Databricks deployment is claimed.

The hockey and book-agent summaries are based on their project documentation. Their source repositories remain private. Their Python services, PostgreSQL databases, Airflow, and Streamlit applications are not deployed by this static website. They can be demonstrated locally or hosted separately.

The original Plotly maps load Plotly from `cdn.plot.ly` and may request geographic assets from Plotly’s CDN. Internet access is needed for those maps. The main portfolio has no CDN font, analytics, or framework dependency. The support dashboard is self-contained.

No CV download is included because a current CV was not present in the source portfolio. Contact and About pages provide working alternatives. Add your actual CV file before adding a résumé download link.

## Credits and licensing

Original content: Laima Lukoseviciute. Original repository licensing is preserved in `LICENCE`. The new layout and styles replace the original HTML5 UP template. Third-party datasets and software retain their respective licenses; see source project repositories for details.
