"""POST HOC: what mixing ratio of each candidate carrier would produce the in-cloud P+ signal?
X = (P+/CO2+ count ratio at 70 eV) x sigma(CO2 -> CO2+) / sigma(carrier -> P+). Inlet enrichment and mass
discrimination ignored (factor of a few). P+/CO2+ from the in-cloud flow-test ratio P+/13CO2+ (p_energy_dependence.json)
times 13CO2+/CO2+ = 0.0120 (13C/12C 0.0112 plus 12C16O17O).
Cross sections at 70 eV (1e-16 cm2): CO2 -> CO2+ 2.13 (Song 2024). P atom 2.94 (BEB, research_notes/p_filament_tests.md).
Molecules: total ionization estimated [est, +/-50%] times the NIST 70 eV P+ fraction of total ion current (dl_p_ms jdx).
Aerosol route: VeGa XRF phosphorus of the same order as sulfur at 47 to 52 km (via Bains 2021, Petkowski 2024); lower cloud
H2SO4 10 to 20 mg/m3 -> S 3 to 6 mg/m3 -> P 1 to 5 mg/m3, expressed as P atoms per gas molecule at 51 km.
Usage: python3 -I 39_p_quantity.py p_energy_dependence.json out.json"""
import sys, json
d = json.load(open(sys.argv[1])); r13 = d['flow_test']['ratio_P_per_CO2']; ratio = r13 * 0.0120
sCO2 = 2.13
cands = {  # name: (sigma_total_est, P+ fraction, note)
 'free P atoms': (2.94, 1.0, 'BEB; cannot exist in the gas at Venus conditions, only made inside the instrument'),
 'PH3': (4.6, 0.180, 'NIST fraction 0.180'),
 'P4 vapour': (10.0, 0.10, 'fraction from P+/P4+ 0.08 to 0.22 [S]; pattern test already excludes P4'),
 'PCl3': (10.0, 0.0107, 'NIST; pattern test already excludes PCl3'),
 'POCl3': (11.0, 0.0188, 'NIST'),
 'PF3': (5.0, 0.0305, 'NIST'),
 'trimethyl phosphate': (12.0, 0.0192, 'NIST'),
}
out = dict(P_over_CO2=ratio, carriers={})
print('P+/CO2+ at 70 eV in cloud: %.2e' % ratio)
for k, (st, fr, note) in cands.items():
    X = ratio * sCO2 / (st * fr); out['carriers'][k] = dict(X_ppm=X * 1e6, note=note)
    print('%-22s needs %8.1f ppm   (%s)' % (k, X * 1e6, note))
n51 = 1.0e5 / (1.380649e-23 * 345) * 1e-6
for mg in (1, 5):
    nP = mg * 1e-9 / 30.97 * 6.022e23; out['carriers']['aerosol P, %d mg/m3' % mg] = dict(X_ppm=nP / n51 * 1e6, note='if every particle is captured and fully atomized')
    print('aerosol P %d mg/m3       equals   %8.1f ppm P atoms per gas molecule' % (mg, nP / n51 * 1e6))
out['remote_PH3_limits_ppb'] = 'about 1 to 20 ppb claimed or allowed at 55 to 75 km (Greaves 2021; Encrenaz 2020 < 5 ppb; Cordiner 2022 < 0.8 ppb above 75 km)'
json.dump(out, open(sys.argv[2], 'w'), indent=1)
