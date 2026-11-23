import numpy as np
import matplotlib.pyplot as plt
import constants2 as const


def load_airfoil(dat_filepath="Airfoil_coordinates.dat"):
    """
    Parses a Selig-format (or Lednicer-format) airfoil .dat file into separate
    upper and lower surface coordinate arrays, both sorted from LE (0.0) to TE (1.0).
    Returns:
        airfoil_name (str), upper_surface (ndarray), lower_surface (ndarray)
    """
    with open(dat_filepath, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    airfoil_name = lines[0]

    # Check if line 1 is a Lednicer point-count header (e.g., "103.  103.")
    first_data_parts = lines[1].split()
    is_lednicer = (
        len(first_data_parts) == 2
        and float(first_data_parts[0]) > 1.0
        and float(first_data_parts[1]) > 1.0
    )

    coords = []
    start_idx = 2 if is_lednicer else 1
    for line in lines[startfq_idx:]:
        parts = line.split()
        if len(parts) == 2:
            coords.append([float(parts[0]), float(parts[1])])

    coords = np.array(coords)

    if is_lednicer:
        n_upper = int(float(first_data_parts[0]))
        n_lower = int(float(first_data_parts[1]))
        upper_surface = coords[:n_upper]
        lower_surface = coords[n_upper : n_upper + n_lower]
    else:
        # Selig format: starts at upper TE (x=1), goes to LE (x=0), ends at lower TE (x=1)
        le_idx = np.argmin(coords[:, 0])
        # Reverse upper surface so x/c goes from 0.0 (LE) to 1.0 (TE) for np.interp
        upper_surface = coords[: le_idx + 1][::-1]
        lower_surface = coords[le_idx:]

    return airfoil_name, upper_surface, lower_surface


def get_local_chord(y):
    """
    Calculates the local chord length c(y) [m] at a spanwise location y [m],
    assuming linear taper from root (y=0) to tip (y=Half_span).
    """
    if not (0 <= y <= const.Half_span):
        raise ValueError(f"Spanwise location y={y} must be between 0 and {const.Half_span} m.")

    return const.C_r - (const.C_r - const.C_t) * (y / const.Half_span)


def get_spar_vertices(dat_filepath="Airfoil_coordinates.dat"):
    """
    Finds the 4 non-dimensional (x/c, z/c) coordinates of the front (LE) and
    rear (TE) spar vertices relative to the Leading Edge.
    """
    _, upper, lower = load_airfoil(dat_filepath)

    x_front = const.Spar_LE_pos
    x_rear = const.Spar_TE_pos

    # Interpolate non-dimensional thickness coordinates (z/c) at the spar locations
    z_front_upper = float(np.interp(x_front, upper[:, 0], upper[:, 1]))
    z_front_lower = float(np.interp(x_front, lower[:, 0], lower[:, 1]))

    z_rear_upper = float(np.interp(x_rear, upper[:, 0], upper[:, 1]))
    z_rear_lower = float(np.interp(x_rear, lower[:, 0], lower[:, 1]))

    return {
        "front_upper": (x_front, z_front_upper),
        "front_lower": (x_front, z_front_lower),
        "rear_upper": (x_rear, z_rear_upper),
        "rear_lower": (x_rear, z_rear_lower),
        "front_spar_height_ratio": z_front_upper - z_front_lower,
        "rear_spar_height_ratio": z_rear_upper - z_rear_lower,
    }


def plot_airfoil_and_spars(dat_filepath="Airfoil_coordinates.dat"):
    """
    Plots the normalized airfoil profile (x/c vs z/c) with the front and rear
    spars and their vertices highlighted.
    """
    airfoil_name, upper, lower = load_airfoil(dat_filepath)
    verts = get_spar_vertices(dat_filepath)

    fig, ax = plt.subplots(figsize=(10, 4))

    # Plot upper and lower airfoil skins
    ax.plot(upper[:, 0], upper[:, 1], "k-", linewidth=1.5, label="Airfoil Skin")
    ax.plot(lower[:, 0], lower[:, 1], "k-", linewidth=1.5)

    # Close the blunt trailing edge
    ax.plot(
        [upper[-1, 0], lower[-1, 0]],
        [upper[-1, 1], lower[-1, 1]],
        "k-",
        linewidth=1.5,
    )

    # Plot Front Spar (LE)
    fu = verts["front_upper"]
    fl = verts["front_lower"]
    ax.plot([fu[0], fl[0]], [fu[1], fl[1]], "r-", linewidth=2.5, label=f"Front Spar (x/c = {fu[0]:.2f})")

    # Plot Rear Spar (TE)
    ru = verts["rear_upper"]
    rl = verts["rear_lower"]
    ax.plot([ru[0], rl[0]], [ru[1], rl[1]], "b-", linewidth=2.5, label=f"Rear Spar (x/c = {ru[0]:.2f})")

    # Plot the 4 vertices as dots
    vertex_coords = np.array([fu, fl, ru, rl])
    ax.scatter(vertex_coords[:, 0], vertex_coords[:, 1], color="darkorange", zorder=5, s=50, label="Spar Vertices")

    # Formatting
    ax.set_aspect("equal", adjustable="datalim")
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.set_title(f"{airfoil_name} Normalized Cross-Section & Wing Box Spars")
    ax.set_xlabel("Chordwise Position (x/c)")
    ax.set_ylabel("Thickness Ratio (z/c)")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(loc="upper right")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    vertices = get_spar_vertices("Airfoil_coordinates.dat")

    print("--- Normalized Spar Vertices (x/c, z/c) ---")
    for name, val in vertices.items():
        if isinstance(val, tuple):
            print(f"{name:24s}: x/c = {val[0]:.4f}, z/c = {val[1]:+.4f}")
        else:
            print(f"{name:24s}: {val:.4f}")

    plot_airfoil_and_spars("Airfoil_coordinates.dat")