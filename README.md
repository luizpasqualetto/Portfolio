# Luiz Pasqualetto · Portfolio

A galaxy-themed personal portfolio, in English and Brazilian Portuguese. Each section of the site is a star system in an interactive galaxy; the About me page sits at its centre, a supermassive black hole.

## What's in this repository

| File | What it is |
|---|---|
| `index.html` | The whole portfolio: galaxies, star systems, pages and both languages, in one file |
| `404.html` | "Swallowed by a black hole" page for addresses that don't exist |
| `403.html` | "Restricted sector" force-field page for denied requests |
| `fonts/jetbrains-mono.woff2` | JetBrains Mono (variable, Latin subset, 24 KB), self-hosted for the console UI; licence in `fonts/OFL.txt` |
| `img/luiz.webp` | About me portrait (256 px WebP, pre-cropped to a circle, metadata stripped) |
| `og.png` | 1200×630 preview image shown when the site is shared (LinkedIn, Slack, etc.) |
| `robots.txt`, `sitemap.xml` | Tell search engines the site may be crawled and where its one page lives |
| `scripts/pin_csp.py` | Re-pins each page's security hashes after an edit |

## How it's built

- Hand-written HTML, CSS and JavaScript. No frameworks, no build step and no third-party code, fonts or images. The one web font is self-hosted from `/fonts/`.
- Everything visual is drawn live with the Canvas 2D API: the rotating galaxies, the star systems, the planets and the black holes.
- A performance mode trims animation and detail, rendering pauses while the tab is hidden, and the reduced-motion setting is respected.
- Fully bilingual (EN-US and PT-BR), with keyboard navigation.

## Security

- Each page carries a Content Security Policy that only allows its own inline script and style to run, pinned by SHA-256 hash. `eval()` and any injected code are blocked, and the page cannot make network requests. Fonts may load only from the site itself (`font-src 'self'`).
- No cookies, trackers, analytics or third-party requests. The referrer is never sent.
- The contact form never transmits anything: it only prepares an email in the visitor's own email app.
- The site includes a live security self-audit (the Audit dropdown in the top bar) that checks these properties in the visitor's browser.

## Search engines

- The galaxy is drawn by JavaScript, so a short visually hidden summary (`#summary`, under the `<h1>`) gives search engines and screen readers the key facts as plain HTML. Keep it in step with the About, Résumé and Certifications content.
- The `<head>` carries a meta description, a canonical URL (`https://pasqualetto.tech/`), Open Graph tags for link previews, and JSON-LD `Person` data. The JSON-LD block is data, not code: the CSP doesn't apply to it and `pin_csp.py` doesn't touch it.
- Update `<lastmod>` in `sitemap.xml` when the content changes meaningfully.

## Editing

Because of the hash-pinned policy, **any edit to a page's `<script>` or `<style>` must be followed by re-pinning**, or the browser will refuse to run the page and it will appear blank:

```sh
python3 scripts/pin_csp.py site/index.html site/404.html site/403.html
```

## Deploying (Amazon S3 + CloudFront)

1. Upload `index.html`, `404.html`, `403.html`, `og.png`, `robots.txt`, `sitemap.xml` and the `fonts/` and `img/` folders to the root of the S3 bucket.
2. In CloudFront, set custom error responses: `404 → /404.html` (response code 404) and `403 → /403.html` (response code 403).
3. If the bucket is private behind CloudFront (Origin Access Control), grant CloudFront `s3:ListBucket` in the bucket policy. Without it, S3 answers missing files with 403 instead of 404, and visitors who mistype an address see the "access denied" page.
4. Add a CloudFront response headers policy for the headers a page cannot set itself: `Strict-Transport-Security`, `X-Content-Type-Options: nosniff` and `Content-Security-Policy: frame-ancestors 'none'`.
