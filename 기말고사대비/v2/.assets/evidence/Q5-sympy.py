#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q5 (Passive 2nd-order RLC LPF, fn=100 MHz, 1 dB peaking, L1=80 nH)."""
import math
import sympy as sp


def main() -> None:
    s = sp.Symbol("s")
    L1, C1, R1 = sp.symbols("L_1 C_1 R_1", positive=True)

    ZP = (R1 * (1 / (s * C1))) / (R1 + 1 / (s * C1))
    ZS = s * L1
    H = sp.simplify(ZP / (ZS + ZP))

    wn = 1 / sp.sqrt(L1 * C1)
    Q_expr = R1 * sp.sqrt(C1 / L1)
    H_std = wn**2 / (s**2 + (wn / Q_expr) * s + wn**2)
    assert sp.simplify(H - H_std) == 0

    # Part (2): fn = 100 MHz, 1 dB peaking, L1 = 80 nH
    fn_val = 100e6
    wn_val = 2 * math.pi * fn_val
    L1_val = 80e-9
    Mp = 10 ** (1.0 / 20.0)  # 1.12201845...

    Q_sym = sp.Symbol("Q", positive=True)
    # Solve Q / sqrt(1 - 1/(4Q^2)) = Mp => Q^2 = Mp^2 * (1 - 1/(4Q^2)) => 4Q^4 - 4*Mp^2*Q^2 + Mp^2 = 0
    Q_roots = [float(r) for r in sp.solve(sp.Eq(Q_sym / sp.sqrt(1 - 1 / (4 * Q_sym**2)), Mp), Q_sym)]
    Q_val = [r for r in Q_roots if r > 1 / math.sqrt(2)][0]

    C1_val = 1.0 / (wn_val**2 * L1_val)
    R1_val = Q_val * math.sqrt(L1_val / C1_val)

    # Actual peaking frequency fp and -3 dB cutoff f_-3dB
    fp_val = fn_val * math.sqrt(1 - 1 / (2 * Q_val**2))
    u2 = sp.Symbol("u2", positive=True)
    u3db = math.sqrt([float(r) for r in sp.solve(sp.Eq((1 - u2) ** 2 + u2 / Q_val**2, 2), u2) if float(r) > 0][0])
    f3db_val = fn_val * u3db

    # Direct back-check of |H(j*w)| at DC, fp, fn, f3db
    subs_des = {L1: L1_val, C1: C1_val, R1: R1_val}
    mag = lambda f: abs(complex(H.subs(subs_des).subs(s, 1j * 2 * math.pi * f)))
    mag_dc = mag(1e-3)
    mag_fp = mag(fp_val)
    mag_fn = mag(fn_val)
    mag_3db = mag(f3db_val)
    assert abs(mag_dc - 1.0) < 1e-10
    assert abs(20 * math.log10(mag_fp) - 1.0) < 1e-10
    assert abs(mag_fn - Q_val) < 1e-10
    assert abs(mag_3db - 1 / math.sqrt(2)) < 1e-10

    lines = [
        "=== Q5: Passive 2nd-Order RLC LPF & 1 dB Peaking Design (P15.52 Refined) ===",
        "H(s) = (1/(L1*C1)) / (s^2 + s/(R1*C1) + 1/(L1*C1))",
        "w_n = 1/sqrt(L1*C1), Q = R1*sqrt(C1/L1)",
        f"1 dB peaking (Mp = {Mp:.6f}) -> Q = {Q_val:.4f}",
        f"fn = 100 MHz, L1 = 80 nH -> C1 = {C1_val*1e12:.2f} pF, R1 = {R1_val:.2f} Ohm (Z0 = sqrt(L1/C1) = {math.sqrt(L1_val/C1_val):.2f} Ohm)",
        f"Peaking frequency: fp = {fp_val/1e6:.2f} MHz (< fn, ratio = {fp_val/fn_val:.4f}), |H(j*wp)| = {20*math.log10(mag_fp):.6f} dB",
        f"-3 dB cutoff: f_-3dB = {f3db_val/1e6:.2f} MHz (> fn, ratio = {u3db:.4f}), |H(j*w3db)| = {20*math.log10(mag_3db):.6f} dB",
        f"At fn: |H(j*wn)| = Q = {mag_fn:.4f} ({20*math.log10(mag_fn):.3f} dB)",
        "ALL Q5 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
