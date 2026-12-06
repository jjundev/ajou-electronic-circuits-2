import sympy as sp

s, w, B = sp.symbols('s w B', positive=True, real=True)
gm, rO, CL, K = sp.symbols('gm rO CL K', positive=True, real=True)

print("=== P3 (P12.10) Independent Verification ===")

# Small-signal model of CS stage with ideal current source load and CL:
# ZL(s) = rO || (1 / (s * CL))
ZL = (rO * (1 / (s * CL))) / (rO + 1 / (s * CL))
ZL = sp.simplify(ZL)
print(f"Load impedance ZL(s) = {ZL}")

# Standard Razavi Eq. (12.2) convention: |A1(s)| = gm * ZL(s), loop gain = K * A1(s)
A1 = gm * ZL
H = sp.simplify(A1 / (1 + K * A1))
print(f"Closed-loop transfer function H(s) = {H}")

# Verify -3 dB angular frequency w_3dB where |H(j*w)|^2 = 1/2 * |H(0)|^2
H_jw = H.subs(s, sp.I * w)
H_0 = H.subs(s, 0)
mag_sq_ratio = sp.simplify(sp.Abs(H_jw)**2 / sp.Abs(H_0)**2)
print(f"|H(jw)|^2 / |H(0)|^2 = {mag_sq_ratio}")

w_3dB_sols = sp.solve(sp.Eq(mag_sq_ratio, sp.Rational(1, 2)), w)
w_3dB = [sol for sol in w_3dB_sols][0]
w_3dB = sp.simplify(w_3dB)
print(f"Closed-loop -3 dB angular frequency w_-3dB = {w_3dB} = {sp.expand(w_3dB)}")

# Case A: B is bandwidth in Hz (f_-3dB = B => w_-3dB = 2*pi*B)
K_Hz = sp.simplify(sp.solve(sp.Eq(w_3dB, 2 * sp.pi * B), K)[0])
print(f"[Convention A: B in Hz, w_-3dB = 2*pi*B] K = {K_Hz} = {sp.expand(K_Hz)}")

# Case B: B is angular bandwidth in rad/s (w_-3dB = B)
K_rads = sp.simplify(sp.solve(sp.Eq(w_3dB, B), K)[0])
print(f"[Convention B: B in rad/s, w_-3dB = B]   K = {K_rads} = {sp.expand(K_rads)}")

# Sign convention check with literal subtractor vg = vin - K_phys * vout and vout = -gm * ZL * vg
K_phys = sp.symbols('K_phys', real=True)
H_phys = sp.simplify((-gm * ZL) / (1 - K_phys * gm * ZL))
print(f"\nPhysical inverting CS check: H_phys(s) = {H_phys}")
print("For negative feedback (pole moved higher, stable DC denominator 1 - K_phys*gm*rO > 1), K_phys = -K < 0.")

# Numerical sanity check
subs_num = {gm: 10e-3, rO: 20e3, CL: 1e-12, B: 100e6}
K_num = float(K_Hz.subs(subs_num))
w_check = float(w_3dB.subs({gm: 10e-3, rO: 20e3, CL: 1e-12, K: K_num}))
f_check = w_check / (2 * float(sp.pi))
print(f"\nNumerical check (gm=10mS, rO=20k, CL=1pF, B=100MHz): K={K_num:.6f}, verified f_-3dB={f_check/1e6:.6f} MHz")
