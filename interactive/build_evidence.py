"""Collect the numbers behind the interactive evidence page from the result files of each test.

Usage (from the repository root):
  python3 -I interactive/build_evidence.py <path to gas_samples.csv> interactive/evidence.json

gas_samples.csv is the Pioneer Venus LNMS count table from
https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv
Every other input is a results file in this repository. Nothing is typed in by hand
except the published claim values, which are labelled as such."""
import sys, csv, json, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(root, *a)
load = lambda *a: json.load(open(P(*a)))

# 1. Pioneer Venus mass spectrometer, 51.3 km refit with release terms
h = load('lnms_deconvolution', 'h2s_release_fit.json')
rows = list(csv.DictReader(open(sys.argv[1])))
scan = [r for r in rows if r['alt'].strip() == '51.3' and r['eV'].strip() == '70'][0]
obs = [float(scan[c]) for c in h['channels']]
label = {'30.973': 'P+ position', '31.006': '13C18O+ (mostly, in clouds)', '33.992': 'mass 34 (PH3+ or H2S+)', '34.005': 'mass 34, high side'}
lnms = {
    'channels': [{'mass': c, 'ion': label.get(c, ''), 'obs': o} for c, o in zip(h['channels'], obs)],
    'models': {k: {'mu': h[k]['mu'], 'lnL': h[k]['lnL'], 'H2S': h[k]['H2S'], 'PH3': h[k]['PH3']} for k in ['none', 'H2S', 'PH3']},
    'PH3_95_upper_with_H2S_free': h['PH3_95_upper_with_H2S_free'],
    'tests': {k: h[k] for k in h if k.startswith('test ')},
    'release_ratio_51_over_clog': h['release_ratio_51_over_clog'],
}

# 2. ALMA phosphine cube: naive SNR at the phosphine position against line-free surrogates, per recipe
a = load('alma_injection_recovery', 'results.json')
alma = [{'order': r['order'], 'halfw': r['halfw'],
         'obs_snr': r['observed']['whole disc']['snr'],
         'surr_sd': r['surrogate']['whole disc']['snr_sd'],
         'fp_any3': r['surrogate']['whole disc']['fp_any3'],
         'p_observed': r['surrogate']['whole disc']['p_observed']} for r in a['rows']]

# 3. JCMT pre-registered test
j = load('jcmt_phosphine', 'results_unblinded.json')
names = {'D1': '2017', 'D2': '2020', 'D3': 'Feb 2022', 'D4': '2023', 'D5': 'Apr 2025'}
jcmt = []
for k, lab in names.items():
    d = j['datasets'][k]
    jcmt.append({'id': k, 'label': lab, 'n_obs': d['n_kept'], 'T0': d['T0_one_sided'],
                 'surr': [{'v': float(v), 'T': t} for v, t in d['surrogate_T_one_sided'].items() if t is not None],
                 'p_one': d['p_one_sided'][0], 'p_two': d['p_two_sided'][0], 'p_floor': d['p_floor'],
                 'depth_mK': 1000 * d['depth_k3_h5_K'], 'depth_err_mK': 1000 * d['depth_err_K'],
                 'sens5_K': d['sensitivity_median_p_le_0p01']['fw5.0']['depth_K'],
                 'nights': [{'date': n, 'snr': s} for n, s in d['per_night_snr_k3_h5'].items()]})

# 4. Glycine at 261.879 GHz
g = load('alma_glycine', 'results.json')
glycine = {'claimed_snr': 16.7, 'claimed_note': 'published claim (Manna, Pal and Hazra 2020)',
           'rows': [{'order': r['order'], 'halfw': r['halfw'], 'snr': r['glycine']['261.879']['whole disc'],
                     'fp_any3': r['offsets']['fp_any3']} for r in g['rows']]}

# 5. Ultraviolet absorber, layered cloud model misfit (rms of ln I/F)
L = load('venus_uv_osso', 'cloud_conditions', 'results_layered_osso_T.json')
pick = [('no absorber', 'No absorber', 'reference'),
        ('cis+trans OSSO (calculated)', 'OSSO, earlier calculation', 'OSSO'),
        ('cis+trans OSSO (this work, 230K_alt2020shift)', 'OSSO at 230 K, 2020 band positions', 'OSSO'),
        ('cis+trans OSSO (this work, 230K)', 'OSSO at 230 K, this work', 'OSSO'),
        ('cis+trans OSSO (Frandsen 2016 Lorentzian 0.6 eV)', 'OSSO, Frandsen 2016 band shape', 'OSSO'),
        ('Perez-Hoyos 2018 absorber (MESSENGER-derived)', 'Empirical absorber (Perez-Hoyos 2018)', 'reference'),
        ('FeCl3, 12.2 M HCl', 'Ferric chloride in 12.2 M HCl', 'iron')]
uv = []
for key, name, kind in pick:
    v = L[key]; best = v[v['best']] if 'best' in v else v
    uv.append({'name': name, 'kind': kind, 'rms': best['rms'], 'layer': v.get('best', ''),
               'column': best.get('column_per_isomer_cm2')})

json.dump({'lnms': lnms, 'alma': alma, 'jcmt': jcmt, 'glycine': glycine, 'uv': uv}, open(sys.argv[2], 'w'), indent=1)
print('wrote', sys.argv[2])

# Write the self-contained page: the template with the data inlined (no network fetch needed).
tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')
if os.path.exists(tpl):
    data = json.dumps(json.load(open(sys.argv[2]))).replace('</', '<\\/')
    page = open(tpl).read().replace('/*EVIDENCE*/', data)
    out = os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'index.html')
    open(out, 'w').write(page)
    print('wrote', out)
