import sympy as sp

def main():
    s = sp.symbols('s')
    wn = sp.symbols('omega_n', positive=True)
    Q = sp.symbols('Q', real=True, nonzero=True)
    Q_pos = sp.symbols('Q_pos', positive=True)
    alpha, beta, gamma = sp.symbols('alpha beta gamma')

    # Eq. (15.23) Biquad transfer function
    D = s**2 + (wn / Q) * s + wn**2
    H = (alpha * s**2 + beta * s + gamma) / D

    # Poles
    poles = sp.solve(sp.Eq(D, 0), s)
    assert len(poles) == 2

    # Discriminant of D(s) = 0
    disc = sp.factor((wn / Q)**2 - 4 * wn**2)
    Q_solutions_all = sp.solve(sp.Eq(disc, 0), Q)
    Q_solutions_pos = sp.solve(sp.Eq(disc.subs(Q, Q_pos), 0), Q_pos)

    assert set(Q_solutions_all) == {sp.Rational(1, 2), sp.Rational(-1, 2)}
    assert Q_solutions_pos == [sp.Rational(1, 2)]

    # Substitute Q = 1/2
    Q_match = sp.Rational(1, 2)
    D_matched = sp.factor(D.subs(Q, Q_match))
    poles_matched = sp.solve(sp.Eq(D_matched, 0), s)
    assert D_matched == (s + wn)**2
    assert poles_matched == [-wn]

    # Check pole product and pole magnitude for complex conjugate regime Q > 1/2
    p1, p2 = poles[0], poles[1]
    assert sp.simplify(p1 * p2 - wn**2) == 0

    # Check specific regimes: Q=0.25 (overdamped), Q=0.5 (critically damped), Q=2.0 (underdamped)
    print("=== P4 (P15.10 / Biquad Eq. 15.23 Coincident Poles) ===")
    print(f"H(s)                 = {H}")
    print(f"Poles s_p1, s_p2     = {poles}")
    print(f"Discriminant         = {disc}")
    print(f"Q solutions (all)    = {Q_solutions_all}")
    print(f"Q solution (Q > 0)   = {Q_solutions_pos[0]} (= 0.5)")
    print(f"D(s) at Q = 1/2      = {D_matched}")
    print(f"Coincident poles     = s_p1 = s_p2 = {poles_matched[0]}")
    print(f"Pole frequency       = |s_p| = {wn}")
    for q_val in [sp.Rational(1, 4), sp.Rational(1, 2), sp.Integer(2)]:
        ps = [sp.simplify(p.subs(Q, q_val)) for p in poles]
        mags = [sp.simplify(sp.Abs(p)) for p in ps]
        print(f"  Check Q={q_val}: poles={ps}, |s_p|={mags}")

if __name__ == "__main__":
    main()
