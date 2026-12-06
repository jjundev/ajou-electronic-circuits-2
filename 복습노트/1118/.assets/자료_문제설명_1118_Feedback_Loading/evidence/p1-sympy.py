import sympy as sp

def solve_p1():
    # General symbols
    gm1, gm2, gm3, gm4, gm5 = sp.symbols('g_m1 g_m2 g_m3 g_m4 g_m5', positive=True)
    ro1, ro2, ro3, ro4, ro5 = sp.symbols('r_O1 r_O2 r_O3 r_O4 r_O5', positive=True)
    vin, vs, v1, v2, vout, ix = sp.symbols('v_in v_s v_1 v_2 v_out i_x')

    # Exact KCL equations (lambda > 0, ideal tail & output bias current sources, body effect neglected)
    id1 = gm1*(vin - vs) + (v1 - vs)/ro1
    id2 = gm2*(vout - vs) + (v2 - vs)/ro2

    eq_vs = sp.Eq(id1 + id2, 0)
    eq_v1 = sp.Eq(id1 + gm3*v1 + v1/ro3, 0)
    eq_v2 = sp.Eq(id2 + gm4*v1 + v2/ro4, 0)
    eq_vout = sp.Eq(-gm5*(v2 - vout) + vout/ro5, ix)

    # 1) Exact closed-loop gain (ix = 0)
    sol_gain = sp.solve([eq_vs.subs(ix, 0), eq_v1, eq_v2, eq_vout.subs(ix, 0)], [vs, v1, v2, vout])
    Av_exact_gen = sp.simplify(sol_gain[vout] / vin)

    # 2) Exact output impedance (vin = 0)
    sol_rout = sp.solve([eq_vs.subs(vin, 0), eq_v1.subs(vin, 0), eq_v2.subs(vin, 0), eq_vout], [vs, v1, v2, vout])
    Rout_exact_gen = sp.simplify(sol_rout[vout] / ix)

    # Symmetric diff pair & current mirror: gm1=gm2=gmN, ro1=ro2=roN, gm3=gm4=gmP, ro3=ro4=roP
    gmN, roN, gmP, roP = sp.symbols('g_m12 r_O12 g_m34 r_O34', positive=True)
    subs_sym = {gm1: gmN, gm2: gmN, ro1: roN, ro2: roN, gm3: gmP, gm4: gmP, ro3: roP, ro4: roP}

    Av_sym = sp.factor(sp.simplify(Av_exact_gen.subs(subs_sym)))
    Rout_sym = sp.factor(sp.simplify(Rout_exact_gen.subs(subs_sym)))

    # Break loop at M2 gate (vf) to get exact open-loop gain and loop gain
    vf = sp.symbols('v_f')
    id1_ol = gmN*(vin - vs) + (v1 - vs)/roN
    id2_ol = gmN*(vf - vs) + (v2 - vs)/roN
    sol_ol = sp.solve([
        sp.Eq(id1_ol + id2_ol, 0),
        sp.Eq(id1_ol + gmP*v1 + v1/roP, 0),
        sp.Eq(id2_ol + gmP*v1 + v2/roP, 0),
        sp.Eq(-gm5*(v2 - vout) + vout/ro5, ix)
    ], [vs, v1, v2, vout])

    Av_ol_vin = sp.factor(sp.simplify(sol_ol[vout].subs({ix: 0, vf: 0}) / vin))
    Av_ol_vf = sp.factor(sp.simplify(sol_ol[vout].subs({ix: 0, vin: 0}) / vf))
    Rout_ol = sp.factor(sp.simplify(sol_ol[vout].subs({vin: 0, vf: 0}) / ix))

    # Verify common-mode gain is identically zero and feedback identity holds identically
    cm_check = sp.simplify(Av_ol_vin + Av_ol_vf)
    Av_fb_exact = sp.simplify(Av_ol_vin / (1 + Av_ol_vin))
    Rout_fb_exact = sp.simplify(Rout_ol / (1 + Av_ol_vin))
    diff_Av_exact_fb = sp.simplify(Av_sym - Av_fb_exact)
    diff_Rout_exact_fb = sp.simplify(Rout_sym - Rout_fb_exact)

    # Standard textbook 2-stage approx: Av1 = gmN * (roN || roP), Av2 = gm5*ro5 / (1 + gm5*ro5)
    Av1_std = gmN * (roN * roP) / (roN + roP)
    Av_SF = gm5 * ro5 / (1 + gm5 * ro5)
    Rout_SF = ro5 / (1 + gm5 * ro5)
    Av_ol_std = Av1_std * Av_SF
    Av_cl_std = sp.factor(sp.simplify(Av_ol_std / (1 + Av_ol_std)))
    Rout_cl_std = sp.factor(sp.simplify(Rout_SF / (1 + Av_ol_std)))

    # Leading-order (large gm*ro = G) series comparison
    G, gm0 = sp.symbols('G g_m0', positive=True)
    subs_G_only = {roN: G/gmN, roP: G/gmP, ro5: G/gm5}
    subs_equal_gm = {gmN: gm0, gmP: gm0, gm5: gm0}
    err_sym_ser = sp.series((1 - Av_sym).subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)
    err_std_ser = sp.series((1 - Av_cl_std).subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)
    err_SF_ser = sp.series((1 - Av_SF).subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)
    rout_sym_ser = sp.series(Rout_sym.subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)
    rout_std_ser = sp.series(Rout_cl_std.subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)
    rout_SF_ser = sp.series(Rout_SF.subs(subs_G_only).subs(subs_equal_gm), G, sp.oo, 3)

    # Numerical check (e.g., gm = 1 mS, rO = 100 kOhm => gm*rO = 100)
    num_subs = {gmN: 1e-3, gmP: 1e-3, gm5: 1e-3, roN: 100e3, roP: 100e3, ro5: 100e3}
    Av_sym_num = float(Av_sym.subs(num_subs))
    Av_std_num = float(Av_cl_std.subs(num_subs))
    Av_SF_num = float(Av_SF.subs(num_subs))
    Rout_sym_num = float(Rout_sym.subs(num_subs))
    Rout_std_num = float(Rout_cl_std.subs(num_subs))
    Rout_SF_num = float(Rout_SF.subs(num_subs))

    print("P1 (P12.27) Independent SymPy Verification")
    print("=" * 60)
    print("1. Exact Symmetric Closed-Loop Gain & Output Impedance:")
    print(f"   Av_sym   = {Av_sym}")
    print(f"   1-Av_sym = {sp.factor(sp.simplify(1 - Av_sym))}")
    print(f"   Rout_sym = {Rout_sym}")
    print("\n2. Open-loop & Feedback Identity Check (K = 1):")
    print(f"   Av_ol (vout/vin | vf=0) = {Av_ol_vin}")
    print(f"   Av_ol (vout/vf  | vin=0) = {Av_ol_vf}")
    print(f"   Common-mode sum (Av_vin + Av_vf) = {cm_check}")
    print(f"   Rout_ol = {Rout_ol}")
    print(f"   Av_sym - Av_ol/(1+Av_ol)     = {diff_Av_exact_fb}")
    print(f"   Rout_sym - Rout_ol/(1+Av_ol) = {diff_Rout_exact_fb}")
    print("\n3. Standard 2-Stage Textbook Approximation (Av1 = gm12*(rO12||rO34)):")
    print(f"   Av_cl_std   = {Av_cl_std}")
    print(f"   1-Av_cl_std = {sp.factor(sp.simplify(1 - Av_cl_std))}")
    print(f"   Rout_cl_std = {Rout_cl_std}")
    print("\n4. Simple Source Follower (M5 alone, lambda > 0, gamma = 0):")
    print(f"   Av_SF   = {sp.factor(Av_SF)}")
    print(f"   1-Av_SF = {sp.factor(1 - Av_SF)}")
    print(f"   Rout_SF = {Rout_SF}")
    print(f"   Rout_SF / Rout_cl_std = {sp.simplify(Rout_SF / Rout_cl_std)}")
    print("\n5. Large Intrinsic Gain Asymptotics (gm*rO = G >> 1, equal gm=gm0):")
    print(f"   1 - Av_sym    ~ {err_sym_ser}")
    print(f"   1 - Av_cl_std ~ {err_std_ser}")
    print(f"   1 - Av_SF     ~ {err_SF_ser}")
    print(f"   Rout_sym      ~ {rout_sym_ser}")
    print(f"   Rout_cl_std   ~ {rout_std_ser}")
    print(f"   Rout_SF       ~ {rout_SF_ser}")
    print("\n6. Numerical Sanity Check (gm = 1 mS, rO = 100 kOhm, gm*rO = 100):")
    print(f"   Av_sym   = {Av_sym_num:.8f}  (1 - Av = {1-Av_sym_num:.6e})")
    print(f"   Av_std   = {Av_std_num:.8f}  (1 - Av = {1-Av_std_num:.6e})")
    print(f"   Av_SF    = {Av_SF_num:.8f}  (1 - Av = {1-Av_SF_num:.6e})")
    print(f"   Rout_sym = {Rout_sym_num:.6f} Ohm")
    print(f"   Rout_std = {Rout_std_num:.6f} Ohm")
    print(f"   Rout_SF  = {Rout_SF_num:.6f} Ohm  (reduction factor = {Rout_SF_num/Rout_sym_num:.3f}x)")

    assert cm_check == 0
    assert diff_Av_exact_fb == 0
    assert diff_Rout_exact_fb == 0

if __name__ == "__main__":
    solve_p1()
