"""Draw the candidate acid-made dyes for the Venus ultraviolet absorber.

Usage (from the repository root):
  python3 -I reports/05_acid_dye_structures.py reports/fig_acid_dyes.png

Structures and band positions come from research_notes/acid_stable_dyes.md:
- The 270 / 365 (388 shoulder) / 458 nm bands are measured for propanal aged in
  76 wt% H2SO4 (Van Wyngarden et al. 2015). Assigning them to O-protonated enals
  with one, two and three C=C bonds is my interpretation (marked "not verified").
- Other band positions are literature values listed in that note's summary table.
Needs RDKit and matplotlib.
"""
import io
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D

INK, MUTED, ACCENT, CLAIM, OK = "#14110f", "#5c5a62", "#1d2bd8", "#d23b3c", "#0a8f6e"


def mol_png(smiles, w=520, h=300):
    m = Chem.MolFromSmiles(smiles)
    AllChem.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DCairo(w, h)
    o = d.drawOptions()
    o.clearBackground = False
    o.bondLineWidth = 2
    o.fixedBondLength = 34
    o.minFontSize = 18
    o.maxFontSize = 22
    d.DrawMolecule(m)
    d.FinishDrawing()
    return plt.imread(io.BytesIO(d.GetDrawingText()))


# The aldol ladder from propanal (the series measured in 76 wt% acid)
LADDER = [
    ("CCC=O", "Propanal", "starting carbonyl", "", MUTED),
    ("CC/C=C(C)/C=[OH+]", "Protonated 2-methyl-2-pentenal", "one C=C (n = 1)", "about 270 nm: wing only", MUTED),
    ("CC/C=C(C)/C=C(C)/C=[OH+]", "Protonated dimethylheptadienal", "two C=C (n = 2)", "365 nm (388 nm shoulder): the candidate", ACCENT),
    ("CC/C=C(C)/C=C(C)/C=C(C)/C=[OH+]", "Protonated trimethylnonatrienal", "three C=C (n = 3)", "458 nm: must stay under 3.5% of n = 2", CLAIM),
]

# Other classes considered, ranked in the note
OTHERS = [
    ("CC1=C(C)[C+](C)C(C)=C(C)C1", "Pentamethylbenzenium", "rank 2: arenium ion", "about 360 to 380 nm; needs about 95 wt% acid", MUTED),
    ("CC(C)=CC=C[C+](C)C", "2,6-Dimethylheptadienyl cation", "rank 3: pentadienyl", "396 nm: too red; cyclises within hours", CLAIM),
    ("c1ccc(-c2cc(-c3ccccc3)[o+]c(-c3ccccc3)c2)cc1", "2,4,6-Triphenylpyrylium", "rank 4: pyrylium", "356 + 404 nm: too red; no route on Venus", CLAIM),
    ("COc1ccc2[nH+]cccc2c1", "Protonated 6-methoxyquinoline", "rank 5: quinine core", "348 nm: shape control only, no route", MUTED),
    ("CC1=C[C+](C)CC1", "1,3-Dimethylcyclopentenyl cation", "blue wing (n = 1 class)", "275 nm: adds to 300 to 330 nm", MUTED),
]


def tile(ax, smi, name, kind, band, col, highlight=False):
    ax.imshow(mol_png(smi), extent=(0, 1, 0.30, 1.0), aspect="auto")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    if highlight:
        ax.add_patch(FancyBboxPatch((0.01, 0.01), 0.98, 0.98, boxstyle="round,pad=0,rounding_size=0.04",
                                    fill=False, lw=2.2, ec=ACCENT, transform=ax.transAxes))
    ax.text(0.5, 0.26, name, ha="center", va="center", fontsize=10.5, color=INK, weight="bold")
    ax.text(0.5, 0.18, kind, ha="center", va="center", fontsize=9.5, color=MUTED)
    if band:
        ax.text(0.5, 0.08, band.replace("; ", ";\n").replace(": ", ":\n"), ha="center", va="center", fontsize=9.5, color=col, weight="bold", linespacing=1.3)


def main(out):
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig = plt.figure(figsize=(16, 13.2), dpi=150)
    fig.text(0.02, 0.975, "Candidate acid-made dyes for the Venus ultraviolet absorber", fontsize=19, weight="bold", color=INK)
    fig.text(0.02, 0.952, "Small aldehydes join into coloured chains in strong sulfuric acid. Each added C=C shifts the band about 90 nm to the red. "
             "Only the two-bond member sits where the cloud absorbs.", fontsize=11.5, color=MUTED)

    # Row A: the ladder
    fig.text(0.02, 0.915, "A. The aldol ladder from propanal (top candidate class)", fontsize=14, weight="bold", color=INK)
    xs = [0.02, 0.27, 0.52, 0.77]
    for i, (x, (smi, name, kind, band, col)) in enumerate(zip(xs, LADDER)):
        ax = fig.add_axes([x, 0.64, 0.2, 0.265])
        tile(ax, smi, name, kind, band, col, highlight=(i == 2))
        if i < 3:
            fig.text(x + 0.225, 0.80, "→", fontsize=26, color=MUTED, ha="center", va="center")
            fig.text(x + 0.225, 0.755, "+ propanal\n− water\n+ H⁺", fontsize=8.5, color=MUTED, ha="center", va="center")
    fig.text(0.02, 0.622, "Bands measured for propanal aged 274 days in 76 wt% H2SO4 (Van Wyngarden et al. 2015). Assigning them to protonated enals "
             "with 1, 2 and 3 C=C is my interpretation, not verified. Acetaldehyde gives the same ladder (crotonaldehyde, sorbaldehyde) without the methyl groups.",
             fontsize=9.5, color=MUTED, wrap=True)

    # Row B: other classes
    fig.text(0.02, 0.585, "B. Other acid-stable dye classes considered", fontsize=14, weight="bold", color=INK)
    w = 0.188
    for i, (smi, name, kind, band, col) in enumerate(OTHERS):
        ax = fig.add_axes([0.02 + i * (w + 0.007), 0.33, w, 0.245])
        tile(ax, smi, name, kind, band, col)

    # Row C: band positions against what the cloud needs
    ax = fig.add_axes([0.17, 0.075, 0.8, 0.19])
    fig.text(0.02, 0.29, "C. Where each band sits, against what the cloud needs", fontsize=14, weight="bold", color=INK)
    ax.axvspan(362, 388, color=ACCENT, alpha=0.12, lw=0)
    ax.text(375, 8.6, "cloud absorber\n(fit centre 362 to 388 nm)", ha="center", va="top", fontsize=9, color=ACCENT)
    ax.axvspan(440, 480, color=CLAIM, alpha=0.08, lw=0)
    ax.text(460, 8.6, "455 nm limit: almost\nno absorption allowed", ha="center", va="top", fontsize=9, color=CLAIM)
    rows = [("n = 1 enal (ladder)", [270], MUTED), ("Cyclopentenyl cation", [275, 301], MUTED),
            ("Quinoline core", [348], MUTED), ("n = 2 dienal (ladder)", [365, 388], ACCENT),
            ("Pentamethylbenzenium", [360, 380], MUTED), ("Pentadienyl cation", [396], CLAIM),
            ("Triphenylpyrylium", [356, 404], CLAIM), ("n = 3 trienal (ladder)", [458], CLAIM)]
    for j, (lab, bands, col) in enumerate(rows):
        y = 7 - j
        if len(bands) == 2 and lab in ("Cyclopentenyl cation", "Pentamethylbenzenium"):
            ax.plot(bands, [y, y], color=col, lw=6, solid_capstyle="round")
        else:
            ax.plot(bands, [y] * len(bands), "o", color=col, ms=9)
    ax.set_xlim(250, 500); ax.set_ylim(-0.8, 8.8)
    ax.set_yticks([7 - j for j in range(len(rows))], [r[0] for r in rows], fontsize=9.5, color=INK)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Band position (nm)", fontsize=10.5, color=INK)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", colors=MUTED)
    fig.text(0.02, 0.008, "Sources: research_notes/acid_stable_dyes.md (Van Wyngarden et al. 2015; Wong et al. 2024; Deno and Sorensen via secondary sources; "
             "Bhowmik et al. 2024).\nBand strengths in 75 to 96% acid at cloud temperatures are not measured: that is bounty 1.", fontsize=9, color=MUTED)
    fig.savefig(out, facecolor="white")


if __name__ == "__main__":
    main(sys.argv[1])
