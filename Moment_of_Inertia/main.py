import numpy as np
import matplotlib.pyplot as plt
import constants2 as con
import centroid as cent
import Intertia as inertia
from pathlib import Path
from deflection import bending_deflection, twist
LOAD_DIR = Path(__file__).resolve().parent.parent   # Group_A13_WorkPackage4

E = 73.1e9   # [Pa]  change to material
G = 28.0e9   # [Pa]

y = np.array(cent.y_location_lst)
I_xx = np.array(inertia.I_xx_lst)
J = np.array(inertia.J_lst)


def read_loads(filename, y):
    """Read WP4.1 loads (columns y,S,M,T) and interpolate M and T onto the
    structural stations y. Sign: M = -EI v'' -> upward lift gives M < 0, v > 0."""
    data = np.loadtxt(filename, delimiter=",", skiprows=1)
    y_load, M_load, T_load = data[:, 0], data[:, 2], data[:, 3]
    return np.interp(y, y_load, M_load), np.interp(y, y_load, T_load)


load_cases = {"n = 2.5": read_loads(LOAD_DIR / "loads_n=2.5.csv", y),
              "n = -1": read_loads(LOAD_DIR / "loads_n=-1.csv", y)}

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for name, (M, T) in load_cases.items():
    _, v = bending_deflection(y, M, E, I_xx)
    phi = np.degrees(twist(y, T, G, J))
    ax[0].plot(y, v, label=name)
    ax[1].plot(y, phi, label=name)
    print(f"{name}: tip deflection = {v[-1]:.3f} m (limit {0.15*2*con.Half_span:.3f} m), "
          f"tip twist = {phi[-1]:.2f} deg (limit 10 deg)")

ax[0].axhline(0.15 * 2 * con.Half_span, color="r", ls="--", label="Limit")
ax[0].axhline(-0.15 * 2 * con.Half_span, color="r", ls="--")
ax[1].axhline(10, color="r", ls="--"); ax[1].axhline(-10, color="r", ls="--")
ax[0].set(xlabel="y [m]", ylabel="Deflection v [m]", title="Bending deflection")
ax[1].set(xlabel="y [m]", ylabel=r"Twist $\varphi$ [deg]", title="Twist")
for a in ax: a.grid(alpha=0.4); a.legend()
plt.tight_layout(); plt.savefig("deflection_twist.png", dpi=150); plt.show()
