import math as m
#location centroid front spar: 
Fspar_x = 0.15 #percentage of chord (ONLY IF SYMMETRICAL)
Fspar_z = 0.0023 #percentage of chord (ONLY IF SYMMETRICAL)

#location centroid back spar
Bspar_x = 0.65 #percentage of chord (ONLY IF SYMMETRICAL)
Bspar_z = 0.00665 #percentage of chord (ONLY IF SYMMETRICAL)

#MOI front spar:
#Spar_LE_MOI = (1/12)*(Spar_LE_height^3)*(Spar_LE_Thick)+(Spar_LE_height)*(Spar_LE_Thick)*(m.sqrt((Fspar_x)^2+(Fspar_z)^2))^2

