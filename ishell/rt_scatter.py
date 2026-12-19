"""Amendment 19: thermal emission with multiple scattering, for the night-side 2.3 um window.
Two-stream fluxes, hemispheric mean for thermal sources (Toon et al. 1989, Table 1: gamma1 = 2 - w(1+g),
gamma2 = w(1-g)), delta-M scaled Henyey-Greenstein (f = g^2). Layers are uniform, each with a constant Planck
function (the layer temperature from 08, as in 09). Layers are combined by adding: each layer gets its diffuse
reflectance R, transmittance T and emission E = pi B (1 - R - T). Interface fluxes come from the stacks above and
below each interface. The emergent intensity at mu is then integrated along the line of sight with the source
function S = (1 - w) B + w [ (F+ + F-) / (2 pi) + 3 g mu (F+ - F-) / (4 pi) ] (two-term phase function, scaled
w and g), linear in optical depth across each sublayer (Toon et al. 1989 source-function method, simplified).
Each 2 km layer is split into nsub identical sublayers for the numerics only; the model layers stay 2 km thick.
Bottom boundary: black, at the temperature of the lowest layer (as 09). Top: no incident flux (night side)."""
import numpy as np


def layer_rt(tau, w, g):
    """delta-M scaled tau, w, g -> two-stream R, T for one homogeneous layer (arrays broadcast)."""
    g1 = 2.0 - w * (1.0 + g); g2 = w * (1.0 - g)
    lam = np.sqrt(np.maximum(g1 * g1 - g2 * g2, 1e-30)); Gam = g2 / (g1 + lam)
    x = np.exp(-lam * tau); den = 1.0 - Gam * Gam * x * x
    return Gam * (1.0 - x * x) / den, (1.0 - Gam * Gam) * x / den


def delta_m(tau, w, g):
    f = g * g; tp = tau * (1.0 - w * f)
    wp = np.where(tp > 0, w * (1.0 - f) / np.maximum(1.0 - w * f, 1e-30), 0.0)
    gp = (g - f) / np.maximum(1.0 - f, 1e-30)
    return tp, wp, gp


def emergent(tau, w, g, B, mu, nsub=4, return_fluxes=False, Ftop=0.0):
    """tau, w, g, B: arrays (NL, Nnu), layer 0 at the BOTTOM (as in 08). Returns I(mu) at the top, (Nnu,).
    Ftop: diffuse downward flux incident at the top (0 for the night side; pi B for the isothermal cavity check).
    Uses delta-M internally. w = 0 everywhere gives the exact no-scattering line-of-sight solution."""
    tau, w, g = delta_m(np.asarray(tau, float), np.asarray(w, float), np.asarray(g, float))
    # top-first sublayers
    t = np.repeat(tau[::-1] / nsub, nsub, axis=0); w = np.repeat(w[::-1], nsub, axis=0)
    g = np.repeat(g[::-1], nsub, axis=0); Bl = np.repeat(B[::-1], nsub, axis=0); M = t.shape[0]
    R, T = layer_rt(t, w, g); E = np.pi * Bl * (1.0 - R - T)
    Bs = B[0]                                    # black lower boundary at the lowest-layer temperature
    # stack above each interface i (layers 0..i-1): reflectance seen from below, emission out of its bottom
    Rb = np.zeros((M + 1,) + t.shape[1:]); Ed = np.zeros_like(Rb); Ed[0] = Ftop
    for i in range(M):
        D = 1.0 / (1.0 - Rb[i] * R[i])
        Rb[i + 1] = R[i] + T[i] * T[i] * Rb[i] * D
        Ed[i + 1] = E[i] + T[i] * D * (Ed[i] + Rb[i] * E[i])
    # stack below each interface i (layers i..M-1 and the surface): reflectance seen from above, emission up
    Rt = np.zeros_like(Rb); Eu = np.zeros_like(Rb); Eu[M] = np.pi * Bs
    for i in range(M - 1, -1, -1):
        D = 1.0 / (1.0 - R[i] * Rt[i + 1])
        Rt[i] = R[i] + T[i] * T[i] * Rt[i + 1] * D
        Eu[i] = E[i] + T[i] * D * (Eu[i + 1] + Rt[i + 1] * E[i])
    Fm = (Ed + Rb * Eu) / (1.0 - Rb * Rt); Fp = Eu + Rt * Fm
    # line of sight, bottom to top
    I = Bs * np.ones(t.shape[1:])
    for i in range(M - 1, -1, -1):
        def S(k):
            return (1.0 - w[i]) * Bl[i] + w[i] * ((Fp[k] + Fm[k]) / (2 * np.pi) + 3 * g[i] * mu * (Fp[k] - Fm[k]) / (4 * np.pi))
        S0, S1 = S(i), S(i + 1)                  # top, bottom of sublayer i
        tt = np.exp(-t[i] / mu); a = np.where(t[i] > 1e-8, mu / np.maximum(t[i], 1e-30) * (1 - tt) - tt, 0.5 * t[i] / mu)
        I = I * tt + S0 * (1 - tt) + (S1 - S0) * a
    return (I, Fp, Fm) if return_fluxes else I
