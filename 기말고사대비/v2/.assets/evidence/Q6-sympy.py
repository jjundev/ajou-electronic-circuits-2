#!/usr/bin/env python3
"""SymPy verification for FINAL-V2-Q6(1) (P11.27 BJT f_T vs I_C derivation and limits)."""
import sympy as sp


def main() -> None:
    IC, VT, tauF, Cje = sp.symbols("I_C V_T tau_F C_je", positive=True)
    gm = IC / VT
    Cb = gm * tauF
    Cpi = Cb + Cje
    wT = sp.simplify(gm / Cpi)
    fT = wT / (2 * sp.pi)

    # Check equivalent forms
    fT_form1 = IC / (2 * sp.pi * (IC * tauF + VT * Cje))
    fT_form2 = 1 / (2 * sp.pi * (tauF + VT * Cje / IC))
    assert sp.simplify(fT - fT_form1) == 0
    assert sp.simplify(fT - fT_form2) == 0

    # Limits
    fT_high = sp.limit(fT, IC, sp.oo)
    assert sp.simplify(fT_high - 1 / (2 * sp.pi * tauF)) == 0
    slope_zero = sp.limit(sp.diff(fT, IC), IC, 0)
    assert sp.simplify(slope_zero - 1 / (2 * sp.pi * VT * Cje)) == 0

    # Half-max current I_C,half
    IC_half = VT * Cje / tauF
    assert sp.simplify(fT.subs(IC, IC_half) - fT_high / 2) == 0

    # Strictly increasing & concave down for IC > 0
    df = sp.simplify(sp.diff(fT, IC))
    d2f = sp.simplify(sp.diff(df, IC))
    assert df.subs({IC: 1, VT: 0.026, tauF: 1e-11, Cje: 1e-13}) > 0
    assert d2f.subs({IC: 1, VT: 0.026, tauF: 1e-11, Cje: 1e-13}) < 0

    lines = [
        "=== Q6(1): BJT Transit Frequency f_T(I_C) (P11.27) ===",
        "g_m = I_C / V_T, C_pi = g_m*tau_F + C_je = (I_C/V_T)*tau_F + C_je",
        "f_T(I_C) = 1 / [2*pi*(tau_F + V_T*C_je/I_C)] = I_C / [2*pi*(I_C*tau_F + V_T*C_je)]",
        "Low-current limit (I_C << V_T*C_je/tau_F): f_T ~ I_C / (2*pi*V_T*C_je) (linear rise)",
        "High-current limit (I_C >> V_T*C_je/tau_F): f_T -> 1 / (2*pi*tau_F) (saturates)",
        "Half-max point: I_C = V_T*C_je/tau_F -> f_T = (1/2) * [1/(2*pi*tau_F)]",
        "ALL Q6 ASSERTIONS PASSED",
    ]
    text = "\n".join(lines) + "\n"
    print(text)
    with open(__file__.replace("-sympy.py", "-result.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
