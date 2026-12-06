import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def main():
    gm1, gm2, RD, RF, RM = sp.symbols("gm1 gm2 RD RF RM", positive=True)
    iin, vs, vg2, vout, vx = sp.symbols("iin vs vg2 vout vx")

    lines = []
    lines.append("=== P5 (2023-1 Final Q2): CG + PMOS CS TIA with Resistive Shunt-Shunt Feedback ===")
    lines.append("Circuit: Input Iin into M1 source (NMOS CG, Vg=Vb=ac gnd, load RD), M2 (PMOS CS, source=VDD), load RM, feedback RF (lambda=0).")
    lines.append("Feedback type: Current-Voltage (Shunt-Shunt) Negative Feedback.")
    lines.append("")

    # 1) Razavi 12.7.2 Six-step (Current-Voltage / Shunt-Shunt feedback: both replicas shorted)
    # Return replica at input: RF || (1/gm1)
    # Sense replica at output: RM || RF
    Rin_open = sp.simplify(par(RF, 1 / gm1))
    Rout_open = sp.simplify(par(RM, RF))

    # Open-loop transimpedance Av_open = Vout / Iin
    # vs = Iin * Rin_open = Iin * RF / (1 + gm1*RF)
    # id1 (drain to source) = -gm1 * vs => vg2 = -id1 * RD = +gm1 * RD * vs
    # isd2 (source VDD to drain Vout) = gm2 * (-vg2) = -gm1 * gm2 * RD * vs
    # vout = isd2 * Rout_open
    A_open = sp.simplify(-gm1 * gm2 * RD * Rin_open * Rout_open)

    # Feedback factor K = If / Vout with input port shorted (vs = 0), Ie = Iin - If
    # Current into M1 source = Iin + Vout/RF = Iin - (-Vout/RF) => If = -Vout/RF => K = -1/RF
    K = -1 / RF
    T = sp.simplify(K * A_open)  # Positive (> 0) confirms negative feedback!

    A_closed_6step = sp.simplify(A_open / (1 + T))
    Rin_closed_6step = sp.simplify(Rin_open / (1 + T))
    Rout_closed_6step = sp.simplify(Rout_open / (1 + T))

    # 2) Direct Exact KCL/KVL (includes feedforward y12 = 1/RF)
    # Node vs: gm1*vs + (vs - vout)/RF = iin
    # Node vg2: vg2 = gm1*RD*vs
    # Node vout: vout/RM + (vout - vs)/RF + gm2*vg2 = 0
    eq_vs = sp.Eq(gm1 * vs + (vs - vout) / RF, iin)
    eq_vout = sp.Eq(vout / RM + (vout - vs) / RF + gm2 * (gm1 * RD * vs), 0)
    sol = sp.solve([eq_vs, eq_vout], [vs, vout])

    A_closed_exact = sp.simplify(sol[vout] / iin)
    Rin_closed_exact = sp.simplify(sol[vs] / iin)

    # Exact Rout: iin = 0, apply vx at vout, measure ix into vout
    vs_t = sp.solve(eq_vs.subs({iin: 0, vout: vx}), vs)[0]
    ix_t = sp.simplify(vx / RM + (vx - vs_t) / RF + gm2 * gm1 * RD * vs_t)
    Rout_closed_exact = sp.simplify(vx / ix_t)

    # Verify algebraic identity: Exact KCL replaces (gm1*gm2*RD) -> (gm1*gm2*RD - 1/RF)
    Gm_eff = gm1 * gm2 * RD - 1 / RF
    A_open_eff = sp.simplify(-Gm_eff * Rin_open * Rout_open)
    T_eff = sp.simplify(K * A_open_eff)
    assert sp.simplify(A_closed_exact - A_open_eff / (1 + T_eff)) == 0
    assert sp.simplify(Rin_closed_exact - Rin_open / (1 + T_eff)) == 0
    assert sp.simplify(Rout_closed_exact - Rout_open / (1 + T_eff)) == 0

    lines.append("[1] Subpart (1) Open-loop parameters (6-step replica termination):")
    lines.append(f"  A_open (Vout/Iin) = {sp.factor(A_open)}")
    lines.append(f"  Rin_open          = RF||(1/gm1) = {sp.factor(Rin_open)}")
    lines.append(f"  Rout_open         = RM||RF = {sp.factor(Rout_open)}")
    lines.append("")
    lines.append("[2] Subpart (2) Feedback factor & Closed-loop parameters (6-step):")
    lines.append(f"  K (If/Vout, Ie=Iin-If) = {K}  (negative since A_open < 0 => T = K*A_open > 0, negative feedback)")
    lines.append(f"  Loop gain T = K*A_open = {sp.factor(T)}")
    lines.append(f"  A_closed    = {sp.factor(A_closed_6step)}")
    lines.append(f"  Rin_closed  = {sp.factor(Rin_closed_6step)}")
    lines.append(f"  Rout_closed (ref) = {sp.factor(Rout_closed_6step)}")
    lines.append("")
    lines.append("[3] Exact KCL/KVL comparison (feedforward y12 = 1/RF included):")
    lines.append(f"  A_closed_exact   = {sp.factor(A_closed_exact)}")
    lines.append(f"  Rin_closed_exact = {sp.factor(Rin_closed_exact)}")
    lines.append(f"  Rout_closed_exact= {sp.factor(Rout_closed_exact)}")
    lines.append("  Identity verified: Exact KCL replaces (gm1*gm2*RD) in 6-step with (gm1*gm2*RD - 1/RF).")
    lines.append("  When gm1*gm2*RD*RF >> 1 (feedforward negligible), Exact KCL reduces to 6-step.")
    lines.append("")

    # Numerical sanity check
    subs_num = {gm1: sp.Rational(2, 1000), gm2: sp.Rational(4, 1000), RD: 5000, RF: 10000, RM: 5000}
    a6 = float(A_closed_6step.subs(subs_num))
    aex = float(A_closed_exact.subs(subs_num))
    r6 = float(Rin_closed_6step.subs(subs_num))
    rex = float(Rin_closed_exact.subs(subs_num))
    lines.append("[4] Numerical sanity check (gm1=2mS, gm2=4mS, RD=5k, RF=10k, RM=5k => gm1*gm2*RD*RF = 400 >> 1):")
    lines.append(f"  A_open    = {float(A_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  Rin_open  = {float(Rin_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  Rout_open = {float(Rout_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  K         = {float(K.subs(subs_num)):.6e} S, Loop gain T = {float(T.subs(subs_num)):.6f}")
    lines.append(f"  A_closed:   6step={a6:.6f} Ohm, exact={aex:.6f} Ohm, rel_diff={abs(a6-aex)/abs(aex):.6e}")
    lines.append(f"  Rin_closed: 6step={r6:.6f} Ohm, exact={rex:.6f} Ohm, rel_diff={abs(r6-rex)/abs(rex):.6e}")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p5-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
