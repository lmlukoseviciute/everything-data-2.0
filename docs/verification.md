# Website verification

## Content and build

- 14 case-study pages: 11 migrated analyses plus the hockey pipeline, support analytics, and book-shopping agent.
- Six main HTML pages, four interactive map documents, and one standalone support dashboard.
- Static rebuild succeeds with Python's standard library.
- Local-link validation checks 371 links, page titles, heading structure, unique anchors, image alt attributes, and required assets.
- JavaScript syntax check succeeds with `node --check assets/site.js`.
- Git whitespace validation succeeds with `git diff --cached --check`.

## Browser checks

The implementation was reviewed in the managed browser before upload:

- Desktop homepage and project collection render with the Warm Editorial design.
- Selecting Analytics engineering and searching for `dbt` returns two projects.
- An unmatched search returns an empty state; Clear filters restores all 14 projects.
- Gallery images open in the native dialog; Escape closes it.
- The mobile menu opens, updates its expanded state, and closes with Escape.
- Homepage layouts at 390px and 320px frame widths showed no horizontal body overflow.
- The standalone support dashboard loads all 900 synthetic tickets; selecting Email narrows the cohort to 150 tickets.
- The WHO map loads Plotly SVG content and renders the geographic visualization.

## Scope

These checks verify the portfolio website and its navigation. They do not rerun the original statistical analyses, ML experiments, hockey services, or agent evaluations. GitHub Pages still needs to be enabled by the repository owner as described in README.md.
