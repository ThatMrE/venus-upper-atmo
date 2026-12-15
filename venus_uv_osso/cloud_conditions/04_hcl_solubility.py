"""HCl solubility in concentrated H2SO4 and the chloride available to Fe(III) in Venus cloud droplets.
Data: measured HCl solubilities at p(HCl) = 1 atm, transcribed from the E-AIM Model I data page for H+ - SO4 2- - Cl-
(https://www.aim.env.uea.ac.uk/aim/accent/h-so4-cl.htm), sources Cupr (1928) Rec. Trav. Chim. 47, 55 (a) and
Coppadoro (1909) Gazz. Chim. Ital. 39, 616 (b). Only rows with H2SO4 >= 75 wt% are used.
Assumptions (stated in NOTES.md): Henry's-law (linear) scaling from 1 atm down to trace p(HCl) (dissolved HCl is only
0.05 to 0.4 mol/kg water at 1 atm, so the solutions are dilute in HCl); van't Hoff extrapolation from 273 to 313 K data
(source a, about 83 to 84 wt%) to 230 K; densities 1.75 to 1.84 g/cm3; HCl 0.4 ppm at 60 to 70 km.
Usage: python3 04_hcl_solubility.py out.json"""
import sys, json, numpy as np
rows = [  # m_H2SO4 (mol/kg water), m_HCl (mol/kg water) at 1 atm HCl, t (C), source
    (31.903, 1.701, 0.0, 'a'), (50.461, 0.426, 0.0, 'a'), (35.353, 0.136, 17.0, 'b'), (83.027, 0.166, 17.0, 'b'),
    (40.256, 0.224, 40.0, 'a'), (37.968, 0.210, 40.0, 'a'), (53.973, 0.168, 40.0, 'a'), (39.566, 0.105, 40.0, 'b'),
    (44.672, 0.048, 40.0, 'b'), (51.801, 0.049, 40.0, 'b'), (42.653, 0.072, 70.0, 'b'), (49.852, 0.057, 70.0, 'b'), (51.288, 0.053, 70.0, 'b')]
def wt(m): return 98.079 * m / (1000 + 98.079 * m)
def dens(w): return np.interp(w, [0.75, 0.80, 0.85, 0.90, 0.96], [1.669, 1.727, 1.779, 1.814, 1.835])  # g/cm3 at about 20 C
out = {'rows': []}
for m, h, t, s in rows:
    w = wt(m); fw = 1 - w  # kg water per kg solution
    H_M = h * fw * dens(w)  # mol HCl per litre solution per atm
    out['rows'].append(dict(wt_pct=100 * w, T_K=t + 273.15, m_HCl_per_atm=h, H_M_per_atm=H_M, source=s))
    print(f'{100*w:5.1f} wt%  {t+273.15:6.1f} K  m_HCl {h:6.3f} mol/kg_w/atm  H {H_M:6.3f} M/atm  ({s})')
# van't Hoff from source a at about 83 to 84 wt% (0 C: 0.426 at 83.2 wt%; 40 C: 0.168 at 84.1 wt%)
dHR = np.log(0.426 / 0.168) / (1 / 273.15 - 1 / 313.15)
H0 = 0.426 * (1 - wt(50.461)) * dens(wt(50.461))
out['vant_hoff_minus_dH_over_R_K'] = float(dHR)
for T in (230.0, 260.0, 300.0):
    H = H0 * np.exp(dHR * (1 / T - 1 / 273.15))
    for z, p in ((60, 0.236), (65, 0.098), (70, 0.037)):  # bar, approximate VIRA pressures
        pHCl = 0.4e-6 * p / 1.01325
        out.setdefault('estimates', []).append(dict(T_K=T, z_km=z, p_HCl_atm=pHCl, H_M_per_atm=float(H), HCl_dissolved_M=float(H * pHCl)))
        print(f'83 wt%, {T:.0f} K, {z} km: H {H:.3f} M/atm, p(HCl) {pHCl:.1e} atm -> dissolved HCl {H*pHCl:.1e} M')
out['comparison'] = 'Fe in droplets for the absorber: about 1 wt% FeCl3-equivalent, i.e. about 0.1 M Fe; equilibrium Cl:Fe is therefore < 1e-5.'
json.dump(out, open(sys.argv[1], 'w'), indent=1)
