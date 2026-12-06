import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def main():
    gm1, RD, R1, R2 = sp.symbols("gm1 RD R1 R2", positive=True)
    vin, vout, vg, vx, ix = sp.symbols("vin vout vg vx ix")

    lines = []
    lines.append("=== P1 (E12.26): Divider-Feedback Common-Gate Stage ===")
    lines.append("Circuit: NMOS M1 (CG, lambda=0), load RD, voltage divider R1-R2 from Vout to GND, tap to M1 gate.")
    lines.append("Note: Condition 'R1+R2 not sufficiently small' is textbook typo for 'not sufficiently large' (loading considered).")
    lines.append("")

    # 1) Razavi 12.7.1 Six-step (Voltage-Voltage feedback, Fig 12.53(a) & 12.54(a))
    # Sense replica (at Vout): output port open -> load R1 + R2 at Vout
    # Return replica (at gate): input port shorted -> R1 || R2 at gate to GND (ig=0 so vg=0)
    RL_open = par(RD, R1 + R2)
    Av_open = sp.simplify(gm1 * RL_open)
    Rin_open = sp.simplify(1 / gm1)
    Rout_open = sp.simplify(RL_open)

    # Feedback factor K = V2 / V1 with output port open
    K = sp.simplify(R2 / (R1 + R2))

    # Closed-loop via 6-step formulas (negative feedback: Vgs1 = K*Vout - Vin = -(Vin - K*Vout))
    loop_gain = sp.simplify(K * Av_open)
    Av_closed_6step = sp.simplify(Av_open / (1 + loop_gain))
    Rin_closed_6step = sp.simplify(Rin_open * (1 + loop_gain))
    Rout_closed_6step = sp.simplify(Rout_open / (1 + loop_gain))

    # 2) Direct Exact KCL/KVL verification
    # Gate current = 0 => vg = R2/(R1+R2) * vout
    vg_expr = R2 / (R1 + R2) * vout
    id1 = gm1 * (vg_expr - vin)  # drain-to-source current
    # KCL at Vout: vout/RD + vout/(R1+R2) + id1 = 0
    kcl_out = sp.Eq(vout / RD + vout / (R1 + R2) + id1, 0)
    vout_sol = sp.solve(kcl_out, vout)[0]
    Av_closed_exact = sp.simplify(vout_sol / vin)

    # Input current Iin enters source = -id1
    iin_expr = sp.simplify(-id1.subs(vout, vout_sol))
    Rin_closed_exact = sp.simplify(vin / iin_expr)

    # Output impedance: Vin = 0, apply Vx at Vout, measure Ix into Vout
    vg_test = R2 / (R1 + R2) * vx
    id1_test = gm1 * (vg_test - 0)
    ix_expr = vx / RD + vx / (R1 + R2) + id1_test
    Rout_closed_exact = sp.simplify(vx / ix_expr)

    diff_Av = sp.simplify(Av_closed_6step - Av_closed_exact)
    diff_Rin = sp.simplify(Rin_closed_6step - Rin_closed_exact)
    diff_Rout = sp.simplify(Rout_closed_6step - Rout_closed_exact)

    lines.append("[1] Open-loop parameters (6-step replica termination):")
    lines.append(f"  Av_open   = {sp.factor(Av_open)}")
    lines.append(f"  Rin_open  = {Rin_open}")
    lines.append(f"  Rout_open = {sp.factor(Rout_open)}")
    lines.append(f"  K         = {K}")
    lines.append(f"  Loop gain (K * Av_open) = {sp.factor(loop_gain)}")
    lines.append("")
    lines.append("[2] Closed-loop parameters (6-step):")
    lines.append(f"  Av_closed   = {sp.factor(Av_closed_6step)}")
    lines.append(f"  Rin_closed  = {sp.simplify(Rin_closed_6step)}")
    lines.append(f"  Rout_closed = {sp.factor(Rout_closed_6step)}")
    lines.append("")
    lines.append("[3] Direct Exact KCL cross-check:")
    lines.append(f"  Av_closed_exact   = {sp.factor(Av_closed_exact)}")
    lines.append(f"  Rin_closed_exact  = {sp.simplify(Rin_closed_exact)}")
    lines.append(f"  Rout_closed_exact = {sp.factor(Rout_closed_exact)}")
    lines.append(f"  diff(Av)   = {diff_Av}")
    lines.append(f"  diff(Rin)  = {diff_Rin}")
    lines.append(f"  diff(Rout) = {diff_Rout}")
    assert diff_Av == 0 and diff_Rin == 0 and diff_Rout == 0

    # 3) Limit check: R1+R2 -> infinity (ideal divider with no loading)
    scale = sp.symbols("s", positive=True)
    Av_nol = sp.limit(Av_closed_6step.subs({R1: scale * R1, R2: scale * R2}), scale, sp.oo)
    Rin_nol = sp.limit(Rin_closed_6step.subs({R1: scale * R1, R2: scale * R2}), scale, sp.oo)
    Rout_nol = sp.limit(Rout_closed_6step.subs({R1: scale * R1, R2: scale * R2}), scale, sp.oo)
    lines.append("")
    lines.append("[4] Asymptotic check (R1, R2 -> oo keeping K=R2/(R1+R2) fixed):")
    lines.append(f"  Av_closed(no load)   = {sp.simplify(Av_nol)}")
    lines.append(f"  Rin_closed(no load)  = {sp.simplify(Rin_nol)}")
    lines.append(f"  Rout_closed(no load) = {sp.simplify(Rout_nol)}")

    # 4) Numerical sanity check
    subs_num = {gm1: sp.Rational(2, 1000), RD: 5000, R1: 3000, R2: 1000}
    lines.append("")
    lines.append("[5] Numerical sanity check (gm1=2mS, RD=5k, R1=3k, R2=1k):")
    lines.append(f"  Av_open     = {float(Av_open.subs(subs_num)):.6f} V/V")
    lines.append(f"  K           = {float(K.subs(subs_num)):.6f} V/V")
    lines.append(f"  Av_closed   = {float(Av_closed_6step.subs(subs_num)):.6f} V/V")
    lines.append(f"  Rin_closed  = {float(Rin_closed_6step.subs(subs_num)):.6f} Ohm")
    lines.append(f"  Rout_closed = {float(Rout_closed_6step.subs(subs_num)):.6f} Ohm")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p1-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
