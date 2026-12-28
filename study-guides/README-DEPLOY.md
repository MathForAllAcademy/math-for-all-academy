# Math For All — Free Study Guides site (not deployed yet)

Static site, ready for Netlify Drop or any free static host. Nothing has been
published and no accounts were created.

## Deploy (when Brian says go)
1. Go to Netlify Drop (app.netlify.com/drop) signed in, drag
   `math-study-guides-site.zip` (37 MB) onto the page — or drag the `site/`
   folder. The zip's contents are the site root (index.html at top level).
2. Rename the site, e.g. `math-for-all-study-guides` →
   https://math-for-all-study-guides.netlify.app/
3. If the final URL differs from that placeholder, update the canonical /
   Open Graph / sitemap / robots URLs (they currently use the placeholder
   domain above) and redeploy. Search-and-replace the domain in `site/`.
4. Optional: submit `sitemap.xml` in Google Search Console / Bing Webmaster
   Tools for legitimate indexing.

## What's inside
- `site/index.html` — home: search + category filter, all 14 guide cards,
  visible "Find your free study guide by subject" list + FAQ
- `site/about/index.html` — About Math For All: playful "Amazon rainforest
  knows everything" page, subject links, FAQ, non-affiliation disclaimer
- `site/guides/<course>/index.html` — one page per guide, every page as a
  high-def image (1700×2200 JPG, 200 dpi) with per-page download links,
  right-click / long-press to save, plus PDF download
- `site/files/*.pdf` — the 14 study-guide PDFs
- `site/images/<course>/page-N.jpg` — 71 page images total
- `sitemap.xml`, `robots.txt`, `netlify.toml`, `_headers`, `404.html`,
  schema.org LearningResource/CollectionPage/FAQPage/BreadcrumbList/AboutPage
  markup, OG/Twitter meta; per-subject visible phrases ("Free Algebra 1
  study guide, formula sheet & cheat sheet") in titles, headings, meta,
  schema, FAQ and internal links on home, About, and every guide page

Guides: Pre-Algebra, Algebra 1, Geometry, Algebra 2, Pre-Calculus & Trig,
Calculus 1–3, Statistics, Linear Algebra, Differential Equations, SAT Math,
ACT Math, E1 Residential Electrical (5 pages each, E1 6).

## Branding / SEO note
Rainforest theme is a nature pun ("free guides growing in the rainforest").
The site does not impersonate Amazon.com, uses no retailer logos/trade dress,
and has a footer disclaimer of non-affiliation. SEO is legitimate only:
descriptive titles/meta, schema, sitemap, robots — no hidden text, keyword
stuffing, or crawler exploitation. "Amazon rainforest" is the nature
metaphor on the About page; the retailer is named only in the disclaimer.

## Worked Examples supplement (Brian, 2026-12-27)
Draw-on-screen practice videos are a study-guide supplement. Every redo
batch adds Examples 1,2,3... (numbered to match video numbers) to that
subject's guide page: final frame + problem + answer + video/playlist link.
Generator: `build_examples.py` (idempotent, marked EXAMPLES section);
registry: `examples-registry.json`; frames: `site/images/examples/<subject>/`.
Done 2026-12-27: Trigonometry Examples 1-30 (Pre-Calculus & Trig page),
Statistics Examples 31-50. Future batch: add manifest to SUBJECTS in
build_examples.py, run it, verify, batch-deploy. All free, no PIN printed,
no prices, Amazon Rainforest nature theme, no hidden keywords.
Deploy status 2026-12-27: built/tested locally, zip rebuilt (41 MB);
live site not yet updated with Examples (no Netlify CLI/auth on this VM;
normal route is Netlify Drop drag of zip/site folder — check credits,
batch with other deploys).
