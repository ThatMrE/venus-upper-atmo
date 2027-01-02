"""S4: methanogenesis affinity relative to Waite et al. 2017.

Usage: python3 -I 02_affinity.py results/E21_osnb.json results/E21_csn.json

Under the Waite 2017 ocean assumptions (same T, pH and gas-to-ocean partitioning), a change in the plume ratios
shifts the affinity A = -dG of CO2 + 4 H2 -> CH4 + 2 H2O by
  dA = R T ln[ (x_H2^4 x_CO2 / x_CH4)_this work / (x_H2^4 x_CO2 / x_CH4)_Waite central ]
Waite central values: H2 0.9%, CO2 0.55%, CH4 0.2% (midpoints of their 0.4-1.4, 0.3-0.8, 0.1-0.3% ranges),
which give A = 50 to 120 kJ/mol over their 273 to 363 K range. H2 and CO2 come from the open source (no wall H2),
CH4 from the closed source.
"""
import sys, json, math
o = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2]))
R = 8.314e-3
W = dict(H2=0.009, CO2=0.0055, CH4=0.002)
cases = {'central': (o['H2_over_H2O'], o['CO2_over_H2O'], c['base']['CH4']['mixing_ratio']),
         'low': (o['H2_over_H2O_p16_p84'][0], o['CO2_over_H2O_p16_p84'][0], c['base']['CH4']['p16_p84'][1]),
         'high': (o['H2_over_H2O_p16_p84'][1], o['CO2_over_H2O_p16_p84'][1], c['base']['CH4']['p16_p84'][0])}
out = {}
for k, (h2, co2, ch4) in cases.items():
    q = (h2 ** 4 * co2 / ch4) / (W['H2'] ** 4 * W['CO2'] / W['CH4'])
    out[k] = dict(H2=h2, CO2=co2, CH4=ch4, dA_273K=R * 273 * math.log(q), dA_363K=R * 363 * math.log(q),
                  A_range_kJ_mol=[50 + R * 273 * math.log(q), 120 + R * 363 * math.log(q)])
print(json.dumps(out, indent=1))
json.dump(out, open('results/affinity.json', 'w'), indent=1)
