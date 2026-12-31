# UniPD document templates

Templates for notes, theses, reports, slides, posters and exams in the **2026 visual
identity of the University of Padua**, for Typst, LaTeX, Word, PowerPoint, Markdown and Quarto.

![Nine templates: notes, thesis, report, exam, poster and slides in the same style](docs/preview.png)

> **Unofficial.** A community project, not endorsed by the university. The logo belongs to the
> university and is not covered by this repository's licence: see [Using the logo](#using-the-logo).

## Pick a template

| | Typst | LaTeX | Office | Markdown |
|---|---|---|---|---|
| **Notes**, handouts | [Typst](Notes/Typst) | [LaTeX](Notes/LaTeX) | [Word](Notes/Word) | [Pandoc](Notes/Markdown), [Quarto](Notes/Quarto) |
| **Thesis** | [Typst](Thesis/Typst) | [LaTeX](Thesis/LaTeX) | [Word](Thesis/Word) | |
| **Report**, homework, lab | [Typst](Report/Typst) | [LaTeX](Report/LaTeX) | [Word](Report/Word) | |
| **Slides** | [Touying](Slides/Typst) | [Beamer](Slides/Beamer) | [PowerPoint](Slides/PowerPoint) | [Marp](Slides/Marp) |
| **Poster** A0 | [Typst](Poster/Typst) | [LaTeX](Poster/LaTeX) | [PowerPoint](Poster/PowerPoint) | |
| **Exam** with solutions | [Typst](Exam/Typst) | [LaTeX](Exam/LaTeX) | | |
| **Charts** | [matplotlib style](Plots) | | | |

Not sure? Take Word if you have never used the others, Typst if you want formulas and quick
results, LaTeX if your supervisor asks for it.

Compiled examples: [Releases](https://github.com/gabrielrovesti/unipd-document-templates/releases/tag/examples).

## Use it

**Every folder in the table works on its own.** Download it, open `main.typ`, `main.tex` or the
Office file, and replace the text.

| Format | Command | Needs |
|---|---|---|
| Typst | `typst compile main.typ` | Typst 0.14 or later. Slides download the Touying package |
| LaTeX | `latexmk -pdf main.tex` | TeX Live or MiKTeX. pdfLaTeX, XeLaTeX, LuaLaTeX and Tectonic all work |
| Overleaf | upload the folder as a zip | nothing |
| Word, PowerPoint | open the file | Office, LibreOffice or Google Docs |
| Pandoc | `pandoc -d pdf.yaml notes.md` | Pandoc 3 and Typst |
| Quarto | `quarto render` | Quarto 1.6 or later. Gives web page, PDF and slides |
| Marp | `marp slides.md --pdf` | Marp CLI, or the VS Code extension |

Headings use [Inter](https://rsms.me/inter/), the typeface of unipd.it. For Typst, install the
files in [`brand/fonts`](brand/fonts) or pass `--font-path`; without it headings use Arial.

### Options worth knowing

- **Language.** Typst: `lang: "en"`. LaTeX: put `english` last in the `babel` options.
- **No logo.** Typst thesis, report, poster and exam: `logo: false`. Beamer: `\usetheme[nologo]{unipd}`.
- **Printed thesis.** Typst: `two-sided: true`. LaTeX: `twoside,openright`.
- **Exam solutions.** Typst: `typst compile --input solutions=true main.typ`.
  LaTeX: `\usepackage[solutions]{unipdexam}`.
- **Boxes.** `definition`, `theorem`, `lemma`, `example`, `note` and `warning` have the same names
  in Typst, LaTeX and Pandoc.

### Thesis upload

Uniweb asks for **PDF/A**. In Typst: `typst compile --pdf-standard a-2b main.typ`. In Word: *Save as
PDF*, then *Options*, then *PDF/A compliant*. For LaTeX, convert the result or see the
[university's instructions](https://www.unipd.it/manuali-uniweb).

Typst PDFs are tagged for screen readers by default. For the stricter `a-2a` and `ua-1` profiles
every formula and image also needs a description, for example
`#math.equation(alt: "E equals m c squared", $E = m c^2$)`.

Title page rules differ between degree programmes: check the page of yours, which takes
precedence over this template.

## One identity

Everything visual comes from [`brand/`](brand): one red, one set of greys, one logo. A script
copies it into each template and CI fails if a copy differs, so the formats cannot drift apart.
[`brand/README.md`](brand/README.md) lists each value with its source.

**Coming from the old version?** The 2006 seal, the blue and the gold are gone, because the
university retired that logo in 2026. The previous templates are in
[`archive/pre-2026`](archive/pre-2026).

## Using the logo

The logo is the property of the University of Padua. Its
[guidelines (May 2026)](https://wwwassets.unipd.it/sites/default/files/2026-05/Uso_logo_di_Ateneo_0.pdf)
say to use it whole, undistorted, in its own colours, at least 12 mm high and with clear space
around it. These templates follow them, and the Typst and LaTeX ones refuse smaller sizes.

Whether **you** may use it depends on the document: the university
[grants its use](https://www.unipd.it/patrocini-uso-logo) for events and external initiatives.
If in doubt, ask your department or turn the logo off.

## Contributing

```sh
python tools/sync.py                      # after editing brand/
python tools/build.py                     # build every example into build/
pip install -r tools/requirements.txt
python tools/build_office.py              # regenerate Word and PowerPoint
```

Edit shared files in `brand/`, never the copies. Issues and pull requests are welcome, above all
for department requirements and other languages.

## Similar projects

Worth a look if these do not fit:
[unipd-thesis-modern](https://github.com/baronefr/unipd-thesis-modern) (LaTeX thesis),
[typst-thesis-template](https://github.com/eliapasquali/typst-thesis-template) (Typst thesis, Computer Science),
[thesis-template-dei-unipd](https://github.com/shbnmzr/thesis-template-dei-unipd) (LaTeX thesis, DEI),
[typst-slides-unipd](https://github.com/SkiFire13/typst-slides-unipd) (Typst slides),
[unipd-typst-doc](https://github.com/alberto-lazari/unipd-typst-doc) (Typst notes, the starting point of our first version).

## Licence

Code and templates: [MIT](LICENSE). Inter: [SIL Open Font License](brand/fonts/Inter-OFL.txt).
University logo: all rights reserved to the University of Padua.
