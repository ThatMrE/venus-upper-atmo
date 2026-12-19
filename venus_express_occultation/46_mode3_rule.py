"""Amendment 10D: predicted X-band absorption of a liquid-acid mode 3 against the 51 to 54 km ceiling (45_cloud_liquid_ceiling.py).
Absorption per mass 0.03 to 0.19 dB/km per g/m3 at X band (Fahd & Steffes 1991 model extrapolated, research_notes/mode3_particles.md [C]).
Mass loading from Knollenberg & Hunten 1980: middle cloud mean 6.7 mg/m3, lower cloud mean 20, Table 4 peak 93.
Rule: excluded if prediction > 3 x p84; not testable if below the median; marginal in between.
Usage: python3 -I 46_mode3_rule.py cloud_liquid_ceiling.json out.json"""
import sys, json
c = json.load(open(sys.argv[1])); med, p84 = c['median'], c['p84']
kap = (0.03, 0.19); M = {'middle cloud mean (51 to 56 km)': 6.7e-3, 'lower cloud mean': 20e-3, 'Table 4 peak at 49 km': 93e-3}
out = dict(median=med, p84=p84, cases={})
for k, m in M.items():
    for kv in kap:
        a = kv * m; v = 'excluded' if a > 3 * p84 else 'not testable' if a < med else 'marginal'
        out['cases']['%s, %.2f dB/km per g/m3' % (k, kv)] = dict(pred_dB_km=a, verdict=v)
        print('%-34s kappa %.2f  pred %.2e dB/km  %s' % (k, kv, a, v))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
