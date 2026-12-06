import os
import sympy as sp


def par(*args):
    inv_sum = sum(1 / a for a in args)
    return sp.simplify(1 / inv_sum)


def main():
    gmN, gmP, rON, rOP, R1, R2 = sp.symbols("gmN gmP rON rOP R1 R2", positive=True)
    vin, vout, vs, va, vx, ix = sp.symbols("vin vout vs va vx ix")

    lines = []
    lines.append("=== P3 (E12.27): Differential Pair with Active Load and Divider Feedback ===")
    lines.append("Circuit: 5-TR OTA (NMOS pair M1, M2 with gmN, rON; PMOS mirror M3, M4 with rOP; ideal tail ISS) + R1-R2 divider.")
    lines.append("")

    # 1) Full 5-TR OTA small-signal KCL verification (verify Gm = gmN and Rout_amp = rON||rOP in high gm*rO limit)
    # M1: gate=vin, source=vs, drain=va
    # M2: gate=vf,  source=vs, drain=vout
    # M3: diode-connected PMOS: gate=drain=va, source=0 => current into va from M3 is va*(gmP + 1/rOP)
    # M4: PMOS mirror: gate=va, source=0, drain=vout => current leaving vout into M4 is gmP*va + vout/rOP
    vf = sp.symbols("vf")
    id1 = gmN * (vin - vs) + (va - vs) / rON
    id2 = gmN * (vf - vs) + (vout - vs) / rON
    # Node vs: id1 + id2 = 0 (ideal tail ISS)
    eq_vs = sp.Eq(id1 + id2, 0)
    # Node va: id1 + va*(gmP + 1/rOP) = 0
    eq_va = sp.Eq(id1 + va * (gmP + 1 / rOP), 0)
    # Test open-loop Rout_amp: vin = 0, vf = 0, apply vx at vout, measure ix into vout
    eq_vs_ro = eq_vs.subs({vin: 0, vf: 0, vout: vx})
    eq_va_ro = eq_va.subs({vin: 0, vf: 0, vout: vx})
    sol_ro = sp.solve([eq_vs_ro, eq_va_ro], [vs, va])
    id2_ro = id2.subs({vin: 0, vf: 0, vout: vx, vs: sol_ro[vs], va: sol_ro[va]})
    ix_amp = sp.simplify(id2_ro + gmP * sol_ro[va] + vx / rOP)
    Rout_amp_5tr = sp.simplify(vx / ix_amp)

    # Take intrinsic gain scale k -> oo (gmN = k/rON, gmP = k/rOP) to verify limit of Rout_amp_5tr
    k = sp.symbols("k", positive=True)
    Rout_amp_limit = sp.limit(Rout_amp_5tr.subs({gmN: k / rON, gmP: k / rOP}), k, sp.oo)
    assert sp.simplify(Rout_amp_limit - par(rON, rOP)) == 0

    # Also verify exact closed-loop with 5-TR OTA in k->oo limit vs 6-step macro model
    vf_closed = R2 / (R1 + R2) * vout
    eq_vs_cl = eq_vs.subs(vf, vf_closed)
    eq_va_cl = eq_va.subs(vf, vf_closed)
    eq_out_cl = sp.Eq(
        id2.subs(vf, vf_closed) + gmP * va + vout / rOP + vout / (R1 + R2),
        0,
    )
    sol_cl_5tr = sp.solve([eq_vs_cl, eq_va_cl, eq_out_cl], [vs, va, vout])
    Av_cl_5tr = sp.simplify(sol_cl_5tr[vout] / vin)

    # 2) Razavi 12.7.1 Six-step solution using OTA model (Gm = gmN, Rout_amp = rON||rOP, Rin_amp = oo)
    Rp = par(rON, rOP)
    RL_open = par(Rp, R1 + R2)
    Av_open = sp.simplify(gmN * RL_open)
    Rin_open = sp.oo
    Rout_open = sp.simplify(RL_open)

    K = sp.simplify(R2 / (R1 + R2))
    T = sp.simplify(K * Av_open)

    Av_closed_6step = sp.simplify(Av_open / (1 + T))
    Rin_closed_6step = sp.oo
    Rout_closed_6step = sp.simplify(Rout_open / (1 + T))

    # 3) Direct Exact KCL on OTA macro-model (gmN*(vin - vf) - vout/Rp - vout/(R1+R2) = 0)
    eq_macro = sp.Eq(gmN * (vin - R2 / (R1 + R2) * vout), vout / Rp + vout / (R1 + R2))
    Av_closed_macro = sp.simplify(sp.solve(eq_macro, vout)[0] / vin)
    ix_macro = vx / Rp + vx / (R1 + R2) + gmN * (R2 / (R1 + R2) * vx)
    Rout_closed_macro = sp.simplify(vx / ix_macro)

    assert sp.simplify(Av_closed_6step - Av_closed_macro) == 0
    assert sp.simplify(Rout_closed_6step - Rout_closed_macro) == 0

    # Check 5-TR full KCL closed-loop limit when gmP*rOP -> oo (gmP -> oo, finite gmN)
    Av_cl_5tr_high_gmP = sp.limit(Av_cl_5tr, gmP, sp.oo)
    # Note: in exact 5-TR with finite gmN*rON, tail common-mode conductance has minor 1/(gmN*rON) correction;
    # when gmN*rON >> 1, it converges to Av_closed_6step. Check ratio -> 1 as s -> oo with gmN -> s*gmN? No, scale rON, rOP, R1, R2 -> s*(rON, rOP, R1, R2) keeping gmN fixed!
    s = sp.symbols("s", positive=True)
    ratio_5tr_vs_6step = sp.limit(
        (Av_cl_5tr.subs({rON: s * rON, rOP: s * rOP, R1: s * R1, R2: s * R2}))
        / (Av_closed_6step.subs({rON: s * rON, rOP: s * rOP, R1: s * R1, R2: s * R2})),
        s,
        sp.oo,
    )
    # Wait: if all resistances scale by s, gmN*R scales by s -> closed-loop Av goes to 1/K in both!
    # Check instead: open-loop 5-TR gain vs gmN*(rON||rOP) when gmP = k/rOP, gmN = k/rON:
    Av_5tr_ol = sp.simplify(
        sp.solve([eq_vs.subs(vf, 0), eq_va.subs(vf, 0), sp.Eq(id2.subs(vf, 0) + gmP * va + vout / rOP, 0)], [vs, va, vout])[vout] / vin
    )
    Av_5tr_ol_norm = sp.limit((Av_5tr_ol / (gmN * Rp)).subs({gmN: k / rON, gmP: k / rOP}), k, sp.oo)
    assert sp.simplify(Av_5tr_ol_norm - 1) == 0

    lines.append("[1] Verification of 5-TR OTA small-signal equivalent (high intrinsic gain limit):")
    lines.append(f"  Exact 5-TR Rout_amp(k->oo) = {Rout_amp_limit} == rON||rOP (verified)")
    lines.append(f"  Exact 5-TR Av_ol / [gmN*(rON||rOP)] (k->oo) = {Av_5tr_ol_norm} (verified)")
    lines.append("")
    lines.append("[2] Open-loop parameters (6-step replica termination):")
    lines.append(f"  Av_open   = gmN * (rON||rOP||(R1+R2)) = {sp.factor(Av_open)}")
    lines.append(f"  Rin_open  = {Rin_open}")
    lines.append(f"  Rout_open = rON||rOP||(R1+R2) = {sp.factor(Rout_open)}")
    lines.append(f"  K         = {K}")
    lines.append(f"  Loop gain T = K * Av_open = {sp.factor(T)}")
    lines.append("")
    lines.append("[3] Closed-loop parameters (6-step == Exact macro-model KCL):")
    lines.append(f"  Av_closed   = {sp.factor(Av_closed_6step)}")
    lines.append(f"  Rin_closed  = {Rin_closed_6step}")
    lines.append(f"  Rout_closed = rON||rOP||(R1+R2)||((R1+R2)/(gmN*R2)) = {sp.factor(Rout_closed_6step)}")
    lines.append("  diff(6step - macro_KCL) = 0 for Av and Rout (verified)")
    lines.append("")

    # Numerical sanity check
    subs_num = {gmN: sp.Rational(2, 1000), gmP: sp.Rational(2, 1000), rON: 50000, rOP: 50000, R1: 30000, R2: 10000}
    lines.append("[4] Numerical sanity check (gmN=gmP=2mS, rON=rOP=50k, R1=30k, R2=10k):")
    lines.append(f"  Av_open         = {float(Av_open.subs(subs_num)):.6f} V/V")
    lines.append(f"  Av_closed(6step)= {float(Av_closed_6step.subs(subs_num)):.6f} V/V")
    lines.append(f"  Av_closed(5TR)  = {float(Av_cl_5tr.subs(subs_num)):.6f} V/V (rel_diff={abs(float(Av_closed_6step.subs(subs_num))-float(Av_cl_5tr.subs(subs_num)))/float(Av_cl_5tr.subs(subs_num)):.6e})")
    lines.append(f"  Rout_open       = {float(Rout_open.subs(subs_num)):.6f} Ohm")
    lines.append(f"  Rout_closed     = {float(Rout_closed_6step.subs(subs_num)):.6f} Ohm")

    out_text = "\n".join(lines) + "\n"
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p3-result.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_text)
    print(out_text)


if __name__ == "__main__":
    main()
