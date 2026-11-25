
import math as m
import constants2 as const
import variables as var
import scipy as sp

#Form_up_line = -0.0008*(x-0.15) + 0.0504
#Form_low_line = 0.0164*(x-0.15) - 0.0458
Am_str_up = var.upper_stringer_count
Am_str_low = var.lower_stringer_count

Coords_up = []
Coords_low = []
Angle_up_line = m.atan(-0.0008)
Angle_low_line = m.atan(0.0164)
Length_up_line = m.sqrt((const.Spar_LE_up-const.Spar_TE_up)**2 + (const.Spar_TE_pos-const.Spar_LE_pos)**2) 
Length_low_line = m.sqrt((const.Spar_LE_low-const.Spar_TE_low)**2 + (const.Spar_TE_pos-const.Spar_LE_pos)**2) 
Dis_stringers_up_x = (Length_up_line/(Am_str_up+1))*m.cos(Angle_up_line)
Dis_stringers_low_x = (Length_low_line/(Am_str_low+1))*m.cos(Angle_low_line)

for i in range(Am_str_up):
    coord=[]
    cord_x=(i+1)*Dis_stringers_up_x + 0.15
    cord_z=-0.0008*(cord_x-0.15) + 0.0504
    coord.append(round(cord_x,4))
    coord.append(round(cord_z,4))
    Coords_up.append(coord)

for i in range(Am_str_low):
    coord=[]
    cord_x=(i+1)*Dis_stringers_low_x + 0.15
    cord_z=0.0164*(cord_x-0.15) - 0.0458
    coord.append(round(cord_x,4))
    coord.append(round(cord_z,4))
    Coords_low.append(coord)


def stringer_coord(Coords_up, Coords_low):
    return Coords_up, Coords_low

f_str_count_up = sp.interpolate.interp1d(var.stringer_y_start,var.upper_stringer_count,kind="previous",fill_value="extrapolate")
f_str_count_low = sp.interpolate.interp1d(var.stringer_y_start,var.lower_stringer_count,kind="previous",fill_value="extrapolate")