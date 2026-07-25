#!/usr/bin/env python3
"""
Ripper Sports static site generator.

This script assembles final HTML pages from:
  - page-templates/header.html
  - page-templates/{page}-content.html
  - page-templates/footer.html

Run: python build.py
Output: one .html file per page in the project root, ready for GitHub Pages.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'page-templates')

PAGES = [
    ('index', 'Ripper Sports | Australia\'s Premier Sports News'),
    ('news', 'Sports News Archive | Ripper Sports'),
    ('news-2', 'Sports News Archive — Page 2 | Ripper Sports'),
    ('news-3', 'Sports News Archive — Page 3 | Ripper Sports'),
    ('article', 'The Modern Dynasty: How the MCG Became an Impenetrable Fortress | Ripper Sports'),
    ('sports', 'Explore All Sports | Ripper Sports'),
    ('sport-archive', 'Sport Archive | Ripper Sports'),
    ('sport-archive-2', 'Sport Archive — Page 2 | Ripper Sports'),
    ('sport-archive-3', 'Sport Archive — Page 3 | Ripper Sports'),
    ('blog', 'The Locker Room | Ripper Sports Blog'),
    ('blog-post', 'The Last Quarter: Inside the Mind of a Champion | Ripper Sports'),
    ('contact', 'Contact Us | Ripper Sports'),
    ('contact-confirmation', 'Message Received | Ripper Sports'),
    ('search', 'Search Results | Ripper Sports'),
    ('404', 'Page Not Found | Ripper Sports'),
    ('about', 'About Us | Ripper Sports'),
    ('privacy', 'Privacy Policy | Ripper Sports'),
    ('terms', 'Terms of Service | Ripper Sports'),
]


def read_file(filename):
    path = os.path.join(TEMPLATES_DIR, filename)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def build():
    header = read_file('header.html')
    footer = read_file('footer.html')

    for slug, title in PAGES:
        content = read_file(f'{slug}-content.html')
        page = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Ripper Sports — bold, professional Australian sports journalism, live scores, and analysis.">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=JetBrains+Mono:wght@700&family=Oswald:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/utilities.css">
</head>
<body>
{header}
{content}
{footer}
  <script src="js/main.js"></script>
</body>
</html>'''

        out_path = os.path.join(BASE_DIR, f'{slug}.html')
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(page)
        print(f'Built {slug}.html')


if __name__ == '__main__':
    build()
