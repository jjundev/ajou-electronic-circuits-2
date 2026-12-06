import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def fmt_pos(expr, rd_sym):
    num, den = sp.fraction(sp.together(expr))
    # Evaluate denominator at RD=0, others=1: positive means (1 - T_mag) convention
    val = den.subs(rd_sym, 0)
    val = val.subs({s: 1 for s in val.free_symbols})
    if val < 0:
        num = -num
        den = -den
    return f"({sp.factor(num)})/({sp.factor(den)})"


def main():
    gm1, gm2, RD, RF, RM = sp.symbols("gm1 gm2 RD RF RM", positive=True)
    iin, vs, vg2, vout, vx = sp.symbols("iin vs vg2 vout vx")

    lines = []
    lines.append("=== P6 (2021-1 Final Q3): CG + NMOS Source Follower with Resistive Feedback (Positive Feedback) ===")
    lines.append("Circuit: Input Iin into M1 source (NMOS CG, Vg=Vb=ac gnd, load RD), M2 (NMOS SF, drain=VDD, source=Vout), load RM, feedback RF (lambda=0).")
    lines.append("Feedback type: Current-Voltage (Shunt-Shunt) POSITIVE Feedback (M2 SF is non-inverting).")
    lines.append("")

    # 1) Razavi 12.7.2 Six-step (Shunt-Shunt: both replicas shorted)
    Rin_open = sp.simplify(par(RF, 1 / gm1))
    Rout_open = sp.simplify(par(1 / gm2, RM, RF))

    # Open-loop transimpedance A_open = Vout / Iin
    # vs = Iin * Rin_open
    # vg2 = +gm1 * RD * vs
    # M2 SF: vout = vg2 * gm2 * Rout_open  (since gm2*(vg2 - vout) = vout / (RM||RF) => vout*(gm2 + 1/(RM||RF)) = gm2*vg2)
    A_open = sp.simplify(gm1 * gm2 * RD * Rin_open * Rout_open)  # Positive (> 0)

    # Feedback factor K = If / Vout with input port shorted (vs = 0), Ie = Iin - If
    # Current into M1 source = Iin + Vout/RF = Iin - (-Vout/RF) => If = -Vout/RF => K = -1/RF
    # Note: In positive feedback notation Ie = Iin + If, K_mag = +1/RF and denom is (1 - K_mag * A_open).
    K = -1 / RF
    K_mag = 1 / RF
    KA = sp.simplify(K * A_open)          # Negative (< 0)
    T_mag = sp.simplify(K_mag * A_open)    # Positive magnitude of loop gain; denom = 1 + KA = 1 - T_mag

    A_closed_6step = sp.simplify(A_open / (1 + KA))
    Rin_closed_6step = sp.simplify(Rin_open / (1 + KA))
    Rout_closed_6step = sp.simplify(Rout_open / (1 + KA))

    # 2) Direct Exact KCL/KVL (includes feedforward y12 = 1/RF)
    # Node vs: gm1*vs + (vs - vout)/RF = iin
    # Node vg2: vg2 = gm1*RD*vs
    # Node vout: vout/RM + (vout - vs)/RF = gm2*(vg2 - vout)
    eq_vs = sp.Eq(gm1 * vs + (vs - vout) / RF, iin)
    eq_vout = sp.Eq(vout / RM + (vout - vs) / RF - gm2 * (gm1 * RD * vs - vout), 0)
    sol = sp.solve([eq_vs, eq_vout], [vs, vout])

    A_closed_exact = sp.simplify(sol[vout] / iin)
    Rin_closed_exact = sp.simplify(sol[vs] / iin)

    # Exact Rout: iin = 0, apply vx at vout, measure ix into vout
    vs_t = sp.solve(eq_vs.subs({iin: 0, vout: vx}), vs)[0]
    ix_t = sp.simplify(vx / RM + (vx - vs_t) / RF - gm2 * (gm1 * RD * vs_t - vx))
    Rout_closed_exact = sp.simplify(vx / ix_t)

    # Verify algebraic identity: Exact KCL replaces (gm1*gm2*RD) -> (gm1*gm2*RD + 1/RF)
    Gm_eff = gm1 * gm2 * RD + 1 / RF
    A_open_eff = sp.simplify(Gm_eff * Rin_open * Rout_open)
    T_eff = sp.simplify(K_mag * A_open_eff)
    assert sp.simplify(A_closed_exact - A_open_eff / (1 - T_eff)) == 0
    assert sp.simplify(Rin_closed_exact - Rin_open / (1 - T_eff)) == 0
    assert sp.simplify(Rout_closed_exact - Rout_open / (1 - T_eff)) == 0

    lines.append("[0] Open-loop helper parameters (6-step replica termination):")
    lines.append(f"  Rin_open  = RF||(1/gm1) = {sp.factor(Rin_open)}")
    lines.append(f"  Rout_open = (1/gm2)||RM||RF = {sp.factor(Rout_open)}")
    lines.append(f"  A_open    = +{sp.factor(A_open)} (> 0, non-inverting due to NMOS SF M2)")
    lines.append("")
    lines.append("[1] Subpart (1) Feedback factor & Closed-loop gain (6-step):")
    lines.append(f"  K (If/Vout with Ie=Iin-If) = {K}  (or K_pos = +1/RF with Ie=Iin+If; loop is POSITIVE feedback)")
    lines.append(f"  Loop gain K*A_open = -{sp.factor(T_mag)} < 0 => denominator = 1 + K*A_open = 1 - T_mag")
    lines.append(f"  T_mag = |K*A_open| = {sp.factor(T_mag)}")
    lines.append(f"  A_closed (6-step) = A_open / (1 - T_mag) = {fmt_pos(A_closed_6step, RD)}")
    lines.append("")
    lines.append("[2] Subpart (2) Closed-loop input & output impedances (6-step):")
    lines.append(f"  Rin_closed  = Rin_open  / (1 - T_mag) = {fmt_pos(Rin_closed_6step, RD)}")
    lines.append(f"  Rout_closed = Rout_open / (1 - T_mag) = {fmt_pos(Rout_closed_6step, RD)}")
    lines.append("  Stability note: Positive feedback increases Rin and Rout by 1/(1 - T_mag) when T_mag < 1; if T_mag >= 1, circuit becomes unstable/latched (negative denom).")
    lines.append("")
    lines.append("[3] Exact KCL/KVL comparison (feedforward y12 = 1/RF included):")
    lines.append(f"  A_closed_exact    = {fmt_pos(A_closed_exact, RD)}")
    lines.append(f"  Rin_closed_exact  = {fmt_pos(Rin_closed_exact, RD)}")
    lines.append(f"  Rout_closed_exact = {fmt_pos(Rout_closed_exact, RD)}")
    lines.append("  Identity verified: Exact KCL replaces (gm1*gm2*RD) in 6-step with (gm1*gm2*RD + 1/RF).")
    lines.append("  When gm1*gm2*RD*RF >> 1 (feedforward negligible), Exact KCL reduces to 6-step.")
    lines.append("")

    # Numerical sanity check in stable regime (T_mag < 1, gm1*gm2*RD*RF >> 1):
    # gm1=10mS, gm2=10mS, RD=1k, RF=5k, RM=2k => gm1*gm2*RD*RF = 500 >> 1
    subs_num = {gm1: sp.Rational(10, 1000), gm2: sp.Rational(10, 1000), RD: 1000, RF: 5000, RM: 2000}
    a6 = float(A_closed_6step.subs(subs_num))
    aex = float(A_closed_exact.subs(subs_num))
    ri6 = float(Rin_closed_6step.subs(subs_num))
    riex = float(Rin_closed_exact.subs(subs_num))
    ro6 = float(Rout_closed_6step.subs(subs_num))
    roex = float(Rout_closed_exact.subs(subs_num))
    lines.append("[4] Numerical sanity check in stable region (gm1=10mS, gm2=10mS, RD=1k, RF=5k, RM=2k => gm1*gm2*RD*RF=500 >> 1):")
    lines.append(f"  A_open    = {float(A_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  Rin_open  = {float(Rin_open.subs(subs_num)):.6f} Ohm, Rout_open = {float(Rout_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  T_mag     = {float(T_mag.subs(subs_num)):.6f} (< 1, stable)")
    lines.append(f"  A_closed:   6step={a6:.6f} Ohm, exact={aex:.6f} Ohm, rel_diff={abs(a6-aex)/abs(aex):.6e}")
    lines.append(f"  Rin_closed: 6step={ri6:.6f} Ohm, exact={riex:.6f} Ohm, rel_diff={abs(ri6-riex)/abs(riex):.6e}")
    lines.append(f"  Rout_closed:6step={ro6:.6f} Ohm, exact={roex:.6f} Ohm, rel_diff={abs(ro6-roex)/abs(roex):.6e}")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p6-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
