import sympy as sp

def solve_p5():
    gm1, gm2, RD, R1, R2 = sp.symbols('g_m1 g_m2 R_D R_1 R_2', positive=True)
    iin, vin, vout, ix = sp.symbols('i_in v_in v_out i_x')

    # 1) Exact small-signal KCL (lambda = 0)
    # Gate of M2: vg2 = vout * R2 / (R1 + R2)
    vg2 = vout * R2 / (R1 + R2)

    # For gain & Rin (i_in injected at input node):
    # Input node (M1 source, M2 drain): i_in - g_m1*v_in - g_m2*v_g2 = 0
    # Output node (M1 drain, R_D, R1+R2): g_m1*v_in - v_out/R_D - v_out/(R1 + R2) = 0
    eq_in = sp.Eq(iin - gm1*vin - gm2*vg2, 0)
    eq_out = sp.Eq(gm1*vin - vout/RD - vout/(R1 + R2), 0)

    sol_gain = sp.solve([eq_in, eq_out], [vin, vout])
    Av_exact = sp.factor(sp.simplify(sol_gain[vout] / iin))
    Rin_exact = sp.factor(sp.simplify(sol_gain[vin] / iin))

    # For Rout (i_in = 0, test current i_x injected at v_out):
    eq_in_rout = sp.Eq(-gm1*vin - gm2*vg2, 0)
    eq_out_rout = sp.Eq(ix + gm1*vin - vout/RD - vout/(R1 + R2), 0)
    sol_rout = sp.solve([eq_in_rout, eq_out_rout], [vin, vout])
    Rout_exact = sp.factor(sp.simplify(sol_rout[vout] / ix))

    # 2) Shunt-Shunt Feedback with Loading (unilateral feedback network => exact match!)
    # Input loading (Vout = 0 => vg2 = 0 => M2 drain open since lambda=0): Rin_loaded = 1/g_m1
    # Output loading (Vin = 0): Rout_loaded = R_D || (R1 + R2)
    Rin_loaded = 1 / gm1
    Rout_loaded = RD * (R1 + R2) / (RD + R1 + R2)
    # Open-loop transimpedance R0 (loaded):
    # I_in enters M1 source -> leaves M1 drain -> flows into Rout_loaded => R0 = +Rout_loaded
    R0_loaded = Rout_loaded
    # Feedback factor K = i_F / v_out (when v_in = 0, i_F = g_m2 * v_g2 = g_m2 * R2 / (R1 + R2) * v_out)
    K = gm2 * R2 / (R1 + R2)
    KR0_loaded = sp.factor(K * R0_loaded)

    Av_fb_loaded = sp.factor(sp.simplify(R0_loaded / (1 + KR0_loaded)))
    Rin_fb_loaded = sp.factor(sp.simplify(Rin_loaded / (1 + KR0_loaded)))
    Rout_fb_loaded = sp.factor(sp.simplify(Rout_loaded / (1 + KR0_loaded)))

    assert sp.simplify(Av_exact - Av_fb_loaded) == 0
    assert sp.simplify(Rin_exact - Rin_fb_loaded) == 0
    assert sp.simplify(Rout_exact - Rout_fb_loaded) == 0

    # 3) Large (R1 + R2) approximation: R1 + R2 >> R_D (with divider ratio alpha = R2/(R1+R2) kept fixed)
    # Rout_loaded -> R_D, R0 -> R_D, K*R0 -> g_m2 * (R2/(R1+R2)) * R_D
    R0_approx = RD
    KR0_approx = gm2 * (R2 / (R1 + R2)) * RD
    Av_approx = sp.factor(sp.simplify(R0_approx / (1 + KR0_approx)))
    Rin_approx = sp.factor(sp.simplify((1 / gm1) / (1 + KR0_approx)))
    Rout_approx = sp.factor(sp.simplify(RD / (1 + KR0_approx)))

    # Verify asymptotic limit as R_sum = R1 + R2 -> oo with alpha = R2/(R1+R2) held constant
    Rsum, alpha = sp.symbols('R_sum alpha', positive=True)
    subs_alpha = {R1: (1 - alpha)*Rsum, R2: alpha*Rsum}
    lim_Av = sp.simplify(sp.limit((Av_exact / Av_approx).subs(subs_alpha), Rsum, sp.oo))
    lim_Rin = sp.simplify(sp.limit((Rin_exact / Rin_approx).subs(subs_alpha), Rsum, sp.oo))
    lim_Rout = sp.simplify(sp.limit((Rout_exact / Rout_approx).subs(subs_alpha), Rsum, sp.oo))
    assert lim_Av == 1 and lim_Rin == 1 and lim_Rout == 1

    # Numerical sanity check: gm1=gm2=2 mS, RD=5 kOhm, R1=80 kOhm, R2=20 kOhm (R1+R2=100 kOhm >> 5 kOhm)
    num = {gm1: 2e-3, gm2: 2e-3, RD: 5e3, R1: 80e3, R2: 20e3}
    Av_ap_num = float(Av_approx.subs(num))
    Av_ex_num = float(Av_exact.subs(num))
    Rin_ap_num = float(Rin_approx.subs(num))
    Rin_ex_num = float(Rin_exact.subs(num))
    Rout_ap_num = float(Rout_approx.subs(num))
    Rout_ex_num = float(Rout_exact.subs(num))

    print("P5 (P12.33) Independent SymPy Verification")
    print("=" * 60)
    print("1. Feedback Polarity & Parameters (Shunt-Shunt, lambda=0):")
    print(f"   R0 (approx, R1+R2 >> R_D) = {R0_approx} > 0")
    print(f"   K  = i_F / v_out          = {K} > 0")
    print(f"   Loop gain K*R0 (approx)   = {KR0_approx} > 0 (Negative feedback)")
    print(f"   1 + K*R0 (approx)         = 1 + {KR0_approx}")
    print("\n2. Large (R1 + R2) Closed-Loop Results:")
    print(f"   Gain V_out / I_in = {Av_approx}")
    print(f"   Input impedance   = {Rin_approx}")
    print(f"   Output impedance  = {Rout_approx}")
    print("\n3. Exact KCL (= Exact Feedback Loading Model, zero residual):")
    print(f"   Av_exact   = {Av_exact}  (diff from loaded FB = {sp.simplify(Av_exact - Av_fb_loaded)})")
    print(f"   Rin_exact  = {Rin_exact}  (diff from loaded FB = {sp.simplify(Rin_exact - Rin_fb_loaded)})")
    print(f"   Rout_exact = {Rout_exact}  (diff from loaded FB = {sp.simplify(Rout_exact - Rout_fb_loaded)})")
    print(f"   Asymptotic limits (R1+R2 -> oo, R2/(R1+R2)=alpha fixed): Av={lim_Av}, Rin={lim_Rin}, Rout={lim_Rout}")
    print("\n4. Numerical Sanity Check (gm1=gm2=2 mS, RD=5 kOhm, R1=80 kOhm, R2=20 kOhm):")
    print(f"   K*R0 (approx) = {float(KR0_approx.subs(num)):.4f}")
    print(f"   Av_approx     = {Av_ap_num:.4f} Ohm   | Av_exact   = {Av_ex_num:.4f} Ohm")
    print(f"   Rin_approx    = {Rin_ap_num:.4f} Ohm   | Rin_exact  = {Rin_ex_num:.4f} Ohm")
    print(f"   Rout_approx   = {Rout_ap_num:.4f} Ohm   | Rout_exact = {Rout_ex_num:.4f} Ohm")

if __name__ == "__main__":
    solve_p5()
