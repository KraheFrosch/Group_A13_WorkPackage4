import math as m
import constants2 as con
import Stringer as string
from Vertices_calculator import get_local_chord
import variables as var
import Chord 
import matplotlib.pyplot as plt


beta_up = con.Angle_up_line
beta_low = con.Angle_low_line

y=0
while y < con.Half_span:
    chord = get_local_chord(y)
    #Spars
    I_xx_LEspar = (var.LE_spar_thickness*(con.Spar_LE_height*chord)**3)/12 