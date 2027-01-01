"""Frank Volock: the dirt he ran from, the dirt he lived in, the dirt that held him up."""
import random
from lp import *
SLUG='volock'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.17
SAY={'1951':'nineteen fifty-one','2025':'twenty twenty-five','Volock':'Vollock','Inchon':'Inchon'}
L=[
("s01","A shell throws him into the air.",0.9),
("s02","He wakes up in a field, half a mile away.",0.35),
("s03","Somebody dragged him here.",0.7),
("s04","Frank Volock. A farm boy from Orange County, New York.",0.35),
("s05","Black dirt. He works it on his hands and knees.",0.35),
("s06","And he hates it.",0.45),
("s07","At fifteen, he tells the army he's eighteen.",0.3),
("s08","His father finds out. Back to the farm.",0.45),
("s09","December 1951. He joins up. This time, he gets away.",0.45),
("s10","Korea. He's a machine gunner. And home is a hole in the dirt.",0.45),
("s11","And something in here keeps stealing his candy.",0.5),
("s12","Rats. So he rigs up a grenade.",0.95),
("s13","He gets the rat.",0.5),
("s14","Cans of pebbles hang on the wire. If they rattle, someone's out there.",0.45),
("s15","But nothing rattles before a shell.",0.5),
("s16","One day, a man is bringing them food. He's hit.",0.4),
("s17","Frank goes to run. Somebody grabs him, and pulls him back.",0.95),
("s18","The next shell was meant for him.",0.7),
("s19","Then comes the day it finds him.",2.0),
("s20","Half a mile. His story never says who dragged him.",0.5),
("s21","He wakes again in Japan. Four months in hospital.",0.4),
("s23","He hitchhikes home. He tells no one he's coming.",0.45),
("s22","His Purple Heart comes fifteen years late.",0.45),
("s24","The war itself keeps coming back. For years.",0.55),
("s25","But there's one place he feels safe.",0.5),
("s26","On the farm. In the black dirt.",1.6),
]
T={}
COUNT_SHOTS=(); LABELS=[]; SOURCE=(0,''); FLASHES=[]
