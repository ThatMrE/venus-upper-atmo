"""Static figure of the walkthrough's "Down through the clouds" section.

Built with the Iris approach (github.com/JLSteenwyk/iris): one shared height axis,
each panel answers one question, every mark comes from the ledgers that
extract_ledger.py pulls from the page source, and measured, upper-limit and
claimed values keep the same visual code the page uses (solid, hollow, striped).

Run: python3 -I figure.py <ledger dir> <output dir>
Writes atmo_breakdown.{svg,pdf,png,webp} plus caption.txt and alt.txt.
"""
import csv, math, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pypubfigs import theme_simple

# --print: preprint version. No headline or credit line (the caption carries them), key moved up.
PRINT = "--print" in sys.argv
LEDGER, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

def rows(name):
    with open(LEDGER / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))

layers = rows("layers.csv")
gases = rows("gases.csv")
profile = rows("profile.csv")
for L in layers:
    L["top"], L["bot"] = float(L["top"]), float(L["bot"])
for g in gases:
    g["low_ppm"], g["high_ppm"] = float(g["low_ppm"]), float(g["high_ppm"])
for p in profile:
    p["z"], p["T"], p["P"] = float(p["height_km"]), float(p["temp_K"]), float(p["pressure_bar"])
    p["pv"] = p["pioneer_venus"] == "1"

# Light-theme layer colors from the page (:root --l1..--l6).
LCOL = {"--l1": "#f6f1dc", "--l2": "#f1e3a8", "--l3": "#e9c977", "--l4": "#dca657", "--l5": "#c98a52", "--l6": "#a8664a"}
INK, MUTED, RULE = "#14110f", "#5c5a62", "#dcdce3"
SO2C, H2OC, CLAIM, ACC = "#f47230", "#257de0", "#ec4647", "#1d2bd8"  # page --s2, --s1, --claim, --accent
byid = {L["id"]: L for L in layers}

theme_simple()
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9,
                     "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
                     "svg.fonttype": "none", "pdf.fonttype": 42, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6})

MM = 1 / 25.4
# Web figure: drawn for about 1,100 CSS pixels wide on the walkthrough page.
fig = plt.figure(figsize=(11.5, 6.1 if PRINT else 6.6), facecolor="white")
gs = fig.add_gridspec(1, 5, width_ratios=[1.15, 0.9, 1, 1, 1.5], wspace=0.10,
                      left=0.05, right=0.985, top=0.88 if PRINT else 0.85, bottom=0.09 if PRINT else 0.13)
axs = [fig.add_subplot(gs[0, i]) for i in range(5)]
ZMAX = 90

def bands(ax, alpha=0.55):
    for L in layers:
        ax.axhspan(L["bot"], L["top"], color=LCOL[L["color_var"]], alpha=alpha, lw=0, zorder=0)
        ax.axhline(L["bot"], color="white", lw=0.8, zorder=0.5)
    ax.set_ylim(0, ZMAX)

def logx(ax):
    ax.set_xscale("log"); ax.set_xlim(1e-3, 1e3)
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100, 1000])
    ax.set_xticklabels(["1 ppb", "", "", "1 ppm", "", "", "1000 ppm"])
    tl = ax.get_xticklabels(); tl[0].set_ha("left"); tl[-1].set_ha("right")
    ax.set_xlabel("Abundance (log scale)")

def ptz(z):
    for a, b in zip(profile, profile[1:]):
        if b["z"] <= z <= a["z"]:
            f = (a["z"] - z) / (a["z"] - b["z"])
            return a["T"] + f * (b["T"] - a["T"]), math.exp(math.log(a["P"]) + f * (math.log(b["P"]) - math.log(a["P"])))
    return profile[-1]["T"], profile[-1]["P"]

# ---- a: the column ----
ax = axs[0]
bands(ax, alpha=1)
ax.set_xlim(0, 1)
ax.set_xticks([])
ax.set_ylabel("Height above the surface (km)")
ax.set_yticks(range(0, 91, 10))
for L in layers:
    mid = (L["top"] + L["bot"]) / 2
    h = L["top"] - L["bot"]
    ax.text(0.04, L["top"] - (0.4 if h < 5 else 1.0), L["name"], va="top", fontsize=7.8 if h >= 5 else 7, weight="bold", color=INK)
    modes = [m.split(":") for m in L["drop_modes_um"].split(";") if m]
    if not modes:
        ax.text(0.04, L["top"] - 3.4, "gas only, no particles", va="top", fontsize=6.6, color="#f6f1dc")
        # droplet key, in the empty deep band
        for k, (d, lab) in enumerate([(0.2, "about 0.15 to 0.3 µm"), (1, "about 1 µm"), (4, "mode 3: over 7 µm,\nidentity unknown")]):
            yk = 19.5 - k * 5.0
            ax.scatter([0.10], [yk], s=(3 + 4.5 * math.sqrt(d)) ** 2, facecolor="white", edgecolor=INK, lw=0.6, zorder=3)
            ax.text(0.19, yk, lab, va="center", fontsize=6.6, color="#f6f1dc", linespacing=0.95)
        ax.text(0.04, 23.6, "Droplet families (schematic):", fontsize=6.6, color="#f6f1dc", weight="bold")
    for j, (d, n) in enumerate(modes):
        d = float(d)
        dia = 3 + 4.5 * math.sqrt(d)  # schematic marker diameter in points, grows with sqrt(size); not to scale
        x = 0.60 + j * 0.09
        y = mid
        ax.scatter([x], [y], s=dia ** 2, facecolor="white", edgecolor=INK, lw=0.6, zorder=3, clip_on=False)

for z in [p["z"] for p in profile if p["pv"]]:
    ax.plot([0.94, 1.0], [z, z], color=INK, lw=1.0, solid_capstyle="butt", clip_on=False)
ax.text(0.99, 46.6, "ticks: 1978\nprobe readings", ha="right", va="top", fontsize=6.4, color=MUTED)

ax.set_title("a  The column", loc="left", weight="bold")
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
ax.set_aspect("auto")

# ---- b: temperature ----
ax = axs[1]
bands(ax)
zs = [p["z"] for p in profile]; Tc = [p["T"] - 273.15 for p in profile]
ax.plot(Tc, zs, color=INK, lw=1.0, zorder=3)
ax.scatter([t for t, p in zip(Tc, profile) if not p["pv"]], [p["z"] for p in profile if not p["pv"]],
           s=9, facecolor="white", edgecolor=INK, lw=0.6, zorder=4, label="reference value (rounded)")
ax.scatter([t for t, p in zip(Tc, profile) if p["pv"]], [p["z"] for p in profile if p["pv"]],
           s=12, color=INK, zorder=5, label="1978 probe reading")
t55, p55 = ptz(55.4)
ax.annotate(f"{t55 - 273.15:.0f} °C, {p55:.2f} bar\nat 55.4 km", xy=(t55 - 273.15, 55.4), xytext=(120, 68),
            fontsize=7, color=INK, arrowprops=dict(arrowstyle="-", lw=0.5, color=INK))
ax.annotate("465 °C,\n92 bar", xy=(737 - 273.15, 0), xytext=(230, 9), fontsize=7, color=INK,
            arrowprops=dict(arrowstyle="-", lw=0.5, color=INK))
ax.set_xlim(-120, 500); ax.set_xticks([-100, 0, 200, 400])
ax.set_xlabel("Temperature (°C)")
ax.set_yticklabels([])
ax.legend(loc="upper right", frameon=False, fontsize=6.6, handletextpad=0.2, borderaxespad=0)
ax.set_title("b  Temperature", loc="left", weight="bold")

def draw_bar(ax, lo, hi, y0, y1, kind, color):
    if kind == "m":
        ax.add_patch(Rectangle((lo, y0), hi - lo, y1 - y0, facecolor=color, edgecolor=color, lw=0.6, zorder=3))
    elif kind == "c":
        ax.add_patch(Rectangle((lo, y0), hi - lo, y1 - y0, facecolor="white", edgecolor=color, hatch="//////", lw=0.6, zorder=3))
    else:  # upper limit: anywhere from the left edge up to hi
        ax.add_patch(Rectangle((1e-3, y0), hi - 1e-3, y1 - y0, facecolor="white", edgecolor=color, lw=0.7, ls=(0, (2, 1)), zorder=3))
        ax.plot([hi, hi], [y0, y1], color=color, lw=1.4, zorder=4)

def gas_panel(ax, name, color, title, pad=0.6):
    bands(ax)
    for L in layers:
        hits = [g for g in gases if g["layer"] == L["id"] and g["gas"] == name]
        for g in hits:
            draw_bar(ax, g["low_ppm"], g["high_ppm"], L["bot"] + pad, L["top"] - pad, g["kind"], color)
        if not hits:
            ax.text(1.5e-3, (L["top"] + L["bot"]) / 2, "no value listed", va="center", fontsize=6.6, color=MUTED)
    logx(ax); ax.set_yticklabels([])
    ax.set_title(title, loc="left", weight="bold")

# ---- c: SO2 ----
gas_panel(axs[2], "SO₂", SO2C, "c  SO₂")
axs[2].text(0.0015, 40, "about 130 ppm\nbelow the clouds", fontsize=7, color=INK, va="center")
axs[2].text(30, 84, "under 1 ppm\nabove them", fontsize=7, color=INK, va="center", ha="center")
# ---- d: water ----
gas_panel(axs[3], "H₂O", H2OC, "d  Water vapour")
axs[3].text(0.0015, 20, "about 30 ppm\nbelow the clouds", fontsize=7, color=INK, va="center")

# ---- e: claims and limits ----
ax = axs[4]
bands(ax)
KEEP = ["PH₃", "NH₃", "H₂S", "O₂", "Benzene"]
VERDICT = {("haze-up", "PH₃"): "PH₃ 1 to 20 ppb claimed:\nnot detected in public data",
           ("cloud-mid", "PH₃"): "PH₃", ("cloud-mid", "NH₃"): "NH₃", ("cloud-mid", "H₂S"): "H₂S",
           ("cloud-low", "H₂S"): "H₂S limit 5 ppm",
           ("cloud-up", "O₂"): "O₂ never measured,\nlimit 0.3 ppm",
           ("haze-up", "Benzene"): "benzene limit 3 ppb;\n1978 signal was the inlet",
           ("cloud-up", "Benzene"): "benzene limit 3 ppb"}
for L in layers:
    hits = [g for g in gases if g["layer"] == L["id"] and g["gas"] in KEEP]
    if not hits:
        continue
    span = L["top"] - L["bot"]; n = len(hits); lane = span / n
    for k, g in enumerate(hits):
        y1 = L["top"] - k * lane - 0.2; y0 = y1 - lane + 0.4
        draw_bar(ax, g["low_ppm"], g["high_ppm"], y0, y1, g["kind"], CLAIM if g["kind"] == "c" else INK)
        ax.text(g["high_ppm"] * 1.5, (y0 + y1) / 2, VERDICT.get((L["id"], g["gas"]), g["gas"]),
                va="center", fontsize=6.6, color=INK, linespacing=0.95)
ax.text(0.0015, 39, "Middle cloud (striped lanes), from the\n1978 probe: PH₃ is not required to explain\nits mass-34 signal; H₂S fits it as well.\nNH₃ rests on one tentative report.",
        fontsize=6.6, color=INK, va="center")
logx(ax); ax.set_yticklabels([])
ax.set_title("e  Claims and limits", loc="left", weight="bold")
ax.text(1.5e-3, 18, "nothing claimed\nor limited below\nthe clouds", fontsize=6.6, color=MUTED, va="center")

for a in axs[1:]:
    a.tick_params(axis="y", length=2)
    a.set_yticks(range(0, 91, 10))

# ---- shared key and headline ----
if not PRINT:
    fig.text(0.05, 0.975, "Down through the clouds of Venus: the measured gases change with height, and every life-linked claim is unconfirmed",
         fontsize=10.5, weight="bold", color=INK, va="top")
kx, ky = 0.05, (0.965 if PRINT else 0.925)
def key(x, kind, color, label):
    kax = fig.add_axes([x, ky - 0.012, 0.022, 0.022]); kax.set_xlim(1e-3, 1); kax.set_xscale("log"); kax.set_ylim(0, 1); kax.axis("off")
    draw_bar(kax, 0.05 if kind != "u" else 1e-3, 0.9, 0.1, 0.9, kind, color)
    fig.text(x + 0.026, ky, label, fontsize=7.5, va="center", color=INK)
key(kx, "m", INK, "measured range")
key(kx + 0.13, "u", INK, "upper limit only: anywhere up to the solid edge")
key(kx + 0.42, "c", CLAIM, "claimed or fitted, not confirmed")
if not PRINT:
    fig.text(0.05, 0.012, "Particles in a are schematic, not to scale. Bars span each layer's height; values are layer ranges, not profiles. "
         "Figure: matplotlib + pypubfigs (Steenwyk & Rokas 2021), Iris workflow.", fontsize=6.6, color=MUTED, ha="left")

if PRINT:
    fig.savefig(OUT / "atmo_breakdown_print.pdf")
    fig.savefig(OUT / "atmo_breakdown_print.png", dpi=200)
    print("wrote print version"); sys.exit(0)
for ext in ("svg", "pdf"):
    fig.savefig(OUT / f"atmo_breakdown.{ext}")
fig.savefig(OUT / "atmo_breakdown.png", dpi=200)
from PIL import Image
Image.open(OUT / "atmo_breakdown.png").save(OUT / "atmo_breakdown.webp", quality=90, method=6)
print("wrote", sorted(p.name for p in OUT.glob("atmo_breakdown.*")))
