"""Recovery analysis of the visibility-plane injection runs, and comparison with the archive cube and the image-plane test.
Usage: python3 -I 06_analyze.py <casedir> <archive product dir> <image-plane results.json> <out results.json> [<checkpointA json>]
Expects in <casedir>: base.cube.pbcor.fits, base.cont.pbcor.fits, base.dirtycont.pbcor.fits, the same with '.uvmin33',
and injected cubes named inj_fw<F>_d<D>_v<V>[.uvmin33].cube.pbcor.fits."""
import sys, os, glob, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import curve_fit
from extract_lib import spectra, operators, recover, gauss, ORDERS, HALFW, W
D, ARCH, IMG, OUT = sys.argv[1:5]
arch_cube = glob.glob(ARCH + '/*spw25_45_65.cube*')[0]; arch_cont = glob.glob(ARCH + '/*cont.I.manual.pbcor.fits')[0]
img = json.load(open(IMG))
res = dict(units='line-to-continuum ratio (dimensionless); velocities km/s in the Venus frame, v=0 at 266.9445 GHz', variants={})
def detrended_rms(v, s, vmax=40.0):
    m = np.abs(v) <= vmax; return float(np.std(s[m] - np.polyval(np.polyfit(v[m], s[m], 1), v[m])))
def compare(sa, sb, regs):
    out = {}
    for r in regs:
        a, b = sa[r], sb[r]; d = a - b
        out[r] = dict(rms_mine=float(a.std()), rms_archive=float(b.std()), rms_difference=float(d.std()), mean_difference=float(d.mean()),
                      pearson_r=float(np.corrcoef(a, b)[0, 1]), slope_mine_vs_archive=float(np.polyfit(b, a, 1)[0]))
    return out
A, regs, pats, ainfo = spectra(arch_cube, arch_cont)
res['archive'] = dict(info=ainfo, detrended_rms_whole_disc=detrended_rms(A['v'], A['whole disc']))
for sfx in ('', '.uvmin33'):
    cube = f'{D}/base{sfx}.cube.pbcor.fits'
    if not os.path.exists(cube): continue
    cont = f'{D}/base{sfx}.cont.pbcor.fits'; dcont = f'{D}/base{sfx}.dirtycont.pbcor.fits'; maskc = f'{D}/base.cont.pbcor.fits'
    B, regs, pats, binfo = spectra(cube, cont, maskc)
    Bd, _, _, dinfo = spectra(cube, dcont, maskc)
    v = B['v']; var = dict(info=binfo, dirty_over_clean_continuum_whole_disc=dinfo['cont_mean_disc'] / binfo['cont_mean_disc'])
    var['detrended_rms'] = {r: detrended_rms(v, B[r]) for r in regs}
    if sfx == '' and A['v'].size == v.size and np.allclose(A['v'], v, atol=0.02):
        var['vs_archive'] = compare(B, A, regs + pats); var['vs_archive_grid_offset_kms'] = float(np.abs(A['v'] - v).max())
    elif sfx == '':
        var['vs_archive'] = 'velocity grids differ: mine %d ch %.3f..%.3f, archive %d ch %.3f..%.3f' % (v.size, v[0], v[-1], A['v'].size, A['v'][0], A['v'][-1])
    # observed result at the phosphine frequency and at offset null positions, all 15 recipes
    var['observed'] = []
    for order in ORDERS:
        for w in HALFW:
            row = dict(order=order, halfw=w)
            for v0 in (0.0, -20.0, 20.0):
                band, inn, fit, P = operators(v, v0, order, w)
                row[f'v0={v0:g}'] = {r: dict(zip(('depth', 'snr'), map(lambda x: float(x[0]), recover(B[r][None], band, inn, fit, P)))) for r in regs}
            var['observed'].append(row)
    # injections
    var['injection'] = []
    for f in sorted(glob.glob(f'{D}/inj_fw*{sfx}.cube.pbcor.fits')):
        if sfx == '' and '.uvmin' in f: continue
        m = re.search(r'inj_fw([\d.]+)_d([\d.e-]+)_v(-?[\d.]+?)(\.uvmin\d+)?\.cube', os.path.basename(f)); fw, dp, v0 = map(float, m.groups()[:3])
        I, _, _, _ = spectra(f, cont, maskc)
        case = dict(fwhm=fw, depth=dp, v0=v0, file=os.path.basename(f), regions={})
        for r in regs:
            dif = I[r] - B[r]                                    # differential spectrum: response of the whole chain to the injected line
            g = lambda x, a, c, fwf, o, s: a * np.exp(-4 * np.log(2) * ((x - c) / fwf) ** 2) + o + s * (x - v0)
            try: p, _ = curve_fit(g, v, dif, p0=[-dp * 0.15, v0, fw, 0, 0]); fitd = dict(amp_over_depth=float(-p[0] / dp), centre=float(p[1]), fwhm=float(p[2]), offset_over_depth=float(p[3] / dp), fit_residual_rms_over_depth=float(np.std(dif - g(v, *p)) / dp))
            except Exception as e: fitd = dict(error=str(e))
            case['regions'][r] = dict(pipeline_response=fitd, peak_over_depth=float(-dif.min() / dp))
        gsm = gauss(v, v0, fw, 1.0); case['recipes'] = []
        T = case['regions']['whole disc']['pipeline_response'].get('amp_over_depth', np.nan)
        for order in ORDERS:
            for w in HALFW:
                band, inn, fit, P = operators(v, v0, order, w); true_in = -gsm[band][inn].mean()
                d_dif, _ = recover((I['whole disc'] - B['whole disc'])[None], band, inn, fit, P)
                d_inj, snr_inj = recover(I['whole disc'][None], band, inn, fit, P); d_b, snr_b = recover(B['whole disc'][None], band, inn, fit, P)
                d_ideal, _ = recover(gsm[None], band, inn, fit, P)     # the recipe acting on a perfect Gaussian (pure baseline-fit loss)
                rec = dict(order=order, halfw=w, recovered_frac_of_injected=float(-d_dif[0] / (dp * true_in)),
                           recipe_only_frac_ideal_gaussian=float(-d_ideal[0] / true_in),
                           recovered_frac_relative_to_pipeline_response=float(-d_dif[0] / (dp * true_in * T)),
                           depth_measured_injected=float(d_inj[0]), snr_injected=float(snr_inj[0]), depth_measured_baseline=float(d_b[0]), snr_baseline=float(snr_b[0]))
                if v0 == 0:
                    ir = [x for x in img['rows'] if x['order'] == order and x['halfw'] == w][0]['injection'].get(f'{fw}|{dp}')
                    if ir: rec['image_plane_recovered_frac'] = ir['recovered_frac']
                case['recipes'].append(rec)
        var['injection'].append(case)
    res['variants']['all baselines' if sfx == '' else 'baselines > 33 m'] = var
res['image_plane_observed_whole_disc'] = [dict(order=x['order'], halfw=x['halfw'], **x['observed']['whole disc']) for x in img['rows']]
json.dump(res, open(OUT, 'w'), indent=1)
for name, var in res['variants'].items():
    print('==', name, '| dirty/clean continuum', round(var['dirty_over_clean_continuum_whole_disc'], 4), '| detrended rms whole disc', var['detrended_rms']['whole disc'])
    if isinstance(var.get('vs_archive'), dict): print('   vs archive whole disc', var['vs_archive']['whole disc'])
    elif 'vs_archive' in var: print('  ', var['vs_archive'])
    for c in var['injection']:
        pr = c['regions']['whole disc']['pipeline_response']
        print('  inj fw %g d %g v0 %g | response %s' % (c['fwhm'], c['depth'], c['v0'], {k: round(x, 4) for k, x in pr.items()}))
        print('     recovered frac (order,w): ' + ' '.join('(%d,%g)=%.3f' % (x['order'], x['halfw'], x['recovered_frac_of_injected']) for x in c['recipes']))
