import sympy as sp


def main() -> None:
    s, Vin, Vx, Vp, Vout = sp.symbols("s Vin Vx Vp Vout")
    R1, R2, C1, C2, A, wt = sp.symbols("R1 R2 C1 C2 A wt", positive=True)

    # 1) Ideal op-amp nodal analysis for Fig. 15.60
    # Topology: Vin -- R1 -- Vx -- R2 -- Vp(+) ; Vx -- C2 -- GND ; Vp(+) -- C1 -- Vout ; V(-) -- Vout
    kcl_vp_ideal = sp.Eq((Vout - Vx) / R2 + (Vout - Vout) * s * C1, 0)
    kcl_vx_ideal = sp.Eq((Vx - Vin) / R1 + Vx * s * C2 + (Vx - Vout) / R2, 0)
    sol_ideal = sp.solve([kcl_vp_ideal, kcl_vx_ideal], [Vx, Vout])
    H_ideal = sp.factor(sp.simplify(sol_ideal[Vout] / Vin))
    print(f"Ideal H(s) = Vout/Vin = {H_ideal}")
    print(f"Ideal Vx/Vin = {sp.factor(sp.simplify(sol_ideal[Vx] / Vin))}")

    # 2) Finite op-amp gain A cross-check
    kcl_vp_fin = sp.Eq((Vp - Vx) / R2 + (Vp - Vout) * s * C1, 0)
    kcl_vx_fin = sp.Eq((Vx - Vin) / R1 + Vx * s * C2 + (Vx - Vp) / R2, 0)
    opamp_eq = sp.Eq(Vout, A * (Vp - Vout))
    sol_fin = sp.solve([kcl_vp_fin, kcl_vx_fin, opamp_eq], [Vx, Vp, Vout])
    H_fin = sp.factor(sp.simplify(sol_fin[Vout] / Vin))
    Vc1_fin = sp.simplify((sol_fin[Vp] - sol_fin[Vout]) / Vin)
    Ir2_fin = sp.simplify(((sol_fin[Vx] - sol_fin[Vp]) / R2) / Vin)

    print(f"\nFinite-gain H(s; A) = {H_fin}")
    print(f"Finite-gain V_C1 / Vin = (Vp - Vout)/Vin = {sp.factor(Vc1_fin)}")
    print(f"Finite-gain I_R2 / Vin = (Vx - Vp)/(R2*Vin) = {sp.factor(Ir2_fin)}")

    H_lim = sp.factor(sp.limit(H_fin, A, sp.oo))
    Vc1_lim = sp.limit(Vc1_fin, A, sp.oo)
    Ir2_lim = sp.limit(Ir2_fin, A, sp.oo)
    print(f"\nLimit as A -> oo:")
    print(f"  H(s) = {H_lim}")
    print(f"  V_C1 / Vin = {Vc1_lim}")
    print(f"  I_R2 / Vin = {Ir2_lim}")
    assert sp.simplify(H_ideal - H_lim) == 0
    assert sp.simplify(H_ideal - 1 / (1 + s * R1 * C2)) == 0
    assert Vc1_lim == 0 and Ir2_lim == 0

    # 3) Positive feedback factor beta_+(s) and net loop feedback factor (beta_- - beta_+)
    # With Vin = 0, drive Vout as test voltage and compute Vp/Vout
    kcl_vp_fb = sp.Eq((Vp - Vx) / R2 + (Vp - Vout) * s * C1, 0)
    kcl_vx_fb = sp.Eq(Vx / R1 + Vx * s * C2 + (Vx - Vp) / R2, 0)
    sol_fb = sp.solve([kcl_vp_fb, kcl_vx_fb], [Vx, Vp])
    beta_pos = sp.factor(sp.simplify(sol_fb[Vp] / Vout))
    beta_neg = sp.Integer(1)
    beta_net = sp.factor(sp.simplify(beta_neg - beta_pos))
    print(f"\nFeedback analysis (Vin=0):")
    print(f"  beta_+(s) = Vp/Vout = {beta_pos}")
    print(f"  beta_net(s) = beta_- - beta_+ = {beta_net}")
    print(f"  lim_(s->oo) beta_+(s)   = {sp.limit(beta_pos, s, sp.oo)}")
    print(f"  lim_(s->oo) beta_net(s) = {sp.limit(beta_net, s, sp.oo)}")

    # 4) Compare pole order and high-freq slope with intended Sallen-Key LPF
    # Intended SK LPF: C1 between Vx and Vout, C2 between Vp and GND
    kcl_vp_sk = sp.Eq((Vout - Vx) / R2 + Vout * s * C2, 0)
    kcl_vx_sk = sp.Eq((Vx - Vin) / R1 + (Vx - Vout) * s * C1 + (Vx - Vout) / R2, 0)
    sol_sk = sp.solve([kcl_vp_sk, kcl_vx_sk], [Vx, Vout])
    H_sk = sp.factor(sp.simplify(sol_sk[Vout] / Vin))
    print(f"\nComparison with correct Sallen-Key LPF:")
    print(f"  Correct SK LPF H_SK(s) = {H_sk} (2nd order, -40 dB/dec, complex poles possible)")
    print(f"  Swapped Fig.15.60 H(s) = {H_ideal} (1st order, -20 dB/dec, R2 & C1 idle)")

    # 5) Check high-frequency behavior with integrator op-amp A(s) = wt/s
    H_real_opamp = sp.factor(sp.simplify(H_fin.subs(A, wt / s)))
    print(f"\nWith single-pole/integrator op amp A(s) = wt/s:")
    print(f"  H(s) = {H_real_opamp}")
    # Check asymptotic slope (degree difference) and numerical example
    num_r, den_r = sp.fraction(H_real_opamp)
    print(f"  Numerator degree in s: {sp.Poly(num_r, s).degree()}, Denominator degree in s: {sp.Poly(den_r, s).degree()}")


if __name__ == "__main__":
    main()
