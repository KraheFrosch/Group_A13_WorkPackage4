import math as m
import constants2 as con
import Stringer as string
from Vertices_calculator import get_local_chord

cent_str_A_x_up = 0
cent_str_A_x_low = 0
cent_str_A_y_up = 0
cent_str_A_y_low = 0
#location centroid front spar: 
Fspar_x = 0.15 #percentage of chord (ONLY IF SYMMETRICAL)
Fspar_z = 0.0023 #percentage of chord (ONLY IF SYMMETRICAL)

#location centroid back spar
Bspar_x = 0.65 #percentage of chord (ONLY IF SYMMETRICAL)
Bspar_z = 0.00665 #percentage of chord (ONLY IF SYMMETRICAL)

#MOI front spar:
#Spar_LE_00MOI = (1/12)*(Spar_LE_height^3)*(Spar_LE_Thick)+(Spar_LE_height)*(Spar_LE_Thick)*(m.sqrt((Fspar_x)^2+(Fspar_z)^2))^2
t_up = 0.100  #[m]
t_low = 0.1 #[m]

t_LE = 0.005  #[m]
t_TE = 0.005  #[m]


A_string = 0.0005  #[m^2]
cent_x = 0.0

#Areas:
A_LE = t_LE*con.Spar_LE_height
A_TE = t_TE*con.Spar_TE_height
A_up = t_up*m.sqrt((con.Spar_LE_up-con.Spar_TE_up)**2 + (con.Spar_LE_pos-con.Spar_TE_pos)**2)
A_low = t_low*m.sqrt((con.Spar_LE_low-con.Spar_TE_low)**2 + (con.Spar_LE_pos-con.Spar_TE_pos)**2)

#Centroid
cent_LE_x = con.Spar_LE_pos
cent_LE_y = (con.Spar_LE_up+con.Spar_LE_low)/2

cent_TE_x = con.Spar_TE_pos
cent_TE_y = (con.Spar_TE_up+con.Spar_TE_low)/2

cent_low_x = (con.Spar_LE_pos+con.Spar_TE_pos)/2
cent_low_y = (con.Spar_TE_low + con.Spar_LE_low)/2

cent_up_x = (con.Spar_LE_pos+con.Spar_TE_pos)/2
cent_up_y = (con.Spar_TE_up + con.Spar_LE_up)/2

for i in range(string.Am_str_up):
    Xloc_str_up = string.Coords_up[i][0] 
    valtime_x_up = A_string*Xloc_str_up
    cent_str_A_x_up += valtime_x_up

    yloc_str_up = string.Coords_up[i][1]
    valtime_y_up = A_string*yloc_str_up
    cent_str_A_y_up += valtime_y_up


for i in range(string.Am_str_low):
    Xloc_str_low = string.Coords_low[i][0] 
    valtime_x_low = A_string*Xloc_str_low
    cent_str_A_x_low += valtime_x_low

    yloc_str_low = string.Coords_low[i][1]
    valtime_y_low = A_string*yloc_str_low
    cent_str_A_y_low += valtime_y_low

cent_x = (cent_str_A_x_low*string.Am_str_low  + cent_str_A_x_up + cent_LE_x*A_LE + cent_TE_x*A_TE+ cent_low_x*A_low + cent_up_x*A_up) /(A_LE+A_low+A_TE+A_up+(string.Am_str_low+string.Am_str_up)*A_string)
cent_y = (cent_str_A_y_low*string.Am_str_low + cent_str_A_y_up + cent_LE_y*A_LE + cent_TE_y*A_TE + cent_low_y*A_low + cent_up_y*A_up) / (A_LE+A_low+A_TE+A_up+(string.Am_str_low+string.Am_str_up)*A_string)

print(f"centroid x coordinate: {cent_x}")
print(f"centroid y coordinate: {cent_y}")
print(get_local_chord(2))