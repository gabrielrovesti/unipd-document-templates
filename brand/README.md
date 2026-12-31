# Brand

The single source for every template. Edit `tokens.json` or the master files here, then run
`python tools/sync.py`.

## Colours

| Token | Hex | Source |
|---|---|---|
| `red` | `#B20E10` | Rosso Unipd, Pantone 1807 C, CMYK 0/100/96/28, RAL 3001. [Logo guidelines, May 2026](https://wwwassets.unipd.it/sites/default/files/2026-05/Uso_logo_di_Ateneo_0.pdf) |
| `black` | `#000000` | Same guidelines |
| `red-dark` | `#75000F` | unipd.it stylesheet |
| `red-tint` | `#F8E8EC` | unipd.it stylesheet |
| `ink` | `#1D1D1D` | unipd.it stylesheet |
| `grey-dark` | `#4A4A49` | unipd.it stylesheet |
| `grey` | `#6B6B6A` | This project: the site's `#767675`, darkened for contrast |
| `grey-line` | `#D2D2D1` | unipd.it stylesheet |
| `grey-tint` | `#F5F5F5` | unipd.it stylesheet |

Only red and black are official logo colours. The website still uses the older `#9B0014` for its
interface (seen in December 2026); the templates follow the guidelines.

The university publishes no chart palette. The five `chart` colours are this project's choice,
checked for colour-blind readers and for 3:1 contrast on white.

## Logo

| File | Use |
|---|---|
| `logo/unipd-logo.svg` | Default. Unmodified file from unipd.it |
| `logo/unipd-logo-white.svg` | On red or dark backgrounds. Unmodified file from unipd.it |
| `logo/unipd-logo-black.svg` | One-colour printing. The red file with its fill set to black, as the guidelines describe |
| `.pdf`, `.png` | Conversions of the above, for LaTeX and Office |

Rules from the guidelines: at least 12 mm (70 px) high; clear space all around; never the emblem or
the name alone; no other colours, effects, stretching or patterns. Older logos may no longer be used.

The name in the logo is "Università di Padova"; the institution's full name, "Università degli Studi
di Padova", is still the one used in formal text, so the thesis title pages keep it.

## Type

| Role | Typst, LaTeX | Office |
|---|---|---|
| Headings | Inter, the typeface of unipd.it | Arial |
| Text | Libertinus Serif, bundled with Typst and TeX | Georgia, as in the guidelines |
| Code | DejaVu Sans Mono (Typst) | Consolas |

The guidelines are set in Helvetica Now, which is commercial, and Georgia.

## Drawings

The circles and lines on the red covers are this project's own, in the spirit of the official
covers. The page number beside a thin red rule comes from the guidelines document.
