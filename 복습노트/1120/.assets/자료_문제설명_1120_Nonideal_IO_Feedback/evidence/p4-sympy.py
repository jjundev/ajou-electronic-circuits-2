import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def main():
    gm1, gm2, RD1, RD2, R1, R2 = sp.symbols("gm1 gm2 RD1 RD2 R1 R2", positive=True)
    vin, vout, vs, vd1, vx = sp.symbols("vin vout vs vd1 vx")

    lines = []
    lines.append("=== P4 (E12.28): Two-Stage CS Amplifier with Source Feedback ===")
    lines.append("Circuit: M1 (CS with source feedback, RD1), M2 (CS, RD2), divider R1-R2 from Vout to GND, tap to M1 source (lambda=0).")
    lines.append("")

    # 1) Razavi 12.7.1 Six-step (Voltage-Voltage feedback)
    RS_ret = par(R1, R2)
    RL_sense = par(RD2, R1 + R2)

    Av1_open = -gm1 * RD1 / (1 + gm1 * RS_ret)
    Av2_open = -gm2 * RL_sense
    Av_open = sp.simplify(Av1_open * Av2_open)
    Rin_open = sp.oo
    Rout_open = sp.simplify(RL_sense)

    K = sp.simplify(R2 / (R1 + R2))
    T = sp.simplify(K * Av_open)

    Av_closed_6step = sp.simplify(Av_open / (1 + T))
    Rin_closed_6step = sp.oo
    Rout_closed_6step = sp.simplify(Rout_open / (1 + T))

    # 2) Direct Exact KCL/KVL (includes feedforward path through M1 source -> R1 -> Vout)
    id1 = gm1 * (vin - vs)
    eq_vs = sp.Eq(id1 + (vout - vs) / R1 - vs / R2, 0)
    eq_vd1 = sp.Eq(vd1 + id1 * RD1, 0)
    eq_vout = sp.Eq(vout / RD2 + (vout - vs) / R1 + gm2 * vd1, 0)
    sol = sp.solve([eq_vs, eq_vd1, eq_vout], [vs, vd1, vout])
    Av_closed_exact = sp.simplify(sol[vout] / vin)

    # Exact Rout: vin = 0, apply vx at vout, measure ix into vout
    id1_t = gm1 * (0 - vs)
    eq_vs_t = sp.Eq(id1_t + (vx - vs) / R1 - vs / R2, 0)
    eq_vd1_t = sp.Eq(vd1 + id1_t * RD1, 0)
    sol_t = sp.solve([eq_vs_t, eq_vd1_t], [vs, vd1])
    ix_t = sp.simplify(vx / RD2 + (vx - sol_t[vs]) / R1 + gm2 * sol_t[vd1])
    Rout_closed_exact = sp.simplify(vx / ix_t)

    # Verify algebraic identity: Exact KCL replaces (gm2*RD1) -> (gm2*RD1 + K)
    Av_open_eff = sp.simplify(gm1 * (gm2 * RD1 + K) * RL_sense / (1 + gm1 * RS_ret))
    T_eff = sp.simplify(K * Av_open_eff)
    assert sp.simplify(Av_closed_exact - Av_open_eff / (1 + T_eff)) == 0
    assert sp.simplify(Rout_closed_exact - RL_sense / (1 + T_eff)) == 0

    lines.append("[1] 6-step Open-loop & Feedback Factor:")
    lines.append(f"  RS_return = R1||R2 = {RS_ret}")
    lines.append(f"  RL_sense  = RD2||(R1+R2) = {RL_sense}")
    lines.append(f"  Av_open   = {sp.factor(Av_open)}")
    lines.append(f"  Rin_open  = {Rin_open}")
    lines.append(f"  Rout_open = {sp.factor(Rout_open)}")
    lines.append(f"  K         = {K}")
    lines.append(f"  Loop gain T = {sp.factor(T)}")
    lines.append("")
    lines.append("[2] 6-step Closed-loop parameters:")
    lines.append(f"  Av_closed   = {sp.factor(Av_closed_6step)}")
    lines.append(f"  Rin_closed  = {Rin_closed_6step}")
    lines.append(f"  Rout_closed = {sp.factor(Rout_closed_6step)}")
    lines.append("")
    lines.append("[3] Exact KCL/KVL comparison (feedforward through R1):")
    lines.append(f"  Av_closed_exact   = {sp.factor(Av_closed_exact)}")
    lines.append(f"  Rout_closed_exact = {sp.factor(Rout_closed_exact)}")
    lines.append("  Identity verified: Exact KCL replaces (gm2*RD1) in 6-step with (gm2*RD1 + K).")
    lines.append("  When gm2*RD1 >> K (with K < 1), Exact KCL reduces to the 6-step solution.")
    lines.append("")

    # Numerical comparison
    subs_num = {gm1: sp.Rational(2, 1000), gm2: sp.Rational(4, 1000), RD1: 5000, RD2: 5000, R1: 3000, R2: 1000}
    av_6 = float(Av_closed_6step.subs(subs_num))
    av_ex = float(Av_closed_exact.subs(subs_num))
    ro_6 = float(Rout_closed_6step.subs(subs_num))
    ro_ex = float(Rout_closed_exact.subs(subs_num))
    lines.append("[4] Numerical sanity check (gm1=2mS, gm2=4mS, RD1=RD2=5k, R1=3k, R2=1k):")
    lines.append(f"  Av_open     = {float(Av_open.subs(subs_num)):.6f} V/V")
    lines.append(f"  Av_closed:   6step={av_6:.6f}, exact={av_ex:.6f}, rel_diff={abs(av_6-av_ex)/abs(av_ex):.6e}")
    lines.append(f"  Rout_closed: 6step={ro_6:.6f}, exact={ro_ex:.6f}, rel_diff={abs(ro_6-ro_ex)/abs(ro_ex):.6e}")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p4-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
