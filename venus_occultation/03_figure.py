import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = json.load(open(sys.argv[1])); t = r['table']
z = np.array([x['z'] for x in t]); g = lambda k: np.array([x[k] for x in t])
B, O, A, G = '#257de0', '#f47230', '#00b894', '#6b7280'
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 2, figsize=(11, 5.2), sharey=True)
a = ax[0]
a.plot(g('arch'), z, color=G, lw=1.5, ls='--'); a.text(15.5, 50.3, 'archived 1994\n(old lab formula)', color=G, fontsize=9)
a.errorbar(g('qS'), z, xerr=g('qSsd'), color=B, marker='o', ms=4, lw=1.5, capsize=2); a.text(6.3, 46.2, '13 cm band', color=B, fontsize=9)
a.errorbar(g('qX'), z + 0.12, xerr=g('qXsd'), color=O, marker='s', ms=4, lw=1.5, capsize=2); a.text(5.2, 39.2, '3.6 cm band', color=O, fontsize=9)
a.set_xlabel('Sulfuric acid vapour (ppm)'); a.set_ylabel('Altitude (km)'); a.set_xlim(-1, 22)
a.set_title('Both radio bands give the same vapour profile,\nabout 3 to 4 times lower than the archive', loc='left', fontsize=10.5)
a = ax[1]
a.axvline(0, color=G, lw=1)
a.errorbar(g('js'), z, xerr=g('jssd'), color=A, marker='o', ms=4, lw=1.5, capsize=2)
a.annotate('3.6 cm excess at 38 to 40 km\n(sharp layer, or a resolution artefact)', xy=(290, 39.5), xytext=(150, 44), fontsize=9, color='#374151', arrowprops=dict(arrowstyle='-', color=G))
a.set_xlabel('Sulfur dioxide needed to explain the leftover dimming (ppm)'); a.set_xlim(-400, 500)
a.set_title('No consistent sulfur dioxide signal:\nall-altitude mean 1 ± 17 ppm (statistical)', loc='left', fontsize=10.5)
fig.text(0.01, 0.005, 'Magellan radio occultations, orbits 3212 to 3214, 5 to 6 Oct 1991, about 65° N. Three-orbit weighted means in 1 km bins. Lab opacity formulas as summarised in Akins et al. 2023.', fontsize=7.5, color=G)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(sys.argv[2], dpi=200)
