import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def main():
    gm, beta, RC, R1, R2 = sp.symbols("gm beta RC R1 R2", positive=True)
    rpi = beta / gm
    vin, vout, vb, vx, ix = sp.symbols("vin vout vb vx ix")

    lines = []
    lines.append("=== P2 (P12.42): Bipolar Common-Base Stage with Divider Feedback ===")
    lines.append("Circuit: NPN Q1 (CB, VA=oo, 1 << beta < oo), collector load RC, divider R1-R2 from Vout to GND, tap to base.")
    lines.append("")

    # 1) Razavi 12.7.1 Six-step (Voltage-Voltage feedback)
    RB = par(R1, R2)
    RL = par(RC, R1 + R2)

    # Open-loop with return replica RB = R1||R2 at base, sense replica R1+R2 at collector
    # ib = (vb - vin)/rpi, vb = -ib * RB => vb - vin = -vin * rpi / (rpi + RB)
    # ic = beta * ib = -beta * vin / (rpi + RB)
    Av_open = sp.simplify(beta * RL / (rpi + RB))
    Rin_open_exact = sp.simplify((rpi + RB) / (beta + 1))
    Rin_open_approx = sp.simplify((rpi + RB) / beta)  # using 1 << beta (beta+1 ~ beta)
    Rout_open = sp.simplify(RL)

    K = sp.simplify(R2 / (R1 + R2))
    T = sp.simplify(K * Av_open)

    # Closed-loop 6-step (exact beta+1 kept vs 1 << beta approx)
    Av_closed_6step = sp.simplify(Av_open / (1 + T))
    Rin_closed_6step_exact_b1 = sp.simplify(Rin_open_exact * (1 + T))
    Rin_closed_6step_approx = sp.simplify(Rin_open_approx * (1 + T))
    Rout_closed_6step = sp.simplify(Rout_open / (1 + T))

    # 2) Direct Exact KCL/KVL (including feedforward current through R1)
    # Node Vb: (vb - vout)/R1 + vb/R2 + (vb - vin)/rpi = 0
    # Node Vout: vout/RC + (vout - vb)/R1 + gm*(vb - vin) = 0
    eq_b = sp.Eq((vb - vout) / R1 + vb / R2 + (vb - vin) / rpi, 0)
    eq_out = sp.Eq(vout / RC + (vout - vb) / R1 + gm * (vb - vin), 0)
    sol = sp.solve([eq_b, eq_out], [vb, vout])
    vout_exact = sp.simplify(sol[vout])
    vb_exact = sp.simplify(sol[vb])

    Av_closed_exact = sp.simplify(vout_exact / vin)
    # Emitter input current: Iin = -(ic + ib) = -(beta + 1)*(vb - vin)/rpi
    iin_exact = sp.simplify(-(beta + 1) * (vb_exact - vin) / rpi)
    Rin_closed_exact = sp.simplify(vin / iin_exact)

    # Output impedance: Vin = 0, apply Vx at Vout, measure Ix into Vout
    eq_b_t = sp.Eq((vb - vx) / R1 + vb / R2 + vb / rpi, 0)
    vb_t = sp.solve(eq_b_t, vb)[0]
    ix_t = vx / RC + (vx - vb_t) / R1 + gm * vb_t
    Rout_closed_exact = sp.simplify(vx / ix_t)

    # Verify exact closed-loop matches the algebraic identity: beta -> beta + K
    T_exact = sp.simplify(K * (beta + K) * RL / (rpi + RB))
    Av_exact_check = sp.simplify(((beta + K) * RL / (rpi + RB)) / (1 + T_exact))
    Rin_exact_check = sp.simplify(((rpi + RB) / (beta + 1)) * (1 + T_exact))
    Rout_exact_check = sp.simplify(RL / (1 + T_exact))

    assert sp.simplify(Av_closed_exact - Av_exact_check) == 0
    assert sp.simplify(Rin_closed_exact - Rin_exact_check) == 0
    assert sp.simplify(Rout_closed_exact - Rout_exact_check) == 0

    # Clean textbook forms for 6-step (1 << beta)
    Rin_closed_clean = 1 / gm + RB / beta + RC * R2 / (RC + R1 + R2)
    Rout_closed_clean = par(RC, R1 + R2, ((R1 + R2) / R2) * (1 / gm + RB / beta))
    assert sp.simplify(Rin_closed_6step_approx - Rin_closed_clean) == 0
    assert sp.simplify(Rout_closed_6step - Rout_closed_clean) == 0

    lines.append("[1] 6-step Open-loop & Feedback Factor (rpi = beta/gm):")
    lines.append(f"  RB = R1||R2 = {RB}")
    lines.append(f"  RL = RC||(R1+R2) = {RL}")
    lines.append(f"  Av_open         = {sp.factor(Av_open)}")
    lines.append(f"  Rin_open(exact) = {sp.factor(Rin_open_exact)}")
    lines.append(f"  Rin_open(1<<b)  = 1/gm + (R1||R2)/beta = {sp.factor(Rin_open_approx)}")
    lines.append(f"  Rout_open       = {sp.factor(Rout_open)}")
    lines.append(f"  K               = {K}")
    lines.append(f"  Loop gain T     = {sp.factor(T)}")
    lines.append("")
    lines.append("[2] 6-step Closed-loop parameters:")
    lines.append(f"  Av_closed             = {sp.factor(Av_closed_6step)}")
    lines.append(f"  Rin_closed (with b+1) = {sp.factor(Rin_closed_6step_exact_b1)}")
    lines.append(f"  Rin_closed (1<<beta)  = 1/gm + (R1||R2)/beta + RC*R2/(RC+R1+R2) = {sp.simplify(Rin_closed_6step_approx)}")
    lines.append(f"  Rout_closed           = RC||(R1+R2)||[((R1+R2)/R2)*(1/gm + (R1||R2)/beta)] = {sp.factor(Rout_closed_6step)}")
    lines.append("")
    lines.append("[3] Exact KCL/KVL comparison (feedforward K*ib included):")
    lines.append(f"  Av_closed_exact   = {sp.factor(Av_closed_exact)}")
    lines.append(f"  Rin_closed_exact  = {sp.factor(Rin_closed_exact)}")
    lines.append(f"  Rout_closed_exact = {sp.factor(Rout_closed_exact)}")
    lines.append("  Identity verified: Exact KCL replaces beta -> (beta + K) in gain/Rout and uses (beta + 1) in Rin.")
    lines.append("  Under 1 << beta, beta + K ~ beta and beta + 1 ~ beta, so Exact KCL converges to 6-step solution.")
    lines.append("")

    # Check beta -> oo keeping gm fixed (ideal no base current limit -> reduces to P1!)
    Av_b_inf = sp.limit(Av_closed_exact, beta, sp.oo)
    Rin_b_inf = sp.limit(Rin_closed_exact, beta, sp.oo)
    Rout_b_inf = sp.limit(Rout_closed_exact, beta, sp.oo)
    lines.append("[4] Asymptotic check (beta -> oo with gm fixed, recovers MOSFET P1):")
    lines.append(f"  Av_closed(beta->oo)   = {sp.factor(Av_b_inf)}")
    lines.append(f"  Rin_closed(beta->oo)  = {sp.factor(Rin_b_inf)}")
    lines.append(f"  Rout_closed(beta->oo) = {sp.factor(Rout_b_inf)}")
    lines.append("")

    # Numerical comparison between 6-step (with 1<<beta) and Exact KCL
    subs_num = {gm: sp.Rational(1, 25), beta: 100, RC: 2000, R1: 3000, R2: 1000}
    av_6 = float(Av_closed_6step.subs(subs_num))
    av_ex = float(Av_closed_exact.subs(subs_num))
    rin_6 = float(Rin_closed_6step_approx.subs(subs_num))
    rin_6_b1 = float(Rin_closed_6step_exact_b1.subs(subs_num))
    rin_ex = float(Rin_closed_exact.subs(subs_num))
    rout_6 = float(Rout_closed_6step.subs(subs_num))
    rout_ex = float(Rout_closed_exact.subs(subs_num))
    lines.append("[5] Numerical sanity check (gm=40mS, rpi=2.5k, beta=100, RC=2k, R1=3k, R2=1k):")
    lines.append(f"  Av_closed:   6step={av_6:.6f}, exact={av_ex:.6f}, rel_err={abs(av_6-av_ex)/abs(av_ex):.6e}")
    lines.append(f"  Rin_closed:  6step(1<<b)={rin_6:.6f}, 6step(b+1)={rin_6_b1:.6f}, exact={rin_ex:.6f}, rel_err(1<<b)={abs(rin_6-rin_ex)/abs(rin_ex):.6e}")
    lines.append(f"  Rout_closed: 6step={rout_6:.6f}, exact={rout_ex:.6f}, rel_err={abs(rout_6-rout_ex)/abs(rout_ex):.6e}")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p2-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
