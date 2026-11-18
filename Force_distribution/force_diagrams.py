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


def shear_force_distribution(w_func, y, b):
    """
    Calculates the shear force S(y) at a specific spanwise location by integrating
    the total distributed normal load w(x) from y to the wing tip (b).
    w_func should return the net load (Aerodynamic N' - Inertial weights).
    """
    # S(x) = int_x^L w(x) dx
    integral_lift, error = sp.integrate.quad(w_func, y, b)
    # Note: If you have point loads (like an engine), add them here using a step function.

    w_fuel = lambda x: - const.dist_function_weight(x)
    integral_fuel, err = sp.integrate.quad(w_fuel, y, b)
    
    integral_val = integral_lift + integral_fuel

    if y >= const.y_engine:
        integral_val -= const.f_down_engine

    return integral_val


def bending_moment_distribution(S_func, y, b):
    integral_val, error = sp.integrate.quad(S_func, y, b, points=[const.y_engine] if y < const.y_engine else None)
    
    # M(x) = -int_x^L S(x) dx
    Moment = -integral_val
    
    return Moment

def torque_distribution(q_func, d_func, t_func, y, b):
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
    return integral_val

  
# def engine_load_distribution():
    

if __name__ == "__main__":

    half_span = const.wing_geometry["b"] / 2
    N_prime = get_normal_force(dat.L_prime, dat.D_prime, dat.alpha_desired)
    w_func = sp.interpolate.interp1d(dat.y_eval, N_prime, kind='cubic', fill_value="extrapolate")
    t_func = sp.interpolate.interp1d(dat.y_eval, dat.M_prime, kind='cubic', fill_value="extrapolate")
    d_func = lambda x: (const.wing_geometry["x_sc_c"] - const.wing_geometry["x_ac_c"]) * dat.chord_func(x) #update depending where flexure axis ends at
    def S_func_wrapper(x):
        return shear_force_distribution(w_func, x, half_span)
    # ==========================================
    # 5. INTEGRATE AND PLOT
    # ==========================================
    shear_vals = []
    bending_vals = []
    torque_vals = []
    for y in dat.y_eval:
        shear_vals.append(shear_force_distribution(w_func, y, half_span))
        bending_vals.append(bending_moment_distribution(S_func_wrapper, y, half_span))
        torque_vals.append(torque_distribution(w_func, d_func, t_func, y, half_span))
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 12), sharex=True)
    # Shear Force Plot
    ax1.plot(dat.y_eval, shear_vals, 'b-', linewidth=2)
    ax1.set_ylabel('Shear Force [N]')
    ax1.set_title(f'Shear Force Distribution (CL = {const.CL_desired})')
    ax1.grid(True, linestyle='--', alpha=0.7)
    # Bending Moment Plot
    ax2.plot(dat.y_eval, bending_vals, 'r-', linewidth=2)
    ax2.set_ylabel('Bending Moment [N·m]')
    ax2.set_title('Bending Moment Distribution')
    ax2.grid(True, linestyle='--', alpha=0.7)
    # Torque Plot
    ax3.plot(dat.y_eval, torque_vals, 'g-', linewidth=2)
    ax3.set_ylabel('Torque [N·m]')
    ax3.set_xlabel('Spanwise Location, y [m]')
    ax3.set_title('Torque Distribution')
    ax3.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()
