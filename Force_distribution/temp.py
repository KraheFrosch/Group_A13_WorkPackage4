def bending_moment_distribution2(S_func, y, b):
    """
    Calculates the bending moment M(y) at a specific spanwise location by integrating
    the shear force function S(x) from y to the wing tip (b).
    """
    # M(x) = -int_x^L S(x) dx
    # S(x) = 8162.63 y - 446.592 * y **2 + C

    if y < const.


    S_fuel   = lambda y: 8162.63*y - 446.592 * y **2 - 23870.82852

    #integral_lift, error = sp.integrate.quad(S_func, y, b)
    
    #S_fuel   = lambda y: 8162.63*y - 446.592 * y **2 - 23870.82852
    #integral_fuel, err = sp.integrate.quad(S_fuel, y, b)