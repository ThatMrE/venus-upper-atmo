"""POST HOC hypothesis screen: where can the SO2 go without a CO leftover? For each route: water used per SO2 removed (w),
co-reactant needed per SO2, known co-reactant supply, leftover, and the mass of solid that would settle out.
Flux scaling phi = 8.41e8 x Kzz from 01_so2_sink_budget.py (Venera 14 gradient 50 to 10 ppm over 50 to 57 km).
Water limit: an eddy flux scales with the mixing-ratio drop across the cloud, so a route using w H2O per SO2 can remove
at most dH2O / (w dSO2) of the SO2 (Rimmer 2021 argument). dH2O = 27 ppm (30 below, 3 at the top); dSO2 = 50 ppm
(Venera 14 at 50 km) or 130 ppm (deep value). Supplies are from research_notes/oxygen_sinks.md and so2_depletion.md; exogenous dust cations taken as 10 x the
meteoritic Fe flux of Amendment 4 (2e5 cm-2 s-1), an order-of-magnitude guess.
Usage: python3 -I 04_storage_hypotheses.py out.json"""
import sys, json
NA, yr = 6.022e23, 3.156e7
coef = 8.407e8; KZZ = (1e3, 1e4); H2SO4_SED = 5.7e11   # Krasnopolsky 2012 sedimenting H2SO4, cm-2 s-1
dH2O, dSO2 = 27.0, (50.0, 130.0)
# name: (class, w, co-reactant, co per SO2, supply cm-2 s-1 or None, leftover, solid, solid grams per SO2 removed (g/mol))
H = {
 'A dissolution in droplet acid': ('storage', 0, '-', 0, None, 'none', 'none (dissolved S(IV))', 0),
 'B ammonium pyrosulfite (NH4)2S2O5': ('storage', 0.5, 'NH3', 1, None, 'none', '(NH4)2S2O5 salt slurry', 91),
 'C calcium sulfite from carbonate dust': ('storage', 0.5, 'CaCO3 dust', 1, 2e6, 'CO2', 'CaSO3.0.5H2O crystals', 129),
 'D magnesium sulfite from hydroxide/oxide dust': ('storage', -1, 'Mg(OH)2 or MgO dust', 1, 2e6, 'H2O', 'MgSO3 crystals', 104),
 'E polysulfone with alkenes': ('storage', 0, 'alkene (C2H4 etc.)', 1, None, 'none', 'poly(alkene sulfone) solid', 92),
 'F aldehyde-bisulfite adducts (HMS type)': ('storage', 1, 'carbonyl (HCHO, enals)', 1, None, 'none', 'sulfonic acids (dissolved)', 112),
 'G sulfur disproportionation (light or life driven)': ('in-cloud', 2 / 3., '-', 0, None, 'elemental S', 'S8 / polymeric S', 32 / 3.),
 'H Claus/Wackenroder with H2S': ('in-cloud', -2, 'H2S', 2, 1e11, 'elemental S, polythionates', 'S8 + polythionic acids', 96),
 'I S(IV) photoautotrophy or CO2 photoreduction': ('in-cloud', 1.5, 'CO2 (abundant)', 0.5, 1e30, 'organic C', 'organic matter (CH2O)n', 15),
 'J water splitting coupled to S(IV)': ('in-cloud', 2, 'H2O', 0, None, 'H2 gas', 'none', 0),
 'K nitrosylsulfuric acid (lead chamber)': ('rate only', 0.5, 'NOx (catalytic, terminal O2)', 0, 1e9, 'needs O2 anyway', 'NOHSO4 chamber crystals', 127),
}
out = {}
for k, (cl, w, co, nco, sup, left, solid, gm) in H.items():
    r = dict(cls=cl, water_per_SO2=w, coreactant=co, leftover=left, solid=solid)
    r['water_cap'] = ['no limit' if w <= 0 else min(1.0, dH2O / (w * d)) for d in dSO2]
    r['phi'] = {}
    for K in KZZ:
        phi = coef * K
        need = phi * nco
        r['phi'][K] = dict(phi=phi, coreactant_needed=need, supply_ratio=(sup / need if (sup and need) else None),
                           solid_g_m2_yr=phi * gm / NA * 1e4 * yr, solid_vs_H2SO4_sed=phi / H2SO4_SED)
    out[k] = r
    cap = ', '.join('%s' % c if isinstance(c, str) else '%.0f%%' % (100 * c) for c in r['water_cap'])
    q = r['phi'][1e4]; q3 = r['phi'][1e3]
    print('%-50s %-9s w %+5.2f water cap %-17s need %-18s supply/need %-9s solid %6.2f..%6.1f g/m2/yr  leftover %s' % (
        k, cl, w, cap, '%s %.1e' % (co, q['coreactant_needed']) if nco else '-',
        '%.1e' % q['supply_ratio'] if q['supply_ratio'] else 'unknown', q3['solid_g_m2_yr'], q['solid_g_m2_yr'], left))
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str)
