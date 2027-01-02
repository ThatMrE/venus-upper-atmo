"""S5 (Amendment 6): methanogen vs abiotic model comparison on the Affholder et al. 2021 simulation tables.

Usage: python3 -I 04_model_comparison.py <affholder_repo_dir> results/E21_osnb.json results/E21_csn.json results/model_comparison.json
Reads only the plain-text CSV tables of gitlab.com/antonin.affholder/enceladus_bayesian_methanogenesis (commit 337953ce).
"""
import sys, os, json
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier

REPO, OSNB, CSN, OUT = sys.argv[1:5]
QW = 6.3072e11                      # mol/yr water flux implied by the authors' observation box
LAB = ['uninhabitable', 'habitable', 'inhabited']
o, c = json.load(open(OSNB)), json.load(open(CSN))
h2lo, h2hi = o['H2_over_H2O_p16_p84']; ch4lo, ch4hi = c['base']['CH4']['p16_p84']
theirs = pd.read_csv(os.path.join(REPO, 'data/observations/observations.csv'), delimiter=';', index_col=0)
boxes = {'theirs': {k: (float(theirs[k].min()), float(theirs[k].max())) for k in ('R1', 'FH2', 'FCH4')},
         'ours': {'R1': (h2lo / ch4hi, h2hi / ch4lo), 'FH2': (h2lo * QW, h2hi * QW), 'FCH4': (ch4lo * QW, ch4hi * QW)}}
out = {'boxes': boxes}
for scen, path in [('standard', 'data/hydrothermal_methane/total_table.csv'), ('higher_methane', 'data/higher_methane/total_table.csv')]:
    t = pd.read_csv(os.path.join(REPO, path), delimiter=';', index_col=0)
    X = t[['R1', 'FH2', 'FCH4']].to_numpy(); y = t['models'].to_numpy()
    rf = RandomForestClassifier(n_estimators=500, random_state=20270102, oob_score=True, n_jobs=-1).fit(X, y)
    for b, box in boxes.items():
        lg = {k: np.log10(v) for k, v in box.items()}
        inside = np.ones(len(t), bool)
        for k in ('R1', 'FH2', 'FCH4'):
            inside &= (t[k] >= lg[k][0]) & (t[k] <= lg[k][1])
        n = {l: int((inside & (y == l)).sum()) for l in LAB}; tot = sum(n.values())
        centre = np.array([[np.mean(lg['R1']), np.mean(lg['FH2']), np.mean(lg['FCH4'])]])
        pr = dict(zip(rf.classes_, rf.predict_proba(centre)[0]))
        out[f'{scen}_{b}'] = dict(n_inside=n, n_total_inside=tot,
                                  rejection=None if tot < 20 else {l: n[l] / tot for l in LAB},
                                  random_forest={l: float(pr[l]) for l in LAB}, oob_accuracy=float(rf.oob_score_))
        print(scen, b, n, {l: round(float(pr[l]), 3) for l in LAB}, 'oob %.3f' % rf.oob_score_, flush=True)
out['S5a_control_pass'] = bool(out['standard_theirs']['rejection'] and
    out['standard_theirs']['rejection']['inhabited'] > max(out['standard_theirs']['rejection'][l] for l in LAB[:2]))
json.dump(out, open(OUT, 'w'), indent=1); print('S5a pass:', out['S5a_control_pass']); print(json.dumps(boxes))
