---
marp: true
theme: unipd
lang: it
title: Titolo della presentazione
paginate: true
footer: Titolo breve · Nome Cognome
---

<!-- _class: title -->

![Università di Padova](assets/unipd-logo-white.svg)

# Titolo della presentazione

Sottotitolo facoltativo

**Nome Cognome**
Dipartimento di Matematica «Tullio Levi-Civita»
15 gennaio 2027

---

<!-- _class: section -->

# Contesto

---

## Una slide, un’idea

- Il titolo dice la conclusione, non l’argomento
- Tre punti al massimo
- Ogni immagine ha un testo alternativo

> Con `*` al posto di `-` i punti compaiono uno alla volta.

---

## Due colonne

<div class="columns">
<div>

### Prima

- Quattro rossi diversi
- Sigillo del 2006

</div>
<div>

### Dopo

- Un solo rosso, `#B20E10`
- Logo del 2026

</div>
</div>

---

## Formule e codice

$$ \hat\beta = \operatorname*{arg\,min}_{\beta} \lVert y - X\beta \rVert^2 $$

```python
def ols(X, y):
    Q, R = np.linalg.qr(X)
    return np.linalg.solve(R, Q.T @ y)
```

---

## Tabelle

| Metodo       | Accuratezza | Tempo (s) |
| ------------ | ----------: | --------: |
| Riferimento  |        0,71 |      12,4 |
| **Proposto** |    **0,88** |   **9,1** |

---

<!-- _class: focus -->

# La frase che il pubblico deve ricordare.
