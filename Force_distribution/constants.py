### WING DATA ###

wing_geometry = {
    "b": 29.244,              # Total wingspan [m] (half-span L = b / 2)
    "S": 81.45,             # Wing reference surface area [m^2]
    "c_root": 4.642,          # Root chord [m]
    "c_tip": 0.928,           # Tip chord [m]
    # Leading-edge sweep angle [deg] (used for thrust rotation)
    "sweep_LE_deg": 34.08,
    "sweep_c4_deg": 31.51,   # Quarter-chord sweep angle [deg]
    # Aerodynamic center location as fraction of chord [-]
    "x_ac_c": 0.25,
    # Shear center / centroid location as fraction of chord [-] (Update from WP4.2!)
    "x_sc_c": 0.40,
}

CL_desired = 0.494

# q in the simulation 
q_sim = 0.5 * 1.225 * 10**2
