import sympy as sp

# Exact rational parameters in SI units
ID = sp.Rational(5, 10000)         # 0.5 mA = 5e-4 A
Vov = sp.Rational(2, 10)           # 200 mV = 0.2 V
mun_Cox = sp.Rational(1, 10000)    # 100 uA/V^2 = 1e-4 A/V^2
Cox = sp.Rational(12, 1000)        # 12 fF/um^2 = 12e-15 / 1e-12 = 1.2e-2 F/m^2
L = sp.Rational(18, 100000000)     # 0.18 um = 1.8e-7 m
C0 = sp.Rational(2, 10**10)        # 0.2 fF/um = 2e-10 F/m
fp_in_spec = sp.Integer(5 * 10**9) # 5 GHz
fp_out_spec = sp.Integer(10 * 10**9) # 10 GHz

# 1. Solve W/L and W from square-law I_D = (1/2) * mun_Cox * (W/L) * Vov^2
W_over_L = sp.simplify(2 * ID / (mun_Cox * Vov**2))
W = sp.simplify(W_over_L * L)
W_um = sp.simplify(W * 10**6)

# 2. Transconductance gm1 = gm2 = gm
gm = sp.simplify(2 * ID / Vov)
gm_check = sp.simplify(mun_Cox * W_over_L * Vov)
assert gm == gm_check

# 3. Capacitances C_GS and C_GD (identical M1 and M2)
Cgs = sp.simplify(sp.Rational(2, 3) * W * L * Cox)
Cgd = sp.simplify(C0 * W)
Cgs_fF = sp.simplify(Cgs * 10**15)
Cgd_fF = sp.simplify(Cgd * 10**15)

# 4. Miller approximation for C_GD1
# Stage-1 gain A_v1 = -g_m1 / g_m2 = -1 (since M1, M2 identical and lambda = 0)
Av1 = -gm / gm
Cin = sp.simplify(Cgs + (1 - Av1) * Cgd)
Cin_fF = sp.simplify(Cin * 10**15)

# 5. Output node capacitance (lambda=0, only C_GD2 present as no C_DB or C_L specified)
Cout = Cgd
Cout_fF = Cgd_fF

# 6. Maximum allowable R_G and R_D
RG_max = sp.simplify(1 / (2 * sp.pi * fp_in_spec * Cin))
RD_max = sp.simplify(1 / (2 * sp.pi * fp_out_spec * Cout))

# 7. Maximum allowable voltage gain A_v = -g_m1 * R_D
Av_max_mag = sp.simplify(gm * RD_max)
Av_max = -Av_max_mag

# 8. Numerical evaluation and plug-back residual verification
RG_val = float(RG_max.evalf(15))
RD_val = float(RD_max.evalf(15))
Av_mag_val = float(Av_max_mag.evalf(15))

# Residual check by plugging numerical values back into pole formulas
fp_in_check = 1.0 / (2.0 * float(sp.pi.evalf(15)) * RG_val * float(Cin.evalf(15)))
fp_out_check = 1.0 / (2.0 * float(sp.pi.evalf(15)) * RD_val * float(Cout.evalf(15)))
res_in = abs(fp_in_check - float(fp_in_spec)) / float(fp_in_spec)
res_out = abs(fp_out_check - float(fp_out_spec)) / float(fp_out_spec)
max_residual = max(res_in, res_out)

# Also compute intermediate node pole f_pX as sanity check
RX = 1 / gm
CX_miller = Cgs + (1 - 1 / Av1) * Cgd
fp_X = 1 / (2 * sp.pi * RX * CX_miller)

lines = [
    "=== P4 (P11.58) MOS Cascode Design ===",
    f"W/L = {W_over_L}",
    f"W = {W_um} um ({float(W_um):.4f} um)",
    f"g_m1 = g_m2 = {float(gm)*1e3:.4f} mS (exact: {gm} S)",
    f"C_GS1 = C_GS2 = {float(Cgs_fF):.4f} fF (exact: {Cgs_fF} fF)",
    f"C_GD1 = C_GD2 = {float(Cgd_fF):.4f} fF (exact: {Cgd_fF} fF)",
    f"Stage-1 gain A_v1 = {Av1} => Miller factor (1 - A_v1) = {1 - Av1}",
    f"C_in (Miller) = {float(Cin_fF):.4f} fF (exact: {Cin_fF} fF)",
    f"C_out = C_GD2 = {float(Cout_fF):.4f} fF",
    f"R_G,max = {RG_max} Ohm = {RG_val:.6f} Ohm",
    f"R_D,max = {RD_max} Ohm = {RD_val:.6f} Ohm",
    f"Voltage gain A_v (at R_D,max) = {Av_max} = -{Av_mag_val:.6f} V/V (|A_v|_max = {Av_mag_val:.6f}, {20*float(sp.log(Av_mag_val, 10)):.3f} dB)",
    f"[Sanity] Intermediate pole f_p,X (neglecting C_DB1, C_SB2) = {float(fp_X.evalf())/1e9:.4f} GHz",
    f"Plug-back verification: f_p,in = {fp_in_check/1e9:.9f} GHz (rel residual={res_in:.3e}), f_p,out = {fp_out_check/1e9:.9f} GHz (rel residual={res_out:.3e})",
    f"max_relative_residual = {max_residual:.3e}",
]

print("\n".join(lines))
