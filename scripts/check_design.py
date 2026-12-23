"""Analytical checks using report parameters; not a Spectre simulation."""
from math import pi
f = 5.21224e9
L = 700e-12
Rs = 2.2
gm = 13.82e-3
q = 2*pi*f*L/Rs
rp = Rs*(1+q*q)
print(f"Frequency from transient period: {1/192.1375e-12/1e9:.4f} GHz")
print(f"Effective differential capacitance: {1/((2*pi*f)**2*2*L)*1e12:.3f} pF")
print(f"Core Q: {q:.3f}")
print(f"Single-branch parallel resistance: {rp:.2f} ohm")
print(f"Estimated startup margin: {gm*rp:.2f}x")
print(f"DC power: {1.0*3.81:.2f} mW")
