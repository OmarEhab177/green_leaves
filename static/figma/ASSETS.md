# Figma assets — Green Leaves

Source: [https://www.figma.com/design/9sFuyAffnJIdov8ef9W9Oq/Green-leaves--Copy-](https://www.figma.com/design/9sFuyAffnJIdov8ef9W9Oq/Green-leaves--Copy-)

## Counts
- Page renders: **5** (`pages/`)
- Unique photos/images: **21** (`images/`)
- Unique SVG icons: **99** (`icons/`)
- Icon component sheets: **4** (`icon-sheets/`)

## Pages exported
- `about-desktop.png`
- `admissions-desktop.png`
- `contact-desktop.png`
- `home-desktop.png`
- `programs-desktop.png`

## Notes
- Assets were pulled via Figma MCP `download_assets` from desktop frames (home, programs, about, admissions, contact) plus component icon sets.
- Duplicates across pages were removed by content hash.
- Figma MCP Starter plan rate-limited further per-icon exports; remaining icons may still exist in `icon-sheets/` (especially `component-1-icons.svg`).
- Temporary MCP asset URLs expire; these local files are the durable copies.

## Django static usage
After configuring `STATICFILES_DIRS` or putting under an app `static/`, reference as:
`{% static 'figma/images/image-001.jpg' %}`
