# -*- coding: utf-8 -*-
"""Independent blind verification for P12.28 (1113 Voltage-Voltage Feedback)."""

import sympy as sp


def main() -> None:
    lines: list[str] = []
    lines.append("=== P12.28 Independent SymPy Verification ===")

    # Symbols (all positive physical small-signal parameters)
    gm1, gm2, gm3, gm4, gm5 = sp.symbols("gm1 gm2 gm3 gm4 gm5", positive=True)
    ro1, ro2, ro3, ro4, ro5 = sp.symbols("ro1 ro2 ro3 ro4 ro5", positive=True)
    gmb1, gmb2 = sp.symbols("gmb1 gmb2", nonnegative=True)
    Gss, Gload = sp.symbols("Gss Gload", nonnegative=True)

    # Node voltages with gate of M2 broken and driven by vt, vin = 0
    # Gate of M2 has infinite low-frequency input impedance -> zero loading effect when breaking loop at G2.
    vp, vy, vx, vout, vt = sp.symbols("vp vy vx vout vt")

    go1, go2, go3, go4, go5 = 1 / ro1, 1 / ro2, 1 / ro3, 1 / ro4, 1 / ro5

    # Small-signal currents:
    # M1 (NMOS): gate=0, source=vp, drain=vy -> id1 (drain to source)
    id1 = -(gm1 + gmb1) * vp + go1 * (vy - vp)
    # M2 (NMOS): gate=vt, source=vp, drain=vx -> id2 (drain to source)
    id2 = gm2 * (vt - vp) - gmb2 * vp + go2 * (vx - vp)
    # M3 (PMOS diode-connected): source=0, gate=drain=vy -> isd3 (source to drain)
    isd3 = -(gm3 + go3) * vy
    # M4 (PMOS): source=0, gate=vy, drain=vx -> isd4 (source to drain)
    isd4 = -gm4 * vy - go4 * vx
    # M5 (PMOS CS): source=0, gate=vx, drain=vout -> isd5 (source to drain)
    isd5 = -gm5 * vx - go5 * vout

    # KCL equations at nodes P, Y, X, out
    eq_p = sp.Eq(id1 + id2, Gss * vp)
    eq_y = sp.Eq(id1, isd3)
    eq_x = sp.Eq(id2, isd4)
    eq_out = sp.Eq(isd5, Gload * vout)

    sol_gen = sp.solve([eq_p, eq_y, eq_x, eq_out], [vp, vy, vx, vout], dict=True)[0]
    ratio_gen = sp.simplify(sol_gen[vout] / vt)
    lines.append("\n[1] General exact return ratio vout / vt (with Gss, Gload, gmb):")
    lines.append(f"vout/vt = {ratio_gen}")

    # Ideal tail & load current sources, no body effect (Gss=0, Gload=0, gmb=0)
    subs_ideal_src = {Gss: 0, Gload: 0, gmb1: 0, gmb2: 0}
    vx_over_vt_ideal = sp.simplify((sol_gen[vx] / vt).subs(subs_ideal_src))
    vout_over_vx_ideal = sp.simplify((sol_gen[vout] / sol_gen[vx]).subs(subs_ideal_src))
    vout_over_vt_ideal = sp.simplify(ratio_gen.subs(subs_ideal_src))

    lines.append("\n[2] Exact expressions with ideal tail & load sources (Gss=0, Gload=0, gmb=0):")
    lines.append(f"vx/vt       = {vx_over_vt_ideal}")
    lines.append(f"vout/vx     = {vout_over_vx_ideal}")
    lines.append(f"vout/vt     = {vout_over_vt_ideal}")

    # Symmetric differential pair & mirror: gm1=gm2=gmn, ro1=ro2=ron, gm3=gm4=gmp, ro3=ro4=rop
    gmn, gmp, ron, rop = sp.symbols("gmn gmp ron rop", positive=True)
    subs_sym = {gm1: gmn, gm2: gmn, ro1: ron, ro2: ron, gm3: gmp, gm4: gmp, ro3: rop, ro4: rop}
    vx_over_vt_sym = sp.simplify(vx_over_vt_ideal.subs(subs_sym))
    vout_over_vt_sym = sp.simplify(vout_over_vt_ideal.subs(subs_sym))
    ro_par_sym = (ron * rop) / (ron + rop)
    exact_sym_factored = gmn * ro_par_sym * gm5 * ro5 * (2 * gmp * rop + 1) / (2 * (gmp * rop + 1))

    lines.append("\n[3] Exact expressions with matched pairs (gm1=gm2=gmn, ro1=ro2=ron, gm3=gm4=gmp, ro3=ro4=rop):")
    lines.append(f"vx/vt (sym)   = {vx_over_vt_sym}")
    lines.append(f"vout/vt (sym) = {vout_over_vt_sym}")
    lines.append(f"Check factored form == exact sym? diff = {sp.simplify(vout_over_vt_sym - exact_sym_factored)}")

    # Sign proof for matched and unmatched exact expressions
    num_vx, den_vx = sp.fraction(sp.together(vx_over_vt_ideal))
    num_vout, den_vout = sp.fraction(sp.together(vout_over_vt_ideal))
    lines.append("\n[4] Positivity / sign check for exact unmatched expression:")
    lines.append(f"vx/vt numerator   = {sp.factor(num_vx)}")
    lines.append(f"vx/vt denominator = {sp.factor(den_vx)}")
    lines.append(f"vout/vt numerator   = {sp.factor(num_vout)}")
    lines.append(f"vout/vt denominator = {sp.factor(den_vout)}")
    lines.append(f"Is vx/vt < 0 identically for all positive gm, ro?   {bool(sp.ask(sp.Q.negative(vx_over_vt_ideal)))}")
    lines.append(f"Is vout/vx < 0 identically for all positive gm, ro? {bool(sp.ask(sp.Q.negative(vout_over_vx_ideal)))}")
    lines.append(f"Is vout/vt > 0 identically for all positive gm, ro? {bool(sp.ask(sp.Q.positive(vout_over_vt_ideal)))}")

    # High intrinsic gain limit: gm*ro >> 1 -> introduce scaling parameter eps -> 0 with ro -> ro / eps
    eps = sp.Symbol("eps", positive=True)
    vx_scaled = vx_over_vt_sym.subs({ron: ron / eps, rop: rop / eps})
    vout_scaled = vout_over_vt_sym.subs({ron: ron / eps, rop: rop / eps, ro5: ro5 / eps})

    vx_dom_coeff = sp.limit(eps * vx_scaled, eps, 0)
    vx_asymp = sp.simplify(vx_dom_coeff / eps).subs(eps, 1)

    vout_dom_coeff = sp.limit((eps ** 2) * vout_scaled, eps, 0)
    vout_asymp = sp.simplify(vout_dom_coeff / (eps ** 2)).subs(eps, 1)

    lines.append("\n[5] High intrinsic gain approximation (gm*ro >> 1):")
    lines.append(f"vx/vt   ~= {vx_asymp} = -gmn * (ron || rop)")
    lines.append(f"vout/vx ~= {-gm5 * ro5}")
    lines.append(f"vout/vt ~= {vout_asymp} = +gmn * gm5 * ro5 * (ron || rop)")

    standard_sym = gmn * ro_par_sym * gm5 * ro5
    diff_asymp = sp.simplify(vout_asymp - standard_sym)
    lines.append(f"Difference (sym asymptotic - gmn*(ron||rop)*gm5*ro5) = {diff_asymp}")

    # Matched gm (gm1=gm2=gm12, gm3=gm4=gm34) with possibly distinct ro1..ro4
    gm12, gm34 = sp.symbols("gm12 gm34", positive=True)
    vx_unmatched_scaled = vx_over_vt_ideal.subs({ro1: ro1 / eps, ro2: ro2 / eps, ro3: ro3 / eps, ro4: ro4 / eps})
    vx_unmatched_asymp = sp.simplify(sp.limit(eps * vx_unmatched_scaled, eps, 0))
    vout_unmatched_asymp = sp.simplify(vx_unmatched_asymp * (-gm5 * ro5))
    vout_gm_matched_asymp = sp.simplify(vout_unmatched_asymp.subs({gm1: gm12, gm2: gm12, gm3: gm34, gm4: gm34}))
    lines.append(f"Unmatched vx/vt (gm*ro >> 1)              = {vx_unmatched_asymp}")
    lines.append(f"Unmatched vout/vt (gm*ro >> 1)            = {vout_unmatched_asymp}")
    lines.append(f"Matched-gm vout/vt (distinct ro1..ro4)    = {vout_gm_matched_asymp} == gm12*gm5*ro5*(ro2 || ro4)")

    # Numerical sanity check comparing exact vs high-gain approximation
    num_vals = {
        gm1: 1e-3, gm2: 1e-3, gm3: 0.8e-3, gm4: 0.8e-3, gm5: 1.5e-3,
        ro1: 100e3, ro2: 100e3, ro3: 80e3, ro4: 80e3, ro5: 50e3,
        gmn: 1e-3, gmp: 0.8e-3, ron: 100e3, rop: 80e3,
    }
    val_exact = float(vout_over_vt_sym.subs(num_vals))
    val_approx = float(standard_sym.subs(num_vals))
    rel_err = abs(val_exact - val_approx) / abs(val_exact)
    lines.append("\n[6] Numerical sanity check (typical CMOS values: gm~1mS, ro~50-100kOhm):")
    lines.append(f"Exact vout/vt      = {val_exact:.6f}")
    lines.append(f"Approx vout/vt     = {val_approx:.6f}")
    lines.append(f"Relative diff      = {rel_err:.6e} (because gm*ro ~ 64..100 >> 1)")

    # Finite tail resistance Rss numerical check
    val_with_rss = float(ratio_gen.subs({**num_vals, Gss: 1 / 200e3, Gload: 0, gmb1: 0, gmb2: 0}))
    lines.append(f"With Rss=200kOhm   = {val_with_rss:.6f} (still strongly positive)")

    # Sign convention summary (both common conventions in Razavi Ch.12):
    lines.append("\n[7] Feedback polarity & loop-gain conventions:")
    lines.append("Return ratio (open-loop transfer vout/vt) = +gm1,2 * (ro2 || ro4) * gm5 * ro5 > 0")
    lines.append("Inverting stages around the loop: 2 inversions ((1) M2 gate -> drain node X; (2) M5 PMOS CS gate -> drain Vout)")
    lines.append("Total phase shift around loop = 180 + 180 = 360 deg (0 deg, in-phase) => Positive feedback")
    lines.append("Under negative-feedback convention LG = -vout/vt: LG = -gm1,2 * (ro2 || ro4) * gm5 * ro5 < 0 (=> positive feedback)")

    # Comparison note with Fig 12.92 (NMOS source follower M5):
    ratio_sf_approx = sp.simplify(vx_asymp * (gm5 * ro5 / (1 + gm5 * ro5)))
    lines.append("\n[8] Contrast with NMOS source follower (Fig 12.92):")
    lines.append(f"NMOS SF return ratio vout/vt ~= {ratio_sf_approx} < 0 (negative feedback)")

    output = "\n".join(lines) + "\n"
    out_path = r"C:\Users\Hyunjun\.cache\ec2-v3-refresh-20261206-174537\epe-1113\review-1113-Voltage_Voltage_Feedback\evidence\p1-result.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(output)
    print(output)


if __name__ == "__main__":
    main()
