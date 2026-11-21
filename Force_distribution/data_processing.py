import numpy as np
import scipy as sp
import constants as const

# filepath = path to the data file

# data summary:
# Invisicd, simulated at 10m/s with 3D panel method (mesh 13 in x and 19 in y panels)

# this function takes the XFLR data and outputs the functions for c, cl, cd, y


def build_aerodynamic_database(filepath, first_line, last_line):
    # getting data from the header
    with open(filepath, 'r', encoding='latin1') as file:
        lines = file.readlines()
        # The CL value is on the 10th line (index 9).
        cl_line = lines[9]
        CL_total_xflr = float(cl_line.split('=')[1].strip())

    # skip irrelevant data
    data = np.genfromtxt(filepath, skip_header = first_line - 1, max_rows = last_line - first_line + 1, encoding='latin1')
    # Select data for the wing with a positive y-coordinate
    data = data[data[:, 0] >= 0]

    y_span = data[:, 0]
    chord = data[:, 1]
    ai = data[:, 2]  # sonias line
    cl = data[:, 3]
    cd = data[:, 5]
    cm = data[:, 7]

    # interpolating to get the functions

    chord_funct = sp.interpolate.interp1d(y_span, chord, kind='cubic', fill_value="extrapolate")
    cl_funct = sp.interpolate.interp1d(y_span, cl, kind='cubic', fill_value="extrapolate")
    cd_funct = sp.interpolate.interp1d(y_span, cd, kind='cubic', fill_value="extrapolate") 
    cm_funct = sp.interpolate.interp1d(y_span, cm, kind='cubic', fill_value="extrapolate")
    ai_funct = sp.interpolate.interp1d(y_span, ai, kind='cubic', fill_value="extrapolate")

    # ethans input(only last one)
    return chord_funct, cl_funct, cd_funct, cm_funct, ai_funct, CL_total_xflr


# for all constants
def calculate_scaled_distributions(y_eval, c0_func, c10_func, CL_0_total, CL_10_total, CL_desired):

    c0_dist = c0_func(y_eval)
    c10_dist = c10_func(y_eval)

    # Calculate the interpolation fraction
    fraction = (CL_desired - CL_0_total) / (CL_10_total - CL_0_total)

    # Determine the target spanwise lift distribution
    c_desired_dist = c0_dist + fraction * (c10_dist - c0_dist)

    # Determine the specific angle of attack
    alpha_desired = fraction * 10.0

    return c_desired_dist, alpha_desired


def get_dimensional_loads(cl_dist, cd_dist, cm_dist, chord_dist, q):

    L_prime = cl_dist * q * chord_dist
    D_prime = cd_dist * q * chord_dist
    M_prime = cm_dist * q * (chord_dist ** 2)

    return L_prime, D_prime, M_prime

 

# build_aerodynamic_database for file 0 degrees
filepath0 = 'Force_distribution/MainWing_a=0.00_v=10.00ms.txt'
filepath10 = 'Force_distribution/MainWing_a=10.00_v=10.00ms.txt'

# Spanwise-table runs from lines 22 to 59 with 38rows (one per panel along the y-axis)
first_line = 22
last_line = 59
# build_aerodynamic_database for file 0 degrees
chord_func, cl_func_0, cd_func_0, cm_func_0, ai_func_0, CL_total_0 = build_aerodynamic_database(filepath0, first_line, last_line)
# build_aerodynamic_database for file 0 degrees
chord_func, cl_func_10, cd_func_10, cm_func_10, ai_func_10, CL_total_10 = build_aerodynamic_database(filepath10, first_line, last_line)
# 
CL_desired = const.CL_desired

# creating measurement points along the wing 
num_points = 200 
y_eval = np.linspace(0, const.wing_geometry["b"] / 2, num_points)
chord_dist = chord_func(y_eval)

# Calculate scaled distributions using the correct interpolators
cl_desired_dist, alpha_desired = calculate_scaled_distributions(y_eval, cl_func_0, cl_func_10, CL_total_0, CL_total_10, CL_desired)
cd_desired_dist, alpha_desired_cd = calculate_scaled_distributions(y_eval, cd_func_0, cd_func_10, CL_total_0, CL_total_10, CL_desired)
cm_desired_dist, alpha_desired_cm = calculate_scaled_distributions(y_eval, cm_func_0, cm_func_10, CL_total_0, CL_total_10, CL_desired)

# Get dimensional loads using the evaluated chord_dist array
L_prime, D_prime, M_prime = get_dimensional_loads(cl_desired_dist, cd_desired_dist, cm_desired_dist, chord_dist, const.q_real_flight)

# print(alpha_desired)