import math as m
import constants as const

#Form_up_line = -0.0008*(x-0.15) + 0.0504
#Form_low_line = 0.0148*(x-0.15) - 0.045
Am_str = ?
Coords_up = []
Coords_low = []
Angle_up_line = m.atan(-0.0008)
Angle_low_line = m.atan(0.0148)
Length_up_line = m.sqrt((const.Spar_LE_up-const.Spar_TE_up)^2 + (const.Spar_TE_pos-const.Spar_LE_pos)^2) 
Length_low_line = m.sqrt((const.Spar_LE_low-const.Spar_TE_low)^2 + (const.Spar_TE_pos-const.Spar_LE_pos)^2) 
Dis_stringers_up_x = (Length_up_line/(Am_str+1))*m.cos(Angle_up_line)
Dis_stringers_low_x = (Length_low_line/(Am_str+1))*m.cos(Angle_low_line)
for i in Am_str:
    coord=[]
    cord_x=(i+1)*Dis_stringers_up_x
    cord_y=-0.0008*(cord_x-0.15) + 0.0504
    coord.append(cord_x)
    coord.append(cord_y)
    Coords_up.append(coord)


