import numpy as np
import scipy as sp
# filepath = path to the data file


def build_aerodynamic_database(filepath):
    data = np.genfromtxt(filepath)

    # Select data for the wing with a positive y-coordinate
    data = data[data[:, 0] >= 0]

    y_span = data[:, 0]
    chord = data[:, 1]
    cl = data[:, 3]
    cd = data[:, 5]
    cm = data[:, 7]

    # interpolating to get the functions

    chord_funct = sp.interpolate.interp1d(
        y_span, chord, kind='cubic', fill_value="extrapolate")
    cl_funct = sp.interpolate.interp1d(
        y_span, cl, kind='cubic', fill_value="extrapolate")
    cd_funct = sp.interpolate.interp1d(
        y_span, cd, kind='cubic', fill_value="extrapolate")
    cm_funct = sp.interpolate.interp1d(
        y_span, cm, kind='cubic', fill_value="extrapolate")

    return chord_funct, cl_funct, cd_funct, cm_funct


def get_load_distributions(aero_O, aero_10, ):
