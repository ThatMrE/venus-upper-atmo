# Column figure for "Down through the clouds"

A static, printable view of the walkthrough's layer-by-layer section. It uses the
same numbers as the page: `extract_ledger.py` reads the `LAYERS`, `PT` and `MEAS`
arrays from `../template.html` and writes three CSV ledgers. `figure.py` draws only
from those ledgers.

| File | What it holds |
|---|---|
| `layers.csv` | Six layers: name, top and bottom height (km), droplet modes (size µm : relative count) |
| `gases.csv` | 27 gas entries: layer, gas, low and high (ppm), kind (m measured, u upper limit, c claimed), source note |
| `profile.csv` | 14 heights: temperature (K), pressure (bar), whether the 1978 Pioneer Venus probe measured it |
| `out/` | The figure as SVG (editable text), PDF (embedded fonts), PNG and WebP |
| `alt.txt` | Alt text used on the page |

Rebuild (Python 3.12+, matplotlib, pypubfigs, Pillow):

```sh
python3 -I interactive/atmo_figure/extract_ledger.py interactive/template.html interactive/atmo_figure
python3 -I interactive/atmo_figure/figure.py interactive/atmo_figure interactive/atmo_figure/out
cp interactive/atmo_figure/out/atmo_breakdown.webp interactive/
```

The preprint uses a print version (no headline or footer, since the caption carries
them). It is Figure 1 of `reports/Venus clouds preprint.md`:

```sh
python3 -I interactive/atmo_figure/figure.py interactive/atmo_figure interactive/atmo_figure/out --print
cp interactive/atmo_figure/out/atmo_breakdown_print.png reports/fig01_column.png
```

Check that the ledgers still match the page after any edit to `template.html`:

```sh
python3 -I interactive/atmo_figure/extract_ledger.py interactive/template.html interactive/atmo_figure --check
```

How it was made: the layout follows the [Iris](https://github.com/JLSteenwyk/iris)
scientific figure workflow (one shared axis, one job per panel, marks drawn from
keyed records, measured versus inferred kept visibly apart, proof read at final
size). Plot styling uses pypubfigs, the Python version of ggpubfigs.

Reading limits: each bar spans a whole layer, so it is a layer range, not a
profile. Droplet sizes in panel a are schematic. Values come from the page, which
cites its sources per layer.

Cite: Steenwyk JL, Rokas A. 2021. ggpubfigs: colorblind-friendly color palettes and
ggplot2 graphic system extensions for publication-quality scientific figures.
Microbiology Resource Announcements 10(44):e00871-21. https://doi.org/10.1128/MRA.00871-21
Hunter JD. 2007. Matplotlib: a 2D graphics environment. Computing in Science and
Engineering 9(3):90-95. https://doi.org/10.1109/MCSE.2007.55
