#!/usr/bin/env python3
"""
Finalization helper for Ripper Sports.
1. Normalizes Tailwind-like class tokens in page-templates/*.html so they use
   only hyphenated, CSS-safe names (no :, /, [ or ]).
2. Generates css/utilities.css with all needed utility classes.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATES = ROOT / 'page-templates'
CSS_PATH = ROOT / 'css' / 'utilities.css'

TOKEN_RE = re.compile(r'[:\/\[\]\.]+')


def clean_token(token: str) -> str:
    """Replace :, /, [, ] with a single hyphen and strip leading/trailing hyphens."""
    return re.sub(r'-+', '-', TOKEN_RE.sub('-', token)).strip('-')


def normalize_classes() -> None:
    """Rewrite class attributes across all page template files."""
    for html_path in TEMPLATES.glob('*.html'):
        text = html_path.read_text(encoding='utf-8')

        def repl(match):
            attr_name = match.group(1)
            classes = match.group(2).split()
            cleaned = [clean_token(c) for c in classes]
            return f'{attr_name}{" ".join(cleaned)}"'

        new_text = re.sub(r'(class\s*=\s*")([^"]+)"', repl, text)
        html_path.write_text(new_text, encoding='utf-8')
    print('Normalized class attributes in page-templates/*.html')


def generate_utilities() -> None:
    """Write css/utilities.css with a self-contained utility layer."""
    parts = []
    parts.append("""/* ─────────────────────────────────────────────────────────────────────────────
   Utility layer — self-contained Tailwind-like helpers used by page markup.
   This file is intentionally explicit so the site stays dependency-free.
   ───────────────────────────────────────────────────────────────────────────── */
""")

    # Display / Position
    parts.append("""
.hidden { display: none; }
.block { display: block; }
.inline-flex { display: inline-flex; }
.flex { display: flex; }
.grid { display: grid; }
.absolute { position: absolute; }
.relative { position: relative; }
.inset-0 { top: 0; right: 0; bottom: 0; left: 0; }
.top-0 { top: 0; }
.bottom-0 { bottom: 0; }
.left-0 { left: 0; }
.right-0 { right: 0; }
.right-2 { right: 0.5rem; }
.top-1-2 { top: 50%; }
.-translate-y-1-2 { transform: translateY(-50%); }
.z-0 { z-index: 0; }
.z-10 { z-index: 10; }
.z-20 { z-index: 20; }
.pointer-events-none { pointer-events: none; }
.cursor-pointer { cursor: pointer; }
""")

    # Flexbox
    parts.append("""
.flex-col { flex-direction: column; }
.flex-row { flex-direction: row; }
.flex-wrap { flex-wrap: wrap; }
.flex-1 { flex: 1 1 0%; }
.flex-shrink-0 { flex-shrink: 0; }
.items-center { align-items: center; }
.items-end { align-items: flex-end; }
.items-start { align-items: flex-start; }
.justify-center { justify-content: center; }
.justify-between { justify-content: space-between; }
""")

    # Grid
    parts.append("""
.grid-cols-1 { grid-template-columns: repeat(1, minmax(0, 1fr)); }
.grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.grid-cols-3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.grid-cols-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.grid-cols-12 { grid-template-columns: repeat(12, minmax(0, 1fr)); }
""")

    # Spacing helpers
    spacing_values = [
        (1, '0.25rem'), (2, '0.5rem'), (3, '0.75rem'), (4, '1rem'),
        (5, '1.25rem'), (6, '1.5rem'), (8, '2rem'), (10, '2.5rem'),
        (12, '3rem'), (16, '4rem'), (20, '5rem')
    ]
    for n, val in spacing_values:
        parts.append(f".gap-{n} {{ gap: {val}; }}\n")
        parts.append(f".p-{n} {{ padding: {val}; }}\n")
        parts.append(f".px-{n} {{ padding-left: {val}; padding-right: {val}; }}\n")
        parts.append(f".py-{n} {{ padding-top: {val}; padding-bottom: {val}; }}\n")
        parts.append(f".pt-{n} {{ padding-top: {val}; }}\n")
        parts.append(f".pb-{n} {{ padding-bottom: {val}; }}\n")
        parts.append(f".pl-{n} {{ padding-left: {val}; }}\n")
        parts.append(f".pr-{n} {{ padding-right: {val}; }}\n")
        parts.append(f".m-{n} {{ margin: {val}; }}\n")
        parts.append(f".mt-{n} {{ margin-top: {val}; }}\n")
        parts.append(f".mb-{n} {{ margin-bottom: {val}; }}\n")
        parts.append(f".ml-{n} {{ margin-left: {val}; }}\n")
        parts.append(f".mr-{n} {{ margin-right: {val}; }}\n")
        parts.append(f".mx-{n} {{ margin-left: {val}; margin-right: {val}; }}\n")
        parts.append(f".my-{n} {{ margin-top: {val}; margin-bottom: {val}; }}\n")

    # Specific values used in content
    parts.append("""
.mx-auto { margin-left: auto; margin-right: auto; }
.gap-5 { gap: 1.25rem; }
.gap-12 { gap: 3rem; }
.p-2 { padding: 0.5rem; }
.p-4 { padding: 1rem; }
.p-5 { padding: 1.25rem; }
.pt-2 { padding-top: 0.5rem; }
.pt-4 { padding-top: 1rem; }
.pt-6 { padding-top: 1.5rem; }
.pt-8 { padding-top: 2rem; }
.pb-2 { padding-bottom: 0.5rem; }
.pb-16 { padding-bottom: 4rem; }
.pl-6 { padding-left: 1.5rem; }
.py-0-5 { padding-top: 0.125rem; padding-bottom: 0.125rem; }
.mt-1 { margin-top: 0.25rem; }
.mt-2 { margin-top: 0.5rem; }
.mt-4 { margin-top: 1rem; }
.mt-6 { margin-top: 1.5rem; }
.mt-8 { margin-top: 2rem; }
.mt-12 { margin-top: 3rem; }
.mb-1 { margin-bottom: 0.25rem; }
.mb-2 { margin-bottom: 0.5rem; }
.mb-3 { margin-bottom: 0.75rem; }
.mb-4 { margin-bottom: 1rem; }
.mb-6 { margin-bottom: 1.5rem; }
.mb-8 { margin-bottom: 2rem; }
.mb-10 { margin-bottom: 2.5rem; }
.mb-12 { margin-bottom: 3rem; }
.mb-20 { margin-bottom: 5rem; }
.my-12 { margin-top: 3rem; margin-bottom: 3rem; }
""")

    # Space-y helpers
    parts.append("""
.space-y-2 > * + * { margin-top: 0.5rem; }
.space-y-3 > * + * { margin-top: 0.75rem; }
.space-y-4 > * + * { margin-top: 1rem; }
.space-y-6 > * + * { margin-top: 1.5rem; }
.space-y-10 > * + * { margin-top: 2.5rem; }
.list-disc { list-style-type: disc; padding-left: 1.5rem; }
""")

    # Sizing
    parts.append("""
.w-full { width: 100%; }
.w-1-2 { width: 50%; }
.w-12 { width: 3rem; }
.w-14 { width: 3.5rem; }
.w-20 { width: 5rem; }
.w-24 { width: 6rem; }
.w-40 { width: 10rem; }
.h-full { height: 100%; }
.h-12 { height: 3rem; }
.h-14 { height: 3.5rem; }
.h-20 { height: 5rem; }
.h-24 { height: 6rem; }
.h-40 { height: 10rem; }
.h-80 { height: 20rem; }
.min-w-120px { min-width: 120px; }
.max-w-md { max-width: 28rem; }
.max-w-xl { max-width: 36rem; }
.max-w-2xl { max-width: 42rem; }
.max-w-3xl { max-width: 48rem; }
.max-w-4xl { max-width: 56rem; }
.min-h-70vh { min-height: 70vh; }
.min-h-80vh { min-height: 80vh; }
.aspect-video { aspect-ratio: 16 / 9; }
.aspect-4-3 { aspect-ratio: 4 / 3; }
""")

    # Typography
    parts.append("""
.text-center { text-align: center; }
.text-right { text-align: right; }
.font-bold { font-weight: 700; }
.font-black { font-weight: 900; }
.font-display { font-family: var(--font-display); }
.italic { font-style: italic; }
.uppercase { text-transform: uppercase; }
.underline { text-decoration: underline; }
.leading-none { line-height: 1; }
.text-10px { font-size: 10px; }
.text-6rem { font-size: 6rem; }
""")

    # Colors / opacity
    parts.append("""
.text-gold { color: var(--rs-gold); }
.text-cream { color: var(--rs-cream); }
.text-secondary { color: var(--rs-secondary); }
.text-muted { color: var(--rs-on-surface-variant); }
.text-transparent { color: transparent; }
.text-white-40 { color: rgba(255, 255, 255, 0.4); }
.bg-black-20 { background-color: rgba(0, 0, 0, 0.2); }
.bg-shield-10 { background-color: rgba(12, 120, 70, 0.1); }
.bg-shield-20 { background-color: rgba(12, 120, 70, 0.2); }
.bg-shield-30 { background-color: rgba(12, 120, 70, 0.3); }
.bg-secondary-20 { background-color: rgba(124, 218, 158, 0.2); }
.bg-background-80 { background-color: rgba(28, 18, 0, 0.8); }
.bg-surface-container-high { background-color: var(--rs-surface-container-high); }
.bg-primary-container { background-color: var(--rs-primary-container); }
.bg-background { background-color: var(--rs-background); }
.opacity-5 { opacity: 0.05; }
.opacity-50 { opacity: 0.5; }
.opacity-90 { opacity: 0.9; }
.grayscale { filter: grayscale(100%); }
.bg-clip-text { -webkit-background-clip: text; background-clip: text; }
.bg-cover { background-size: cover; }
.bg-center { background-position: center; }
.bg-fixed { background-attachment: fixed; }
.object-cover { object-fit: cover; }
.rounded-full { border-radius: 9999px; }
""")

    # Gradients
    parts.append("""
.bg-gradient-to-b { background-image: linear-gradient(to bottom, var(--tw-gradient-from, transparent), var(--tw-gradient-to, transparent)); }
.bg-gradient-to-t { background-image: linear-gradient(to top, var(--tw-gradient-from, transparent), var(--tw-gradient-to, transparent)); }
.from-background { --tw-gradient-from: var(--rs-background); }
.from-gold { --tw-gradient-from: var(--rs-gold); }
.from-shield-20 { --tw-gradient-from: rgba(12, 120, 70, 0.2); }
.from-shield-30 { --tw-gradient-from: rgba(12, 120, 70, 0.3); }
.via-transparent { }
.to-transparent { --tw-gradient-to: transparent; }
.to-background { --tw-gradient-to: var(--rs-background); }
.to-brand { --tw-gradient-to: var(--rs-brand-green); }
.to-shield-20 { --tw-gradient-to: rgba(12, 120, 70, 0.2); }
.to-shield-30 { --tw-gradient-to: rgba(12, 120, 70, 0.3); }
""")

    # Borders
    parts.append("""
.border { border-width: 1px; }
.border-2 { border-width: 2px; }
.border-b { border-bottom-width: 1px; }
.border-t { border-top-width: 1px; }
.border-l-4 { border-left-width: 4px; }
.border-t-4 { border-top-width: 4px; }
.border-y { border-top-width: 1px; border-bottom-width: 1px; }
.border-gold { border-color: var(--rs-gold); }
.border-secondary { border-color: var(--rs-secondary); }
.border-shield { border-color: var(--rs-shield-green); }
.border-white-10 { border-color: rgba(255, 255, 255, 0.1); }
.border-shield-20 { border-color: rgba(12, 120, 70, 0.2); }
.border-shield-30 { border-color: rgba(12, 120, 70, 0.3); }
.border-secondary-50 { border-color: rgba(124, 218, 158, 0.5); }
""")

    # Transitions / effects / hover
    parts.append("""
.transition-colors { transition-property: color, background-color, border-color; transition-duration: 250ms; transition-timing-function: ease; }
.transition-transform { transition-property: transform; transition-duration: 250ms; transition-timing-function: ease; }
.transition-all { transition-property: all; transition-duration: 250ms; transition-timing-function: ease; }
.duration-500 { transition-duration: 500ms; }
.animate-pulse { animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite; }
@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: .5; } }
.group { }
@media (hover: hover) {
  .hover-text-gold:hover { color: var(--rs-gold); }
  .hover-opacity-100:hover { opacity: 1; }
  .hover-grayscale-0:hover { filter: grayscale(0); }
  .hover-border-secondary-50:hover { border-color: rgba(124, 218, 158, 0.5); }
  .group:hover .group-hover-scale-105 { transform: scale(1.05); }
  .group:hover .group-hover-text-gold { color: var(--rs-gold); }
}
""")

    # Extra utility classes used by markup but not generated above
    parts.append("""
.lg-col-span-12 { grid-column: span 12 / span 12; }
.translate-y-1-2 { transform: translateY(-50%); }
.overflow-hidden { overflow: hidden; }
.pt-32 { padding-top: 8rem; }
.py-0-5 { padding-top: 0.125rem; padding-bottom: 0.125rem; }
.text-body-sm { font-size: 0.875rem; line-height: 1.5; }
.text-headline-sm { font-size: 1.125rem; font-weight: 700; line-height: 1.25; }

/* Component-style helpers */
.btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1.25rem;
  border: 1px solid var(--rs-outline-variant);
  background-color: transparent;
  color: var(--rs-on-surface);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.02em;
  transition: all 250ms ease;
}
.btn-ghost:hover { border-color: var(--rs-gold); color: var(--rs-gold); }
.btn-lg { padding: 1rem 1.5rem; font-size: 1.125rem; }
.btn-text { display: inline; }
.form-hint { font-size: 0.75rem; color: var(--rs-on-surface-variant); margin-top: 0.25rem; }
.form-status { font-size: 0.875rem; margin-top: 0.75rem; min-height: 1.5rem; }
.legal-content h2 { color: var(--rs-cream); margin-bottom: 1rem; }
.legal-content p, .legal-content ul { margin-bottom: 1rem; color: var(--rs-on-surface-variant); }
.search-form-input {
  width: 100%;
  background-color: rgba(255, 255, 255, 0.08);
  border: 1px solid var(--rs-outline-variant);
  color: var(--rs-on-surface);
  padding: 0.75rem 1rem;
  font-size: 1rem;
  border-radius: 0;
}
.search-form-input:focus { outline: none; border-color: var(--rs-gold); box-shadow: var(--focus-ring); }
.search-form-input::placeholder { color: var(--rs-on-surface-variant); }
""")

    # Responsive media queries
    parts.append("""
@media (min-width: 640px) {
  .sm-flex-row { flex-direction: row; }
  .sm-grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .sm-w-40 { width: 10rem; }
}
""")

    parts.append("""
@media (min-width: 768px) {
  .md-flex-row { flex-direction: row; }
  .md-items-center { align-items: center; }
  .md-grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .md-p-10 { padding: 2.5rem; }
  .md-p-12 { padding: 3rem; }
  .md-pt-40 { padding-top: 10rem; }
  .md-pb-24 { padding-bottom: 6rem; }
  .md-text-10rem { font-size: 10rem; }
}
""")

    parts.append("""
@media (min-width: 1024px) {
  .lg-flex { display: flex; }
  .lg-block { display: block; }
  .lg-grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .lg-grid-cols-3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .lg-grid-cols-4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .lg-grid-cols-12 { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .lg-col-span-1 { grid-column: span 1 / span 1; }
  .lg-col-span-2 { grid-column: span 2 / span 2; }
  .lg-col-span-3 { grid-column: span 3 / span 3; }
  .lg-col-span-4 { grid-column: span 4 / span 4; }
  .lg-col-span-7 { grid-column: span 7 / span 7; }
  .lg-col-span-8 { grid-column: span 8 / span 8; }
}
""")

    parts.append("""
@media (min-width: 1280px) {
  .xl-block { display: block; }
  .xl-flex { display: flex; }
  .xl-grid-cols-12 { grid-template-columns: repeat(12, minmax(0, 1fr)); }
  .xl-col-span-2 { grid-column: span 2 / span 2; }
  .xl-col-span-3 { grid-column: span 3 / span 3; }
  .xl-col-span-7 { grid-column: span 7 / span 7; }
}
""")

    CSS_PATH.parent.mkdir(parents=True, exist_ok=True)
    CSS_PATH.write_text(''.join(parts), encoding='utf-8')
    print(f'Generated {CSS_PATH}')


if __name__ == '__main__':
    normalize_classes()
    generate_utilities()
