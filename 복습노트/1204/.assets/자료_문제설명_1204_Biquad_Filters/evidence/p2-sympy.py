from pathlib import Path
import sympy as sp


def main():
    s = sp.Symbol('s')
    R, C = sp.symbols('R C', positive=True)
    R1, R2, R3, R4, C1, C2 = sp.symbols('R1 R2 R3 R4 C1 C2', positive=True)
    K = sp.Symbol('K', real=True)
    Vin, Vx, Vy, Vm, Vout = sp.symbols('Vin Vx Vy Vm Vout')

    # Verify eq (15.66) independently from Fig. 15.34 KCL
    eqs = [
        sp.Eq(Vm, Vx),
        sp.Eq(Vm / R4 + (Vm - Vout) / R3, 0),
        sp.Eq((Vx - Vy) / R2 + s * C2 * Vx, 0),
        sp.Eq((Vy - Vin) / R1 + (Vy - Vx) / R2 + s * C1 * (Vy - Vout), 0),
    ]
    sol = sp.solve(eqs, [Vx, Vy, Vm, Vout])
    H_kcl = sp.simplify(sol[Vout] / Vin)
    H_15_66 = (1 + R3 / R4) / (
        R1 * R2 * C1 * C2 * s**2
        + ((R1 + R2) * C2 - (R3 / R4) * R1 * C1) * s
        + 1
    )
    diff_15_66 = sp.simplify(H_kcl - H_15_66)

    # Apply R1=R2=R, C1=C2=C, K=1+R3/R4
    H_eq = K / (R**2 * C**2 * s**2 + (3 - K) * R * C * s + 1)
    H_eq_check = sp.simplify(
        H_15_66.subs({R1: R, R2: R, C1: C, C2: C, R3: (K - 1) * R4}) - H_eq
    )

    den = sp.Poly(R**2 * C**2 * s**2 + (3 - K) * R * C * s + 1, s)
    # Using u = R*C*s: u^2 + (3 - K)*u + 1 = 0
    u = sp.Symbol('u')
    char_u = u**2 + (3 - K) * u + 1
    disc_u = sp.factor(sp.discriminant(char_u, u))
    roots_u = sp.solve(char_u, u)

    wn = 1 / (R * C)
    Q = 1 / (3 - K)

    # Evaluate numerical samples for R=1, C=1 across all K regimes (K = 1 + R3/R4 >= 1)
    sample_lines = []
    for k_val in [1, sp.Rational(3, 2), 2, 3, 4, 5, 6]:
        p_roots = sp.solve(char_u.subs(K, k_val), u)
        q_val = Q.subs(K, k_val)
        disc_val = disc_u.subs(K, k_val)
        sample_lines.append(
            f"  K={str(k_val):>3}: disc={str(disc_val):>6}, Q={str(q_val):>4}, normalized poles RCs={p_roots}"
        )

    lines = [
        "=== P2: Equal-Component Sallen-Key Complex Poles & Oscillation Boundary (E15.17) ===",
        f"Verify Fig 15.34 KCL matches Eq.(15.66) diff = {diff_15_66}",
        f"Substitute R1=R2=R, C1=C2=C check diff        = {H_eq_check}",
        f"Denominator D(s)                              = {den.as_expr()}",
        f"Normalized char eq (u = R*C*s)                = {char_u} = 0",
        f"Discriminant wrt u: Delta                     = {disc_u}",
        f"Normalized poles R*C*s                        = {roots_u}",
        f"wn                                            = {wn}",
        f"Q                                             = {Q}",
        "Regimes for physical passive resistors (R3 >= 0, R4 > 0 => K = 1 + R3/R4 >= 1):",
        "  - K = 1 (R3 = 0)        : Delta = 0, Q = 1/2, double real pole s = -1/(RC) (NOT complex).",
        "  - 1 < K < 3 (0 < R3/R4 < 2): Delta < 0 and (3-K) > 0, Q > 1/2 -> STABLE LHP complex conjugate poles.",
        "  - K = 3 (R3/R4 = 2)     : 3-K = 0, Q -> oo -> purely imaginary poles s = +-j/(RC) (oscillation boundary).",
        "  - 3 < K < 5 (2 < R3/R4 < 4): Delta < 0 and (3-K) < 0 -> UNSTABLE RHP complex conjugate poles.",
        "  - K >= 5 (R3/R4 >= 4)   : Delta >= 0 and (3-K) < 0 -> UNSTABLE positive real poles.",
        "  Summary: Complex poles exist iff 1 < K < 5; STABLE complex poles exist iff 1 < K < 3 (0 < R3/R4 < 2).",
        "Sample numerical poles (R=1, C=1):",
        *sample_lines,
    ]
    out_text = "\n".join(lines) + "\n"
    Path(__file__).with_name("p2-result.txt").write_text(out_text, encoding="utf-8")
    print(out_text, end="")


if __name__ == "__main__":
    main()
