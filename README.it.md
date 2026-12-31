# Modelli di documento UniPD

**Italiano** · [English](README.md)

Modelli per appunti, tesi, relazioni, presentazioni, poster ed esami nell'**identità visiva 2026
dell'Università di Padova**, per Typst, LaTeX, Word, PowerPoint, Markdown e Quarto.

![Modelli di appunti, tesi, relazione, esame, poster e slide nello stesso stile](docs/preview.png)

> **Non ufficiale.** È un progetto della comunità, non approvato dall'Ateneo. Il logo appartiene
> all'Università e non rientra nella licenza di questo repository: vedi [Uso del logo](#uso-del-logo).

## Scegli un modello

| | Typst | LaTeX | Office | Markdown |
|---|---|---|---|---|
| **Appunti**, dispense | [Typst](Notes/Typst) | [LaTeX](Notes/LaTeX) | [Word](Notes/Word) | [Pandoc](Notes/Markdown), [Quarto](Notes/Quarto) |
| **Tesi** | [Typst](Thesis/Typst) | [LaTeX](Thesis/LaTeX) | [Word](Thesis/Word) | |
| **Relazioni**, esercizi, laboratorio | [Typst](Report/Typst) | [LaTeX](Report/LaTeX) | [Word](Report/Word) | |
| **Presentazioni** | [Touying](Slides/Typst) | [Beamer](Slides/Beamer) | [PowerPoint](Slides/PowerPoint) | [Marp](Slides/Marp) |
| **Poster** A0 | [Typst](Poster/Typst) | [LaTeX](Poster/LaTeX) | [PowerPoint](Poster/PowerPoint) | |
| **Esami** con soluzioni | [Typst](Exam/Typst) | [LaTeX](Exam/LaTeX) | | |
| **Grafici** | [stile per matplotlib](Plots) | | | |

Non sai quale scegliere? Word se non hai mai usato gli altri, Typst se vuoi formule e risultati
rapidi, LaTeX se lo chiede chi ti segue la tesi.

Esempi già compilati: [Releases](https://github.com/gabrielrovesti/unipd-document-templates/releases/tag/examples).

## Come si usa

**Ogni cartella della tabella funziona da sola.** Scaricala, apri `main.typ`, `main.tex` o il file
Office e sostituisci il testo.

| Formato | Comando | Che cosa serve |
|---|---|---|
| Typst | `typst compile main.typ` | Typst (provato con la 0.15.1). Le slide scaricano il pacchetto Touying |
| LaTeX | `latexmk -pdf main.tex` | TeX Live o MiKTeX. Funzionano pdfLaTeX, XeLaTeX, LuaLaTeX e Tectonic |
| Overleaf | carica la cartella come zip | niente |
| Word, PowerPoint | apri il file | Office o LibreOffice |
| Pandoc | `pandoc -d pdf.yaml notes.md` | Pandoc 3 e Typst |
| Quarto | `quarto render` | Una versione recente, che legga `_brand.yml`. Produce pagina web, PDF e slide |
| Marp | `marp slides.md --pdf` | Marp CLI o l'estensione per VS Code |

I titoli usano [Inter](https://rsms.me/inter/), il carattere di unipd.it. Per Typst installa i file
in [`brand/fonts`](brand/fonts) o passa `--font-path`; altrimenti i titoli escono in Arial.

### Opzioni utili

- **Lingua.** Typst: `lang: "en"`. LaTeX: metti `english` per ultima tra le opzioni di `babel`.
- **Senza logo.** Tesi, relazione, poster ed esame in Typst: `logo: false`. Beamer: `\usetheme[nologo]{unipd}`.
- **Tesi da stampare.** Typst: `two-sided: true`. LaTeX: `twoside,openright`.
- **Soluzioni dell'esame.** Typst: `typst compile --input solutions=true main.typ`.
  LaTeX: `\usepackage[solutions]{unipdexam}`.
- **Riquadri.** `definition`, `theorem`, `lemma`, `example`, `note` e `warning` hanno gli stessi nomi
  in Typst, LaTeX e Pandoc.

### Caricare la tesi

Uniweb chiede un **PDF/A**.

- **Typst:** `typst compile --pdf-standard a-2b main.typ`.
- **LaTeX:** il modello lo produce da solo con pdfLaTeX o XeLaTeX e TeX Live 2025 o successiva. Con
  LuaLaTeX, Tectonic e le versioni vecchie il PDF esce, ma non è un PDF/A valido.
- **Word:** *Salva come PDF*, poi *Opzioni*, poi *Conforme a PDF/A*.

Immagini e PDF che aggiungi possono rompere la conformità: controlla il file finale, per esempio
con [veraPDF](https://verapdf.org). Vedi anche le
[istruzioni dell'Ateneo](https://www.unipd.it/manuali-uniweb).

I PDF di Typst contengono già i tag per i lettori di schermo. Per i profili più severi `a-2a` e
`ua-1` anche ogni formula e immagine deve avere una descrizione, per esempio
`#math.equation(alt: "E uguale a m c al quadrato", $E = m c^2$)`.

Le regole del frontespizio cambiano da un corso di studio all'altro: controlla quelle del tuo, che
prevalgono su questo modello.

## Che cosa è stato provato, e che cosa no

| Formato | Verifica |
|---|---|
| Typst, Pandoc | Compilati a ogni push |
| LaTeX | Compilato a ogni push con pdfLaTeX, XeLaTeX e LuaLaTeX. Overleaf non è stato provato |
| Tesi in Typst e LaTeX | Validate come PDF/A-2b con veraPDF a ogni push (LaTeX: pdfLaTeX e XeLaTeX) |
| Marp | Compilato a ogni push |
| Quarto | Compilato a mano su Windows; non rientra nei controlli automatici |
| Word, PowerPoint | Generati da uno script e controllati in LibreOffice. **Non ancora in Microsoft Office o Google Docs**: segnala che cosa trovi |

Limiti noti:

- **Word.** L'indice è vuoto all'inizio: clic destro, poi *Aggiorna campo*.
- **LaTeX.** I PDF non hanno i tag per i lettori di schermo, e solo la tesi è in PDF/A. Se ti servono
  i tag, preferisci Typst o Word.
- **Quarto.** Usa logo, colori e carattere, ma non le copertine rosse né i riquadri degli altri formati.
- **Dati di esempio.** Tutti i numeri sono inventati, tranne nella
  [presentazione di AccessibleHub](Slides/Beamer/thesis-discussion.tex), una vera discussione di tesi.
- **Regole dei dipartimenti.** Non ce ne sono. Nessun dipartimento ha rivisto questi modelli.

## Una sola identità

Tutto l'aspetto grafico viene da [`brand/`](brand): un rosso, una scala di grigi, un logo. Uno script
lo copia in ogni modello e il controllo automatico fallisce se una copia è diversa.
[`brand/README.md`](brand/README.md) (in inglese) riporta ogni valore con la sua fonte.

**Usavi la versione precedente?** Il sigillo del 2006, il blu e l'oro non ci sono più, perché l'Ateneo
ha sostituito quel logo nel 2026. I vecchi modelli sono in [`archive/pre-2026`](archive/pre-2026).

## Uso del logo

Il logo è dell'Università di Padova. Le
[linee guida (maggio 2026)](https://wwwassets.unipd.it/sites/default/files/2026-05/Uso_logo_di_Ateneo_0.pdf)
chiedono di usarlo intero, non deformato, nei suoi colori, alto almeno 12 mm e con spazio libero
attorno. I modelli le seguono; quelli in Typst e LaTeX rifiutano misure inferiori.

**Questo repository non può darti il permesso di usare il logo.** I file vengono da unipd.it e sono
inclusi per comodità; il progetto non ha accordi con l'Ateneo, le cui
[note legali](https://www.unipd.it/note-legali) chiedono il consenso preventivo per riprodurre i
contenuti del sito. Le [regole sulla concessione del logo](https://www.unipd.it/patrocini-uso-logo)
riguardano eventi e iniziative esterne e non dicono nulla di specifico su appunti o tesi. L'uso che
ne fai è sotto la tua responsabilità: nel dubbio chiedi al tuo dipartimento o all'Ufficio
Comunicazione (cerimoniale@unipd.it), oppure togli il logo. Non usare questi modelli per far
sembrare un documento un atto ufficiale dell'Ateneo.

Se rappresenti l'Università e vuoi una modifica o una rimozione, apri una issue.

## Contribuire

```sh
python tools/sync.py                      # dopo una modifica in brand/
python tools/build.py                     # compila tutti gli esempi in build/
pip install -r tools/requirements.txt
python tools/build_office.py              # rigenera Word e PowerPoint
```

Modifica i file condivisi in `brand/`, mai le copie. Issue e pull request sono benvenute, soprattutto
per i requisiti dei dipartimenti e per altre lingue.

## Progetti simili

[unipd-thesis-modern](https://github.com/baronefr/unipd-thesis-modern) (tesi in LaTeX),
[typst-thesis-template](https://github.com/eliapasquali/typst-thesis-template) (tesi in Typst, Informatica),
[thesis-template-dei-unipd](https://github.com/shbnmzr/thesis-template-dei-unipd) (tesi in LaTeX, DEI),
[typst-slides-unipd](https://github.com/SkiFire13/typst-slides-unipd) (slide in Typst),
[unipd-typst-doc](https://github.com/alberto-lazari/unipd-typst-doc) (appunti in Typst, punto di partenza della nostra prima versione).

## Licenza

Codice e modelli: [MIT](LICENSE). Il logo, il carattere Inter e alcuni file in archivio hanno altri
titolari e altre condizioni: li elenca [NOTICE.md](NOTICE.md) (in inglese).
