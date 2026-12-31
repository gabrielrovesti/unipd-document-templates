"""Charts in the UniPD style. Run: python example.py  (needs matplotlib)

Writes a line chart and a bar chart as SVG and PDF, ready for the templates.
The data are made up.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = Path(__file__).resolve().parent
# use the bundled Inter if it is there; otherwise the style falls back to Arial
for font in (HERE.parent / "brand/fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(font)
plt.style.use(HERE / "unipd.mplstyle")
plt.rcParams["svg.hashsalt"] = "unipd"  # same input, same file


def save(fig, name):
    fig.savefig(HERE / f"{name}.svg", metadata={"Date": None})
    fig.savefig(HERE / f"{name}.pdf", metadata={"CreationDate": None})


def lines():
    x = [1, 2, 3, 4, 5, 6]
    series = {
        "Proposto": [0.62, 0.74, 0.81, 0.85, 0.87, 0.88],
        "Riferimento": [0.55, 0.62, 0.66, 0.69, 0.70, 0.71],
        "Casuale": [0.50, 0.50, 0.51, 0.50, 0.50, 0.50],
    }
    fig, ax = plt.subplots()
    for name, y in series.items():
        ax.plot(x, y, label=name)
        # name each line at its end, so the colour is not the only key
        ax.annotate(name, (x[-1], y[-1]), xytext=(6, 0), textcoords="offset points", va="center")
    ax.set(title="Il metodo proposto supera il riferimento", xlabel="Epoca", ylabel="Accuratezza", ylim=(0.4, 1))
    save(fig, "example-lines")


def bars():
    names, values = ["Riferimento", "Senza filtro", "Proposto"], [0.71, 0.79, 0.88]
    fig, ax = plt.subplots(figsize=(6, 2.2))
    grey, red = plt.rcParams["axes.edgecolor"], plt.rcParams["axes.prop_cycle"].by_key()["color"][0]
    drawn = ax.barh(names, values, height=0.6, color=[grey, grey, red])
    ax.bar_label(drawn, labels=[f"{v:.2f}".replace(".", ",") for v in values], padding=4)
    ax.set(title="Accuratezza per metodo", xlim=(0, 1))
    ax.grid(False)
    ax.xaxis.set_visible(False)
    ax.spines[["bottom"]].set_visible(False)
    save(fig, "example-bars")


if __name__ == "__main__":
    lines()
    bars()
