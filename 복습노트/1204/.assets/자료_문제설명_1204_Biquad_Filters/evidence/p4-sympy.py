from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R1, R2, R3, R4, R5, R6, C1, C2 = sp.symbols(
        'R1 R2 R3 R4 R5 R6 C1 C2', positive=True
    )
    Vin, Vx, Vy, Vout, Vp, Vm = sp.symbols('Vin Vx Vy Vout Vp Vm')

    # Direct analysis of Fig 15.36(b) with R5 removed (open circuit)
    # No current enters ideal op-amp + terminal, so V+ = Vin regardless of R4
    eq_vp_open = sp.Eq(Vp, Vin)
    eq_vm = sp.Eq((Vm - Vy) / R3 + (Vm - Vout) / R6, 0)
    eq_vshort = sp.Eq(Vp, Vm)
    eq_int1 = sp.Eq((0 - Vout) / R1 + s * C1 * (0 - Vx), 0)
    eq_int2 = sp.Eq((0 - Vx) / R2 + s * C2 * (0 - Vy), 0)

    sol_open = sp.solve([eq_vp_open, eq_vm, eq_vshort, eq_int1, eq_int2], [Vp, Vm, Vout, Vx, Vy])
    H_hp_open = sp.simplify(sol_open[Vout] / Vin)

    # Cross-check by taking limit R5 -> oo of the complete KHN HP transfer function
    eq_vp_full = sp.Eq((Vp - Vin) / R4 + (Vp - Vx) / R5, 0)
    sol_full = sp.solve([eq_vp_full, eq_vm, eq_vshort, eq_int1, eq_int2], [Vp, Vm, Vout, Vx, Vy])
    H_hp_full = sp.simplify(sol_full[Vout] / Vin)
    H_hp_limit = sp.simplify(sp.limit(H_hp_full, R5, sp.oo))
    assert sp.simplify(H_hp_open - H_hp_limit) == 0

    # Put into standard form: alpha * s^2 / (s^2 + (wn/Q)*s + wn^2)
    num, den = sp.fraction(sp.together(H_hp_open))
    lead = sp.Poly(sp.expand(den), s).LC()
    num_monic = sp.simplify(num / lead)
    den_monic = sp.collect(sp.expand(den / lead), s)

    alpha = sp.simplify(num_monic.coeff(s, 2))
    s1_coeff = sp.simplify(den_monic.coeff(s, 1))  # wn / Q
    wn_sq = sp.simplify(den_monic.coeff(s, 0))
    wn = sp.sqrt(wn_sq)
    poles = sp.solve(den_monic, s)

    lines = [
        "=== P4: KHN High-Pass Filter with Feedback Resistor R5 Omitted (P15.29) ===",
        f"Direct open-R5 Vout/Vin (monic denom) = ({num_monic}) / ({den_monic})",
        f"Limit R5->oo from full KHN diff      = {sp.simplify(H_hp_open - H_hp_limit)}",
        f"alpha (numerator coeff of s^2)       = {alpha}",
        f"wn^2                                 = {wn_sq}",
        f"wn                                   = {wn}",
        f"s^1 coeff (wn/Q)                     = {s1_coeff}",
        "Q                                    = oo (1/Q = 0, zero damping; lossless oscillator)",
        f"Poles                                = {poles} = +/- j*wn",
        f"Limit s->oo (high-freq gain)         = {sp.limit(H_hp_open, s, sp.oo)}",
        f"Limit s->0                           = {sp.limit(H_hp_open, s, 0)}",
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p4-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
