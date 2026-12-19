"""Readers for laboratory H2SO4/H2O optical constants (HITRAN aerosol files).
load(path) returns (wn, labels, n[wn, col], k[wn, col]) with wn ascending.
Handles Palmer and Williams, Tisdale, Biermann, Niedziela and Myhre layouts:
two blocks (real then imaginary), each a label line followed by rows of
'cm-1 microns v1 v2 ...'. Real and imaginary grids may differ; k is put on the n grid.
"""
import re
import numpy as np

def _blocks(path):
    blocks, cur, labels, pend = [], None, None, None
    for ln in open(path, errors='replace'):
        p = ln.split()
        if not p:
            continue
        if re.search(r'%|[a-z]{1,2}w\d+t\d+', ln) and not re.match(r'^\s*[\d.]+\s+[\d.]+\s', ln):
            toks = re.findall(r'[\d.]+%|[a-z]{1,2}w\d+t\d+', ln)
            if toks:
                pend = toks
            continue
        try:
            v = [float(x) for x in p]
        except ValueError:
            continue
        if pend is not None and len(v) == len(pend) + 2:
            cur = []; blocks.append((pend, cur)); pend = None
        if cur is not None and blocks and len(v) == len(blocks[-1][0]) + 2:
            cur.append(v)
    return blocks

def load(path):
    b = _blocks(path)
    (lab, re_), (lab2, im_) = b[0], b[1]
    re_ = np.array(re_); im_ = np.array(im_)
    o = np.argsort(re_[:, 0]); re_ = re_[o]
    o = np.argsort(im_[:, 0]); im_ = im_[o]
    wn = re_[:, 0]
    k = np.array([np.interp(wn, im_[:, 0], im_[:, 2 + j], left=np.nan, right=np.nan) for j in range(len(lab))]).T
    return wn, lab, re_[:, 2:], k

def nk_at(path, col, wn):
    w, lab, n, k = load(path)
    j = lab.index(col) if isinstance(col, str) else col
    return np.interp(wn, w, n[:, j]), np.interp(wn, w, k[:, j])
