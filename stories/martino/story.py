"""Amanda Martino: a wireman. Her work was to let other voices through. Then she had to send her own."""
import random
from lp import *
SLUG='martino'; FPS=30; END=75; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.2
SAY={'2008':'two thousand eight','2013':'twenty thirteen','Martino':'Mar-teeno','Lobraico':'Lo-bray-co','TJ':'T. J.',"I'm OK":"I'm okay","she's OK":"she's okay"}
L=[
("s01","I'm OK. She says it about a hundred times.",0.35),
("s02","She can't feel her left side.",0.55),
("s03","Amanda Martino, from Long Island, New York.",0.3),
("s04","She leaves college to join the Marines.",0.35),
("s05","They make her a wireman. Phones. Cables. Switchboards.",0.35),
("s06","Iraq, 2008. At night, she helps wire a whole building.",0.25),
("s07","So that other people's voices can get through.",0.45),
("s08","She finishes college, runs two gyms, and signs up again.",0.3),
("s09","Air National Guard.",0.4),
("s10","Afghanistan, 2013. She's a gunner.",0.4),
("s11","August 10. They're parked beside a road.",1.6),
("s12","She remembers the blast, and the smoke.",0.35),
("s13","I'm OK, she says. I'm OK.",0.4),
("s14","Then she's told to call home. What do you tell your father?",0.45),
("s15","He's at the movies.",0.5),
("s16","She's OK, she says. But she has to go to the hospital.",0.45),
("s17","A brain injury. A week of rest. She wants to be with her crew.",0.4),
("s18","In September, they lose one of their own. TJ Lobraico.",0.55),
("s20","October 18. A motorcycle rides up and down the road.",0.35),
("s20b","Then, it drives into the truck called Charlie.",1.35),
("s21","Six are hurt. She is one. Again.",0.45),
("s22","Home again. Two Purple Hearts.",0.45),
("s23","Then, on a parkway, something shines by the road.",1.2),
("s24","And she's back there.",0.7),
("s25","Even a child's balloon can do it.",0.7),
("s26","She lands her dream job, in pro basketball.",0.35),
("s27","Now she has something new to tell herself.",0.4),
("s28","Not that she's OK. That she's home.",0.9),
]
T={}
