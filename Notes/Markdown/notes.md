---
title: Metodi per l’analisi dei dati
subtitle: Appunti delle lezioni
author: Nome Cognome
date: Anno accademico 2026/2027
course: Analisi dei dati
teacher: Prof. Nome Cognome
department: Dipartimento di Matematica «Tullio Levi-Civita»
lang: it
bibliography: refs.bib
---

# Regressione lineare

## Il modello

Dati $n$ punti $(x_i, y_i)$, cerchiamo la retta che minimizza la somma dei quadrati
degli scarti [@stigler1981].

::: {.definition title="Minimi quadrati"}
Lo stimatore $\hat\beta$ minimizza $\lVert y - X\beta \rVert^2$.
:::

::: {.warning title="Condizionamento"}
Non invertire $X^\top X$ al calcolatore: usa una fattorizzazione QR.
:::

$$ \hat\beta = (X^\top X)^{-1} X^\top y $$

## Implementazione

```python
def ols(X, y):
    Q, R = np.linalg.qr(X)
    return np.linalg.solve(R, Q.T @ y)
```

# Confronto tra metodi

| Metodo               | Costo            | Quando usarlo           |
|:---------------------|:-----------------|:------------------------|
| Equazioni normali    | $O(np^2)$        | Problemi ben condizionati |
| QR                   | $O(np^2)$        | Scelta predefinita      |
| Gradiente stocastico | $O(p)$ per passo | Dati fuori memoria      |

: Metodi per la regressione lineare.
