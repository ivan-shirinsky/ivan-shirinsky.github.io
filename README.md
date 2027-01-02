
## Open Graph and social media previews

Social media metadata is generated automatically for all pages.

Components:
- `overrides/main.html` — Open Graph and Twitter Card metadata.
- `hooks/opengraph.py` — automatic description and article image extraction.
- `scripts/generate-og-cards.py` — default bilingual card generator.

Description priority:
1. Explicit `description` in YAML front matter.
2. First substantial paragraph, shortened to approximately 180 characters.
3. Default language-specific website description.

Image priority:
1. Explicit `image` in YAML front matter (relative to docs/ or absolute URL).
2. First supported raster image in a scientific blog post.
3. Default Russian or English academic card.

Default cards:
- `docs/assets/images/og-default-ru.png`
- `docs/assets/images/og-default-en.png`

To regenerate the default cards:
    pip install Pillow
    python3 scripts/generate-og-cards.py

Pillow is not required for normal website builds or deployment.

No additional steps are required when publishing new blog posts.
