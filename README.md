# Hi, I'm Issa Maiga

I'm a Master's student in Artificial Intelligence and Data Science at the University of Sydney, based in Sydney, Australia. Before that I studied Digital Business & Innovation at Tokyo International University and worked in Japan.

I build practical products end to end — web and mobile apps, APIs and databases, and IoT devices that sense and act in the real world. A lot of my work is for West Africa: e-commerce, small-shop supply, and agriculture. I speak Bambara (native), French and English (fluent), and Japanese (intermediate).

**Open to:** remote or Sydney-based roles in software development, data/AI, IoT/AgriTech and product — 20–40 hours/week alongside my Master's.

## Projects I'm proud of

- **RiverLung** — IoT dissolved-oxygen sensing buoy and bank-side totem for the Darling-Baaka at Menindee. ESP32 firmware (PlatformIO), aerator control, Cloudflare Worker dashboard and public page, weather advisor, and a voice AI exhibit ("Timmy") with confirmation before any device action. *(Public showcase coming soon — repo is private for now.)*
- **[Yobou Market](https://github.com/ISSA-DX/Yobou_Market)** — end-to-end e-commerce platform for Mali: customer app, vendor/admin portals, Express + Prisma API, PostgreSQL, French/English, cash on delivery. Pilot stage; payments simulated for now.
- **[Koroboro Boutiki](https://github.com/ISSA-DX/koroboro-boutiki)** — supply-ordering app for neighbourhood grocery shops in Mali. React + TypeScript + Capacitor, multi-role (shop, admin, driver, field staff), Android releases to v0.9.10. MVP; payments simulated.
- **[WorkTrace](https://github.com/ISSA-DX/WorkTrace)** — Python/Flask QR-code timesheets: scan to clock in, automatic hours/salary, manager approval, PDF receipt by email.
- **[SinaQuant](https://github.com/ISSA-DX/sinaquant)** — AI news portal front end (HTML/CSS/JS) and WordPress theme work.
- **[Tondo Linjo](https://github.com/ISSA-DX/tondo-linjo)** — live French service website with a 3D scene and quote flow: https://issa-dx.github.io/tondo-linjo/

## What I work with

Python · JavaScript · TypeScript · SQL · React · Vite · Node/Express · Flask · Prisma · PostgreSQL · SQLite · Capacitor · ESP32/PlatformIO · Cloudflare · GitHub Actions/Pages · NumPy/Pandas · R

## How I work

I use AI tools as part of my workflow, and I verify the result myself: I test the full user journey, check security and edge cases, and write down what I found. I care about honest status — if something is a pilot or simulated, I say so.

## Elsewhere

- LinkedIn: https://www.linkedin.com/in/issa-maiga-783219158
- Email: issamaiga438@gmail.com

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
