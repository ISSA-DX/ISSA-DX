# Issa Maiga

![Issa Maiga — premium isometric data workflow](assets/banner.svg)

**Master of Computer Science specialising in AI and Data Science** · Full-Stack Developer · IoT & AgriTech Builder · Sydney · Open to remote · EN/FR · Japanese intermediate

> **“I vibe, then I verify.”** Prompt → Build → Test → Ship — for real people.

[▶ Interactive 3D portfolio](https://issa-dx.github.io/ISSA-DX/portfolio-3d/) · [GitHub](https://github.com/ISSA-DX) · [LinkedIn](https://www.linkedin.com/in/issa-maiga-783219158)

## Human · Data · Security · Business · Smart City · AI / ML

One orange ribbon connects people to systems: farmer, shopkeeper, customer, Tokyo worker, river fish — and Issa at the Sydney desk.

![End-to-end data architecture](assets/data-architecture.svg)

**Pipeline:** Sources → Edge/Offline → API Gateway → Auth/MFA/RBAC → Data Quality → PostgreSQL Vault → Cache/Workers → Backup/DR → Analytics/ML → Human Decision

**Security:** encryption in transit/at rest · least privilege · audit logs · secrets vault · rate limiting/WAF · tested backups · privacy & retention · monitoring/incident response · secure SDLC. No fake certifications.

![Business loop and smart city](assets/business-smart-city.svg)

**Product loop:** Discovery → Research → Requirements → UX → Data/API → Build → Test/Security → Pilot → Metrics → Feedback → Pricing/Ops → Roadmap ↺

**Sustainable development / Smart City alignment** *(inspiration only — no certification or measured impact claimed)*:
- **SDG 6** Clean Water — RiverLung oxygen sensing
- **SDG 2 + 13** Zero Hunger / Climate — climate-smart irrigation
- **SDG 8 + 9** Decent Work / Innovation — inclusive digital commerce
- **SDG 11** Sustainable Cities — neighbourhood supply, mobility lessons, circular logistics, digital inclusion

## Projects — who it helps

| Project | Who it helps | Honest status |
|---|---|---|
| RiverLung | River carers + fish get oxygen alerts | Private — showcase soon |
| Yobou Market | Customers + vendors, COD, FR/EN | Pilot — payments paused |
| Koroboro Boutiki | Shopkeepers order stock without chaos | MVP v0.9.10 — payments simulated |
| WorkTrace | Staff QR clock-in, managers approve | Working project |
| INEEMA AgriTech | Farmers + electrovalve prototype | ~USD 2,000 funding |

## Hardware — FireBeetle ESP32 under glass

![FireBeetle 2 ESP32-E isometric under transparent glass, connected to the pipeline](assets/firebeetle-hero.svg)

**RiverLung core:** FireBeetle 2 ESP32-E (ESP32-WROOM-32E, Wi-Fi/BLE, USB-C, JST LiPo, RST/BOOT, GPIO D0–D13 / A0–A7 / SDA / SCL) reads dissolved oxygen, drives the aerator, and sends signed readings through the pipeline — API gateway → auth/MFA → PostgreSQL vault → analytics → human alert. Solar/battery powered, PlatformIO firmware. Original vector redraw inspired by the board layout; no product photo copied. RiverLung private — showcase soon; simulated readings are labelled.

## AI / ML — vibe, then verify

![AI/ML end-to-end architecture](assets/ai-ml-architecture.svg)

**Pipeline:** Data & Labels → Feature Store → Embeddings/Vector DB → RAG Knowledge → LLM Agent (tool allow-list) → Training → Evaluation/Guardrails → MLOps → Edge Inference (ESP32) → Drift Monitoring → Human in the Loop → Responsible AI

**Honest status:** current — RiverLung voice AI / weather advisor pattern, statistics & ML coursework. Roadmap — Yobou semantic search/recommendations, Koroboro demand forecasting, INEEMA crop advice, WorkTrace anomaly detection. No fake deployed-ML claims; human approval gate and prompt-injection defence by design.

**Skills:** Python · TypeScript · React · Express · Prisma · PostgreSQL · ESP32/PlatformIO · Cloudflare · data quality/governance · ML evaluation · RAG/agents (roadmap) · Bambara native · French/English fluent · Japanese intermediate

Bamako → Tokyo → Sydney · Open to remote · 20–40 hrs/week

---

## Also in this repository: Ripper Sports prototype

This repository also contains the Ripper Sports responsive sports-media website prototype. Its original project notes are preserved below so the site files and documentation remain available.

# Ripper Sports Website

A creative, professional, and responsive sports-media prototype for **Ripper Sports**. It is built as a dependency-free static HTML/CSS/JS site, generated from reusable templates by a small Python build script. The project is ready to host on **GitHub Pages** for design review and can later be converted into a WordPress theme.

## Live preview

Open `index.html` in a browser, or host the repository root on GitHub Pages.

## Features

- Mobile-first responsive layout for desktop, tablet, and smartphone.
- Brand design tokens (greens, gold/cream, scoreboard typography) driven by CSS custom properties.
- Reusable header, footer, and page-content templates assembled by `build.py`.
- Live-score ticker, desktop mega-menu, and off-canvas mobile menu with sports accordion.
- Accessible markup: skip links, focus rings, semantic landmarks, ARIA labels, and keyboard-friendly controls.
- CSP-friendly script loading: vanilla JS, no inline event handlers, no third-party trackers.
- Self-contained utility layer (`css/utilities.css`) so the prototype does not rely on external CSS frameworks.

## Project structure

```
.
├── index.html                 # Homepage (generated)
├── news.html                  # News archive (generated)
├── article.html               # Single article (generated)
├── sports.html                # Sports landing (generated)
├── sport-archive.html         # Individual sport archive (generated)
├── blog.html                  # Blog hub (generated)
├── blog-post.html             # Single blog post / editorial (generated)
├── contact.html               # Contact form (generated)
├── contact-confirmation.html  # Contact confirmation (generated)
├── search.html                # Search results (generated)
├── 404.html                   # 404 page (generated)
├── about.html                 # About page (generated)
├── privacy.html               # Privacy policy (generated)
├── terms.html                 # Terms of use (generated)
├── css/
│   ├── style.css              # Component, layout, and theme styles
│   └── utilities.css          # Self-contained utility helpers
├── js/
│   └── main.js                # Mobile menu, search overlay, form validation, etc.
├── assets/
│   └── logo.svg               # Ripper Sports shield logo
├── page-templates/
│   ├── header.html            # Site header (desktop nav + mobile off-canvas)
│   ├── footer.html            # Site footer (newsletter, legal links)
│   └── *-content.html         # Per-page content fragments
├── build.py                   # Static site generator
├── finalize.py                # Utility-class normalizer + utilities.css generator
├── .nojekyll                  # Disables Jekyll processing on GitHub Pages
└── wp-theme/                  # WordPress theme (port of the static prototype)
```

## Build instructions

Requires Python 3.

```bash
# Generate / refresh the final HTML pages
python build.py

# (Optional) Regenerate utilities.css if you change Tailwind-like class tokens
python finalize.py
```

The generated `.html` files in the repository root are the ones served by GitHub Pages.

## Hosting on GitHub Pages

1. Create a new GitHub repository and push this folder to the `main` branch.
2. Go to **Settings → Pages**.
3. Select **Deploy from a branch** → `main` → `/ (root)`.
4. GitHub Pages will serve the site from `index.html`.

The included `.nojekyll` file prevents Jekyll from interfering with the static HTML.

## WordPress migration notes

This prototype is intentionally built with plain, semantic HTML so it can be converted into a WordPress theme later:

- `page-templates/header.html` and `page-templates/footer.html` map directly to `header.php` and `footer.php`.
- Each `*-content.html` fragment can become a custom page template or partial.
- `css/style.css` and `css/utilities.css` can be enqueued via `wp_enqueue_style()`.
- `js/main.js` can be enqueued via `wp_enqueue_script()`.
- Form handling currently simulates validation; replace `contact-confirmation.html` with `admin-post.php` or a form plugin endpoint.

## Security and best practices

- No inline `onclick` handlers; all JS is loaded from `js/main.js` and attached with `addEventListener`.
- No third-party analytics or ad scripts are loaded.
- Form validation is performed before any simulated submission.
- External fonts are loaded with `preconnect` hints and a standard Google Fonts stylesheet.

---

## WordPress theme (`wp-theme/`)

The `wp-theme/` directory is a self-contained, installable WordPress theme that
ports the static prototype above into a full WordPress site. It is the
production target — the static prototype remains as a design reference and
GitHub Pages preview.

### What you get

- A full WordPress theme: `front-page.php`, `home.php`, `single.php`,
  `page.php`, `archive.php`, `404.php`, `taxonomy*.php`, `tag.php`,
  `author.php` — full template set
- `assets/css/style.css` (5,000+ lines) + `assets/js/main.js` —
  design system and interactions
- `assets/images/` — logo + media
- Custom Post Types (`rs_article`), taxonomies (`sport`), meta boxes,
  and seeders
- Cursor glow + scroll-tinted gradient overlays
- Deep-green → gold diagonal gradient on cards

### Quick start

1. Install [Local](https://localwp.com) and create a site
2. Copy `wp-theme/` to `app/public/wp-content/themes/ripper-sports/`
3. WP Admin → Appearance → Themes → activate **Ripper Sports**
4. Settings → Reading → set homepage (or leave on "Your latest posts")
5. Settings → General → set Site Title to `Ripper Sports` and Tagline to
   `Australia's premier destination for bold sports journalism, real-time data, and unmissable highlights.`
6. Create pages: **About** (use the About template), **Contact**,
   **Sports**, **Privacy Policy**, **Terms of Service**
7. Appearance → Menus → create a **Primary** menu (Home, News, Sports, About, Contact)

See `wp-theme/README.md` for the full feature list and design tokens.

---

Built for Ripper Sports — 2024.
