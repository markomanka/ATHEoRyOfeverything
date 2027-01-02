"""Numbers behind docs/pulsation-and-concentrations.md: can the beating, stretching and
growth of the wall change concentrations in it?

    python model/volume/pulsation_numbers.py        (about 20 seconds)

A. Gels under cyclic load (Albro 2008, 2010): the published equations, solved with the edge
   fixed in space and with the edge attached to the gel, against the measured uptake. Then a
   single compression, against the code of the same authors that follows the tissue (Ateshian 2011).
B. The mouse carotid as a wet elastic layer: water moved by each beat, and what it does to
   the content of LDL and of a small signal, solved in the frame of the tissue.
C. Water moving back and forth through the endothelium: does it bring in LDL? Against the
   uptake of albumin measured in pig aorta under a pulsing pressure (Batten & Newman 1980).
D. Sizes that need no solver.
All transport problems are linear and periodic: one cycle is solved once, as a matrix.
"""
import numpy as np
from scipy.linalg import solve_banded
from scipy.special import ive

KPA, UM = 1e3, 1e-6
MMHG = 133.322


def cycle(width, coef, bottom, T, nt):
    """Propagator of one cycle for the amounts-conserving problem
    width*d(w c)/dt = -(flux out - flux in) - src*width*c, flux = -G*(c2 - c1) + V*c, c = 1 or 0 beyond the ends.
    coef(t) -> w, G (faces), V (faces), src. bottom: (left value, right value, flux entering left).
    Returns M with c(T) = M[:, :-1] c(0) + M[:, -1], and w at the start."""
    N, dt = len(width), T / nt
    left, right, inflow = bottom

    def ops(t):
        w, G, V, src = coef(t)
        lo, di, up, b = np.zeros(N), src * width, np.zeros(N), np.zeros(N)
        wl = np.r_[0, width[1:], 1] / (np.r_[1, width[:-1], 1] + np.r_[0, width[1:], 0])
        wl[0], wl[-1] = 1.0, 0.0                       # at the ends the value carried is that of the end
        a, c = G + V * wl, -G + V * (1 - wl)           # flux through a face = a*c(left) + c*c(right)
        di[:] += a[1:] - c[:-1]
        up[:-1] = c[1:-1]
        lo[1:] = -a[1:-1]
        b[0] -= a[0] * left + inflow
        b[-1] += c[-1] * right
        return w * width, lo, di, up, b
    M = np.eye(N, N + 1)
    w0, l0, d0, u0, b0 = ops(0.0)
    first = w0 / width
    for n in range(nt):
        w1, l1, d1, u1, b1 = ops((n + 1) * dt)
        A = d0[:, None] * M
        A[1:] += l0[1:, None] * M[:-1]
        A[:-1] += u0[:-1, None] * M[1:]
        rhs = w0[:, None] * M - dt / 2 * A
        rhs[:, -1] -= dt / 2 * (b0 + b1)
        ab = np.zeros((3, N))
        ab[0, 1:], ab[1], ab[2, :-1] = dt / 2 * u1[:-1], w1 + dt / 2 * d1, dt / 2 * l1[1:]
        M = solve_banded((1, 1), ab, rhs)
        w0, l0, d0, u0, b0 = w1, l1, d1, u1, b1
    return M, first


def after(M, n):
    P = np.vstack([M, np.r_[np.zeros(len(M)), 1]])
    return np.linalg.matrix_power(P, n)[:-1, -1]


def settled(M):
    return np.linalg.solve(np.eye(len(M)) - M[:, :-1], M[:, -1])


# ---------------------------------------------------------------- A. gels
RADIUS, STRAIN, HZ = 2e-3, 0.05, 1.0
# name: D in the gel (mean over 40 h of the fitted course), D free, E, Poisson, permeability, water, partition (not used), measured ratio
GELS = {
    "6% gel, 70 kDa": (6.5e-12 - 2.1e-17 * 72000, 37.2e-12, 166e3, .20, 10.3e-15, .934, .36, "2.1"),
    "7% gel, 70 kDa": (None, 37.2e-12, 212e3, .31, 6.7e-15, .918, .21, "6.6"),
    "7% gel, 10 kDa": (None, 126.8e-12, 212e3, .31, 6.7e-15, .918, .67, "1.15"),
    "9% gel, 70 kDa": (None, 37.2e-12, 428e3, .42, 3.6e-15, .902, .08, "14"),
}
COURSE = {"7% gel, 70 kDa": (4.6, 49072, 1.5), "7% gel, 10 kDa": (9.9, 39582, 37.2), "9% gel, 70 kDa": (3.1, 21713, 1.2)}


def gel(D, D0, E, nu, k, phi, hours, frame, strain=STRAIN, nt=300):
    om = 2 * np.pi * HZ
    s, h = [0.0], np.sqrt(2 * D / om) / 6
    while s[-1] < RADIUS:
        s.append(s[-1] + h)
        h = min(1.04 * h, RADIUS / 60)
    rf = (RADIUS - np.array(s) * RADIUS / s[-1])[::-1]
    rf[0] = 0.0
    rc, vol = (rf[1:] + rf[:-1]) / 2, np.diff(rf ** 2) / 2
    HA = (1 - nu) * E / ((1 + nu) * (1 - 2 * nu))
    q, a = np.sqrt(1j * om / (HA * k)), nu / (1 - nu)
    i1 = lambda r: ive(1, q * r) * np.exp(q.real * (r - RADIUS))
    f0, g0 = ive(1, q * RADIUS), ive(0, q * RADIUS)
    U = strain * ((1 - a) / 2 / (q * g0 - f0 / RADIUS + a * f0 / RADIUS) * i1(rf) - rf / 2)     # movement of the gel
    R = D / D0                       # Ateshian 2011, eq. 2.13, as in step() and wall(); D / (phi D0) until 2 January 2027 (1% on the results)
    gap = np.r_[1.0, np.diff(rc), RADIUS - rc[-1]]

    def coef(t):
        ph = np.exp(1j * om * t)
        u, du, e, de = (U * ph).real, (1j * om * U * ph).real, strain * ph.real, (1j * om * strain * ph).real
        if frame == "space":
            return np.ones(len(vol)), rf * D / gap, rf * ((1 - R) * du - R * rf / 2 * de), de
        r, rd = rf + u, du
        plane = np.diff(r ** 2) / np.diff(rf ** 2)
        J = plane * (1 + e)
        dJ = 2 * np.diff(r * rd) / np.diff(rf ** 2) * (1 + e) + plane * de
        water = -np.r_[0, np.cumsum(dJ * vol)]                                             # radius times flux
        Jf = np.r_[J[0], (J[1:] + J[:-1]) / 2, J[-1]]
        side = np.r_[1.0, r[1:] / rf[1:]] * (1 + e)
        return phi + J - 1, rf * D * (phi + Jf - 1) / phi * (side / Jf) ** 2 / gap * phi, R * water, 0.0
    M, w = cycle(vol, coef, (0.0, 1.0, 0.0), 1 / HZ, nt)
    c = after(M, int(hours * 3600 * HZ))
    return (w * c * vol).sum() / (w * vol).sum()


def gels():
    print("A. Uptake after 40 h of loading at 1 Hz, as a multiple of the level reached without loading")
    print("   gel              measured   edge fixed in space   edge attached to the gel")
    for n, (D, D0, E, nu, k, phi, kap, seen) in GELS.items():
        if D is None:
            b, tau, c = COURSE[n]
            D = (c + b * tau / 144000 * (1 - np.exp(-144000 / tau))) * 1e-12
        still = gel(D, D0, E, nu, k, phi, 40, "gel", 1e-9)
        x = [gel(D, D0, E, nu, k, phi, 40, fr) for fr in ("space", "gel")]
        print(f"   {n}   {seen:>6s}   {x[0]:12.2f}   {x[1]:19.2f}      (without loading {still:.2f})")


def step(e0, frame, D=1.2e-12, D0=3.7e-11, HA=.43e6, k=3.6e-15, phi=.902, ramp=.01):
    """A disc compressed once and held (Ateshian 2011, section 3.3; Poisson 0). Highest mean concentration and its time."""
    s, h = [0.0], 4e-7
    while s[-1] < RADIUS:
        s.append(s[-1] + h)
        h = min(1.03 * h, RADIUS / 200)
    rf = (RADIUS - np.array(s) * RADIUS / s[-1])[::-1]
    rf[0] = 0.0
    n, rc, vol, R = len(rf), (rf[1:] + rf[:-1]) / 2, np.diff(rf ** 2) / 2, D / D0
    gap = np.r_[1.0, np.diff(rc), rf[-1] - rc[-1]]
    hl, hr, r = rf[1:-1] - rf[:-2], rf[2:] - rf[1:-1], rf[1:-1]
    lo = (2 - hr / r) / (hl * (hl + hr))
    up = (2 + hl / r) / (hr * (hl + hr))
    t = np.r_[np.linspace(0, ramp, 40), np.geomspace(1.02 * ramp, 1e7, 1500)]
    u, c, J0 = np.zeros(n), np.ones(n - 1), np.ones(n - 1)
    w0 = np.full(n - 1, phi) if frame == "gel" else np.ones(n - 1)
    best = (1.0, 0.0)
    for i in range(1, len(t)):
        dt = t[i] - t[i - 1]
        e, eo = e0 * min(t[i] / ramp, 1), e0 * min(t[i - 1] / ramp, 1)
        ab, b = np.zeros((3, n)), np.zeros(n)
        ab[1, 0] = 1
        ab[2, :-2], ab[0, 2:] = lo, up
        ab[1, 1:-1] = -2 / (hl * hr) + (hr - hl) / (hl * hr) / r - 1 / r ** 2 - 1 / (HA * k * dt)
        b[1:-1] = (r / 2 * (e - eo) - u[1:-1]) / (HA * k * dt)
        ab[1, -1], ab[2, -2] = 1 / hr[-1], -1 / hr[-1]
        un = solve_banded((1, 1), ab, b)
        if frame == "gel":
            rr = rf + un
            J = np.diff(rr ** 2) / np.diff(rf ** 2) * (1 + e)
            w1, src = phi + J - 1, 0.0
            V = -R * np.r_[0, np.cumsum((J - J0) * vol)] / dt
            Jf = np.r_[J[0], (J[1:] + J[:-1]) / 2, J[-1]]
            G = rf * D * (phi + Jf - 1) * (np.r_[1, rr[1:] / rf[1:]] * (1 + e) / Jf) ** 2 / gap
            J0 = J
        else:
            w1, src = np.ones(n - 1), (e - eo) / dt
            V = rf * ((1 - R) * (un - u) / dt - R * rf / 2 * src)
            G = rf * D / gap
        L, Q = G + V / 2, -G + V / 2
        L[-1], Q[-1] = G[-1], -G[-1] + V[-1]
        A = np.zeros((3, n - 1))
        A[1], A[0, 1:], A[2, :-1] = w1 * vol / dt + src * vol + L[1:] - Q[:-1], Q[1:-1], -L[1:-1]
        b = w0 * c * vol / dt
        b[-1] -= Q[-1]
        c = solve_banded((1, 1), A, b)
        w0, u = w1, un
        best = max(best, ((w1 * c * vol).sum() / (w1 * vol).sum(), t[i]))
    return best


def single():
    print("   One compression of 20%, then held: highest mean concentration, as a multiple of the bath")
    a, b = step(-.2, "gel"), step(-.2, "space")
    print(f"   published with moving tissue (Fig. 6, read by eye): 1.26 at 4000 s; ours with the edge attached: {a[0]:.2f} at {a[1]:.0f} s; "
          f"edge fixed in space: {b[0]:.2f}")


# ---------------------------------------------------------------- B. wall
WALL = 32 * UM                          # wall under pressure, median of the vessels in heartbeat_numbers.py (56,000 um^2 around 250 um)
LP_MATRIX = 4.99e-9 / MMHG              # m/s/Pa, mouse carotid without endothelium (Cocciolone 2019)
LP_ENDO = 15.76e-10 / MMHG              # m/s/Pa, rabbit endothelium (Tedgui & Lever 1984)
SOFT = 10 * KPA / np.array([1.26e-2, 0.88e-2, 0.50e-2])   # Pa, stress over volume lost (Chuong & Fung 1984): low, middle, high
MU_WALL = 100 * KPA                     # assumed
HOOP, AXIAL, PULSE = 36.1 * KPA, 18 * KPA, 21.25 * MMHG   # half the swing of a beat: around (heartbeat_numbers.py), along (assumed half), pressure
STRETCH = 0.0875                        # half the cyclic stretch
WATER = 0.7                             # assumed
MEAN_P = 91.7 * MMHG
KT = 1.380649e-23 * 310.15
FREE_LDL = KT / (6 * np.pi * 0.69e-3 * 11e-9)
SPECIES = {"LDL, slow (Truskey 1992)": (5.4e-14, FREE_LDL), "LDL, fast (Zeng 2007)": (5.93e-13, FREE_LDL),
           "10 kDa signal": (0.3 * WATER * 126.8e-12, 126.8e-12)}


def wall(D, D0, hz, endothelium, pump=1.0, soft=SOFT[1], nt=300):
    """Content of the wall with the beat over content without it; swing of water content at the two faces."""
    k, om = LP_MATRIX * WALL, 2 * np.pi * hz
    H = soft / 3 + 4 / 3 * MU_WALL
    third = pump * (HOOP + AXIAL - PULSE / 2) / 3
    drive = pump * PULSE + third
    lam = np.sqrt(1j * om / (H * k))
    # swelling e = a exp(-lam x) + b exp(-lam (L - x))
    X = np.exp(-lam * WALL)
    g = k * H * lam
    if endothelium:
        A = np.array([[g + LP_ENDO * H, (-g + LP_ENDO * H) * X], [H * X, H]])
        a, b = np.linalg.solve(A, [LP_ENDO * drive, third])
    else:
        a, b = np.linalg.solve(np.array([[H, H * X], [H * X, H]]), [drive, third])
    s, h = [0.0], np.sqrt(2 * D / om) / 5
    while s[-1] < WALL / 2:
        s.append(s[-1] + h)
        h = min(1.05 * h, WALL / 80)
    s = np.array(s) * WALL / 2 / s[-1]
    f = np.r_[s, WALL - s[-2::-1]]
    x, width = (f[1:] + f[:-1]) / 2, np.diff(f)
    ec = a * np.exp(-lam * x) + b * np.exp(-lam * (WALL - x))
    ef = a * np.exp(-lam * f) + b * np.exp(-lam * (WALL - f))
    # water flux on faces from conservation: dQ/dx = -de/dt
    Q0 = LP_ENDO * (drive - H * ef[0]) if endothelium else g * (a - b * X)
    Q = Q0 - np.r_[0, np.cumsum(1j * om * ec * width)]
    steady = MEAN_P / (1 / LP_MATRIX + (1 / LP_ENDO if endothelium else 0))
    R = D / D0                                    # Ateshian 2011, eq. 2.13
    gap = np.r_[width[0] / 2, np.diff(x), width[-1] / 2]

    def coef(t, on=1.0):
        ph = on * np.exp(1j * om * t)
        J, Jf, A = 1 + (ec * ph).real, 1 + (ef * ph).real, 1 + STRETCH * pump * ph.real
        G = D * (WATER + Jf - 1) * (A / Jf) ** 2 / gap
        V = R * (steady + (Q * ph).real)
        if endothelium:
            G[0] = V[0] = 0.0
        return WATER + J - 1, G, V, 0.0
    ends = (0.0, 0.0, 1.0) if endothelium else (1.0, 0.0, 0.0)
    out = []
    for on in (1.0, 0.0):
        M, w = cycle(width, lambda t: coef(t, on), ends, 1 / hz, nt)
        out.append((w * settled(M) * width).sum())
    return out[0] / out[1], abs(ef[0]), abs(ef[-1]), abs(Q0), steady, np.sqrt(2) / abs(lam), drive


def walls():
    print("\nB. The healthy mouse carotid in the frame of the tissue: change of the content of the wall caused by the motion")
    for hz, name in ((500 / 60, "heartbeat, 8.3 Hz"), (0.1, "slow rhythm, 0.1 Hz, given the size of a heartbeat")):
        for en in (True, False):
            r = [wall(D, D0, hz, en) for D, D0 in SPECIES.values()]
            print(f"   {name}, endothelium {'intact' if en else 'absent'}: water content swings {100 * r[0][1]:.2f}% at the lumen, "
                  f"{100 * r[0][2]:.1f}% at the outer face, over {r[0][5] / UM:.1f} um")
            print("      " + "; ".join(f"{n}: {100 * (x[0] - 1):+.1f}%" for n, x in zip(SPECIES, r)))
    hi = [wall(D, D0, hz, en, soft=s)[0] for D, D0 in SPECIES.values() for hz in (500 / 60, 0.1) for en in (True, False) for s in SOFT]
    print(f"   over the measured range of compressibility: {100 * (min(hi) - 1):+.1f} to {100 * (max(hi) - 1):+.1f}%")


# ---------------------------------------------------------------- C. endothelium
def gain(ratio):
    """Mean of the inward part of a flow 1 + ratio*sin, over its mean."""
    return 1.0 if ratio <= 1 else (np.arccos(-1 / ratio) + np.sqrt(ratio ** 2 - 1)) / np.pi


def endothelium():
    print("\nC. Water through the intact endothelium")
    r = wall(*SPECIES["LDL, slow (Truskey 1992)"], 500 / 60, True)
    print(f"   steady flow {r[4] * 1e9:.0f} nm/s; swing of the beat up to {r[3] * 1e9:.0f} nm/s = {r[3] / r[4]:.1f} times; "
          f"{r[3] / (np.pi * 500 / 60) * 1e9:.0f} nm of water in and out per beat")
    rabbit = 4.00e-10 / MMHG * MEAN_P
    for f in (0.0, 0.25, 0.5, 1.0):
        print(f"   if {100 * f:3.0f}% of that swing is real: LDL carried in by water x{gain(f * r[3] / r[4]):.2f} (mouse), "
              f"x{gain(f * r[3] / rabbit):.2f} (with the wall of the rabbit)")
    print(f"   smallest swing that has any effect: {100 * r[4] / r[3]:.0f}% of the swing above")


# amplitude of the pressure (kPa), uptake of albumin (1e-8, units of the paper); Table and Fig. 3 of Batten & Newman 1980
STILL = 1.5                                                    # steady 50 mmHg, read from Fig. 3
PIG = {1: ([1.5, 1.6, 5.3, 5.5, 3.7, 4.3, 2.7, 3.1], [1.69, 1.94, 4.44, 4.81, 4.00, 4.11, 1.92, 2.44]),
       5: ([1.7, 6.0, 5.3, 3.7, 4.3, 3.1, 2.5, 3.2], [2.75, 8.72, 7.14, 5.22, 6.92, 5.28, 5.14, 4.97]),
       11: ([4.3, 3.2, 4.0, 2.8, 3.1, 4.4, 2.0, 5.2, 1.5], [2.53, 2.94, 4.11, 5.39, 4.72, 4.31, 2.03, 5.33, 2.83])}
LINE = {1: (.68, .91), 5: (1.20, 1.42), 11: (.60, 1.8)}        # their regressions


def pig():
    print("   Pig aorta, mean 50 mmHg: albumin taken up with a pulse over the uptake at the same steady pressure")
    r_h = .88 / .12                                            # wall 0.12 of the outer radius
    per = 15.76 / 4.00 * (1 + (1.5 * r_h - .5) / 3) / (50 * MMHG / KPA)      # swing over steady flow, per kPa; rabbit conductances
    for hz, (a, up) in PIG.items():
        seen, idea = np.array(up) / STILL, np.array([gain(per * x) for x in a])
        m, q = LINE[hz]
        print(f"   {hz:2d} Hz: measured {seen.min():.1f} to {seen.max():.1f}; idea, nothing adjusted, {idea.min():.1f} to {idea.max():.1f}; "
              f"measured over idea, median {np.median(seen / idea):.2f}; at a normal pulse (half swing 21 mmHg) measured x{(m * 2.83 + q) / STILL:.1f}")
    print(f"   steady pressure instead: 100 mmHg x{2.5 / STILL:.1f}, 150 mmHg x{3.1 / STILL:.1f} (read from Fig. 3)")
    print(f"   idea for the pig at a mean of 92 mmHg and a normal pulse: x{gain(per * 2.83 * 50 / 91.7):.1f}")


# uptake just upstream of a narrowing at a remaining area of about 0.16, and control: Newman 1977, Fig. 5, read by eye
DOG = {"3 hours": 1.1, "1 week": 1.8, "4 weeks": 2.8}
DOG_CONTROL = 0.78


def upstream():
    print("   Dog aorta, area left 0.15 to 0.16: albumin just upstream over control, " + "; ".join(f"{k} x{v / DOG_CONTROL:.1f}" for k, v in DOG.items()))
    wave, length = 439.0, 10.0                                 # mm: heartbeat_numbers.py; from the arch to the collar, assumed
    print("   Mouse: rise of the pulse at the collar if it reflected everything, pressure in the arch unchanged: "
          + ", ".join(f"harmonic {n} {100 * (1 / np.cos(2 * np.pi * n * length / wave) - 1):+.0f}%" for n in (1, 2, 3)))


# ---------------------------------------------------------------- D. sizes
def sizes():
    print("\nD. Sizes that need no solver")
    for hz, n in ((500 / 60, "one heartbeat"), (0.1, "10 s"), (1 / 3600, "one hour")):
        print(f"   distance diffused in {n}: " + "; ".join(f"{s} {np.sqrt(2 * D / hz) / UM:.2g} um" for s, (D, _) in SPECIES.items()))
    print("   time to cross the wall: " + "; ".join(f"{s} {WALL ** 2 / (2 * D) / 3600:.2g} h" for s, (D, _) in SPECIES.items()))
    print(f"   the beat makes the wall {100 * ((1 + STRETCH) ** 2 - 1):.0f}% easier to cross at its widest, {100 * (STRETCH ** 2 / 2):.1f}% on average")
    for tau, n in ((5, "4 to 8 min signal inside cells (Boocock 2020)"),):
        print(f"   a cell signal with a time of {tau} min passes {1 / (2 * np.pi * 500 / 60 * tau * 60):.0e} of a swing at the heartbeat, "
              f"{1 / np.hypot(1, 2 * np.pi * 0.1 * tau * 60):.0e} at 0.1 Hz")
    g, d = 1800 / 56223, 0.03 * 197548 / 56223
    print(f"   growth of 1,800 um2 a day on a wall of 56,223 um2: {100 * g:.1f}% a day; spread evenly, what is held is diluted by {100 * (1 - 1 / (1 + g)):.1f}% a day,"
          f" by {100 * (1 - 1 / (1 + d)):.1f}% between two flow solutions (3% of the lumen)")
    print("   steady water flow against diffusion across the wall (Peclet): " + "; ".join(
        f"{s} {r[4] * WALL / (WATER * D0):.2f}" for (s, (_, D0)), r in zip(SPECIES.items(), [wall(*v, 500 / 60, True) for v in SPECIES.values()])))
    t = np.interp([77.5, 120], [50, 100, 150], [.27, .15, .12])
    print(f"   healthy intima of the rat (Huang 1998), if it kept up with the beat: {t[0]:.2f} to {t[1]:.2f} um, {1e3 * (t[0] - t[1]):.0f} nm of water per beat")
    p = np.array([70, 120, 160.])
    c = np.polyfit(p, [.0025, .0234, .0393], 2)
    print(f"   Meyer 1996, curve through the three pressures: a pulse of 42.5 mmHg changes the mean by {100 * c[0] * 21.25 ** 2 / 2 / np.polyval(c, 91.7):+.1f}%")


if __name__ == "__main__":
    gels()
    single()
    walls()
    endothelium()
    pig()
    upstream()
    sizes()
