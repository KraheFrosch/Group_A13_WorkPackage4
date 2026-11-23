import math as m
import constants2 as con
import Stringer as string
from Vertices_calculator import get_local_chord
import variables as var
import Chord 
import matplotlib.pyplot as plt


#MOI front spar:
#Spar_LE_00MOI = (1/12)*(Spar_LE_height^3)*(Spar_LE_Thick)+(Spar_LE_height)*(Spar_LE_Thick)*(m.sqrt((LE_spar_x)^2+(LE_spar_z)^2))^2
t_up = var.upper_skin_thickness  
t_low = var.lower_skin_thickenss 

t_LE = var.LE_spar_thickness
t_TE = var.TE_spar_thickness


A_string = var.area_stringer


centroid_x_lst = []
centroid_z_lst = []
y_location_lst = []


y=0
while y < con.Half_span:
    cent_str_x_up = 0
    cent_str_x_low = 0
    cent_str_y_up = 0
    cent_str_y_low = 0

    chord =  Chord.get_local_chord(y)
    Spar_LE_height = con.Spar_LE_height * chord
    Spar_TE_height = con.Spar_TE_height * chord
    Spar_LE_up = con.Spar_LE_up * chord
    Spar_TE_up = con.Spar_TE_up * chord
    Spar_LE_pos = con.Spar_LE_pos * chord
    Spar_TE_pos = con.Spar_TE_pos * chord
    Spar_LE_low = con.Spar_LE_low * chord
    Spar_TE_low = con.Spar_TE_low * chord
    
    #Centroid
    cent_LE_x = Spar_LE_pos
    cent_LE_y = (Spar_LE_up+Spar_LE_low)/2

    cent_TE_x = Spar_TE_pos
    cent_TE_y = (Spar_TE_up+Spar_TE_low)/2

    cent_low_x = (Spar_LE_pos+Spar_TE_pos)/2
    cent_low_y = (Spar_TE_low + Spar_LE_low)/2

    cent_up_x = (Spar_LE_pos+Spar_TE_pos)/2
    cent_up_y = (Spar_TE_up + Spar_LE_up)/2

    #Areas:
    A_LE = t_LE*Spar_LE_height
    A_TE = t_TE*Spar_TE_height
    A_up = t_up*m.sqrt((Spar_LE_up-Spar_TE_up)**2 + (Spar_LE_pos-Spar_TE_pos)**2)
    A_low = t_low*m.sqrt((Spar_LE_low-Spar_TE_low)**2 + (Spar_LE_pos-Spar_TE_pos)**2)

    for i in range(string.Am_str_up): #import coordinates of upper stringers and multiply by area
        Xloc_str_up = string.Coords_up[i][0] * chord
        valtime_x_up = A_string*Xloc_str_up
        cent_str_x_up += valtime_x_up

        yloc_str_up = string.Coords_up[i][1] * chord
        valtime_y_up = A_string*yloc_str_up
        cent_str_y_up += valtime_y_up


    for i in range(string.Am_str_low): #import coordinates of lower stringers and multiply by area
        Xloc_str_low = string.Coords_low[i][0] * chord
        valtime_x_low = A_string*Xloc_str_low
        cent_str_x_low += valtime_x_low

        yloc_str_low = string.Coords_low[i][1] * chord
        valtime_y_low = A_string*yloc_str_low
        cent_str_y_low += valtime_y_low


    cent_x = (cent_str_x_low + cent_str_x_up + cent_LE_x*A_LE + cent_TE_x*A_TE+ cent_low_x*A_low + cent_up_x*A_up) /(A_LE+A_low+A_TE+A_up+(string.Am_str_low+string.Am_str_up)*A_string)
    cent_z = (cent_str_y_low + cent_str_y_up + cent_LE_y*A_LE + cent_TE_y*A_TE + cent_low_y*A_low + cent_up_y*A_up) / (A_LE+A_low+A_TE+A_up+(string.Am_str_low+string.Am_str_up)*A_string)

    centroid_x_lst.append(cent_x)
    centroid_z_lst.append(cent_z)
    y_location_lst.append(y)
    y+=0.5



print(centroid_x_lst[0],centroid_x_lst[-1])
print(centroid_z_lst[0],centroid_z_lst[-1])
plt.plot(centroid_x_lst, y_location_lst, label="x")
plt.plot(centroid_z_lst, y_location_lst, label="z")
plt.legend()
#plt.show()
