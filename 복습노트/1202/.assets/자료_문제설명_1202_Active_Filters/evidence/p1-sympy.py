import sympy as sp


def main() -> None:
    omega, omega_n, Q, beta = sp.symbols("omega omega_n Q beta", positive=True, real=True)
    s = sp.I * omega

    H = beta * s / (s**2 + (omega_n / Q) * s + omega_n**2)
    mag_sq = sp.simplify(sp.re(H) ** 2 + sp.im(H) ** 2)
    print(f"H(j*omega) = {H}")
    print(f"|H(j*omega)|^2 = {sp.factor(mag_sq)}")

    # Find peak frequency for omega > 0
    d_mag_sq = sp.factor(sp.diff(mag_sq, omega))
    print(f"d|H|^2/d(omega) = {d_mag_sq}")
    crit_points = sp.solve(sp.Eq(d_mag_sq, 0), omega)
    print(f"Positive critical points: {crit_points}")

    H_max_sq = sp.simplify(mag_sq.subs(omega, omega_n))
    H_max = sp.sqrt(H_max_sq)
    print(f"|H(j*omega_n)|^2 = {H_max_sq}, |H(j*omega_n)| = {H_max}")

    # Solve -3 dB (half-power) condition: |H(j*omega)|^2 = 1/2 * |H(j*omega_n)|^2
    hp_eq = sp.Eq(mag_sq, H_max_sq / 2)
    roots = sp.solve(hp_eq, omega)

    # Filter strictly positive real roots (sp.solve can return sign-ambiguous radical branches)
    pos_roots = []
    for r in roots:
        val_num = complex(r.subs({omega_n: 100.0, Q: 2.0}).evalf())
        if abs(val_num.imag) < 1e-12 and val_num.real > 0:
            pos_roots.append(sp.simplify(r))
    pos_roots.sort(key=lambda expr: float(expr.subs({omega_n: 100.0, Q: 2.0}).evalf()))
    print(f"Half-power positive roots (omega_1 < omega_2): {pos_roots}")
    assert len(pos_roots) == 2, f"Expected 2 positive roots, got {len(pos_roots)}"

    omega_1, omega_2 = pos_roots[0], pos_roots[1]
    bw_rad = sp.simplify(omega_2 - omega_1)
    geom_mean_sq = sp.simplify(sp.expand(omega_1 * omega_2))
    print(f"omega_1 = {omega_1}")
    print(f"omega_2 = {omega_2}")
    print(f"omega_1 * omega_2 = {geom_mean_sq}")
    print(f"BW_3dB (rad/s) = omega_2 - omega_1 = {bw_rad}")
    print(f"BW_3dB (Hz) = f_n / Q = omega_n / (2*pi*Q)")

    assert sp.simplify(bw_rad - omega_n / Q) == 0, "Bandwidth mismatch!"
    assert sp.simplify(geom_mean_sq - omega_n**2) == 0, "Geometric mean mismatch!"

    # Numerical sanity check across low and high Q values
    print("\nNumerical checks:")
    for q_val in [0.5, 1.0, 5.0, 10.0]:
        wn_val = 1000.0
        subs_map = {omega_n: wn_val, Q: q_val, beta: 10.0}
        w1_n = float(omega_1.subs(subs_map).evalf())
        w2_n = float(omega_2.subs(subs_map).evalf())
        hmax_n = float(H_max.subs(subs_map).evalf())
        r1 = float(sp.sqrt(mag_sq.subs({**subs_map, omega: w1_n})).evalf()) / hmax_n
        r2 = float(sp.sqrt(mag_sq.subs({**subs_map, omega: w2_n})).evalf()) / hmax_n
        bw_n = w2_n - w1_n
        assert abs(bw_n - wn_val / q_val) < 1e-10
        assert abs(r1 - 1 / 2**0.5) < 1e-12
        assert abs(r2 - 1 / 2**0.5) < 1e-12
        print(
            f"  Q={q_val}: w1={w1_n:.6f}, w2={w2_n:.6f}, BW={bw_n:.6f} (expected {wn_val/q_val:.6f}), "
            f"|H(w1)|/Hmax={r1:.12f}, |H(w2)|/Hmax={r2:.12f}"
        )


if __name__ == "__main__":
    main()
