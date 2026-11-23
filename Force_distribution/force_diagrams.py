import numpy as np
import scipy as sp
import matplotlib.pyplot as plt

import data_processing as dat
import constants as const


def get_normal_force(L_prime, D_prime, alpha_deg):
    """
    Converts aerodynamic lift and drag into the structural normal force N'(y) 
    perpendicular to the wing box, based on the angle of attack.
    """
    alpha_rad = np.radians(alpha_deg)
    # N'(y) = cos(alpha)*L'(y) + sin(alpha)*D'(y)
    N_prime = np.cos(alpha_rad) * L_prime + np.sin(alpha_rad) * D_prime
    return N_prime


def shear_force_distribution(w_func, y, b, n=1):
    """
    Calculates the shear force S(y) at a specific spanwise location by integrating
    the total distributed normal load w(x) from y to the wing tip (b).
    w_func should return the net load (Aerodynamic N' - Inertial weights).
    """
    # S(x) = int_x^L w(x) dx
    integral_lift, err1 = sp.integrate.quad(w_func, y, b)

    w_fuel = lambda x: - n * const.dist_function_weight(x)
    integral_fuel, err2 = sp.integrate.quad(w_fuel, y, b)
    
    integral_val = integral_lift + integral_fuel

    # point load from engine
    if y < const.y_engine:
        integral_val -= n * const.f_down_engine

    return integral_val


def bending_moment_distribution(S_func, y, b):
    integral_val, err1 = sp.integrate.quad(S_func, y, b, points=[const.y_engine] if y < const.y_engine else None)
    
    # M(x) = -int_x^L S(x) dx
    Moment = -integral_val
    return Moment

def torque_distribution(q_func, d_func, t_func, y, b, n=1):
    """
    Calculates the torque T(y) by integrating the distributed torque from y to the wing tip.
    q_func: Distributed normal force
    d_func: Distance from the application point (e.g., quarter chord) to the flexural axis
    t_func: Pure distributed aerodynamic pitching moment (M') + other distributed torques
    """
    # tau(x) = int_x^L [q(x)*d(x) + t(x)] dx
    integrand = lambda x: q_func(x) * d_func(x) + t_func(x)
    integral_val, error = sp.integrate.quad(integrand, y, b)
    # Note: If you have point torques (like from engine thrust), add them here.

    if y < const.y_engine:
        integral_val -= n * const.f_down_engine * const.x_engine_c

    return integral_val


if __name__ == "__main__":
    half_span = const.wing_geometry["b"] / 2

    # 1g aerodynamic loads at optimal alpha for const.CL_desired
    N_prime_1g = get_normal_force(dat.L_prime, dat.D_prime, dat.alpha_desired)
    t_func = sp.interpolate.interp1d(dat.y_eval, dat.M_prime, kind='cubic', fill_value="extrapolate")
    d_func = lambda x: (const.wing_geometry["x_sc_c"] - const.wing_geometry["x_ac_c"]) * dat.chord_func(x)

    safety_factor = 1.5  # CS 25.303 ultimate factor (use 1.0 for limit loads)
    load_factors = [1, const.n_max, const.n_min]

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 12), sharex=True)

    for n in load_factors:
        w_func = sp.interpolate.interp1d(dat.y_eval, n * N_prime_1g, kind='cubic', fill_value="extrapolate")

        shear_vals = [shear_force_distribution(w_func, y, half_span, n=n) for y in dat.y_eval]
        shear_no_engine = [s + (n * const.f_down_engine if y < const.y_engine else 0) for s, y in zip(shear_vals, dat.y_eval)]
        S_smooth = sp.interpolate.interp1d(dat.y_eval, shear_no_engine, kind='cubic', fill_value="extrapolate")
        S_func = lambda x: S_smooth(x) - (n * const.f_down_engine if x < const.y_engine else 0)
        bending_vals = [bending_moment_distribution(S_func, y, half_span) for y in dat.y_eval]
        torque_vals = [torque_distribution(w_func, d_func, t_func, y, half_span, n=n) for y in dat.y_eval]

        shear_vals = np.array(shear_vals) * safety_factor
        bending_vals = np.array(bending_vals) * safety_factor
        torque_vals = np.array(torque_vals) * safety_factor

        print(
            f"n={n} (SF={safety_factor}) | alpha={dat.alpha_desired:.2f} deg | "
            f"Root: S={shear_vals[0]:.1f} N, M={bending_vals[0]:.1f} N*m, T={torque_vals[0]:.1f} N*m | "
            f"Tip: S={shear_vals[-1]:.1f}, M={bending_vals[-1]:.1f}, T={torque_vals[-1]:.1f}"
        )

        ax1.plot(dat.y_eval, shear_vals, linewidth=2, label=f'n = {n}')
        ax2.plot(dat.y_eval, bending_vals, linewidth=2, label=f'n = {n}')
        ax3.plot(dat.y_eval, torque_vals, linewidth=2, label=f'n = {n}')

    ax1.set_ylabel('Shear Force [N]')
    ax1.set_title('Shear Force Distribution')
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.legend()

    ax2.set_ylabel('Bending Moment [N·m]')
    ax2.set_title('Bending Moment Distribution')
    ax2.grid(True, linestyle='--', alpha=0.7)
    ax2.legend()

    ax3.set_ylabel('Torque [N·m]')
    ax3.set_xlabel('Spanwise Location, y [m]')
    ax3.set_title('Torque Distribution')
    ax3.grid(True, linestyle='--', alpha=0.7)
    ax3.legend()

    plt.tight_layout()
    plt.show()