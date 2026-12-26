"""Curtis Patton: a night walk without a sound, and the man they had to leave."""
import random
from lp import *
SLUG='patton'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.17
SAY={'2026':'twenty twenty-six','1968':'nineteen sixty-eight','58':'Fifty-eight','75':'seventy-five','26':'twenty-six','4th':'fourth','Hue':'Hway'}
L=[
("s01","Two hundred Americans are sneaking through enemy lines.",0.3),
("s02","One sound could give them away.",0.35),
("s03","And they've had to leave Curtis behind.",0.55),
("s04","Curtis Patton. Drafted, and a staff sergeant at 26.",0.3),
("s05","February 1968, Vietnam. His battalion is trying to reach Hue.",0.3),
("s06","They attack across open ground. Their artillery hasn't arrived.",0.35),
("s07","They take a village. Then they're surrounded.",0.4),
("s08","February 4th. The rockets come at seven.",0.75),
("s09","That day, Curtis is killed.",1.0),
("s10","There's no room on the helicopters for the dead.",0.3),
("s11","So they bury them in the sand, to come back for later.",0.45),
("s12","But how do the others get out?",0.45),
("s13","After dark, they tie down everything that rattles.",0.35),
("s14","They slip through a gap, 75 meters wide.",0.4),
("s15","Then, a machine gun clicks. The scouts freeze.",0.95),
("s16","The gunners are only cleaning it.",0.4),
("s17","Lookouts even light the way. They think it's their own men.",0.4),
("s18","Behind them, the gear they left blows up.",1.05),
("s19","After dawn, they reach a hill. They're out.",0.45),
("s20","Later, Curtis is found, and buried in Virginia.",0.4),
("s21","But his Purple Heart disappears.",0.45),
("s22","58 years go by.",0.45),
("s23","Then someone cleans out an apartment in Dallas.",0.25),
("s24","And there it is. Still in its box.",0.5),
("s25","July 2026. It's handed to his sister.",0.55),
("s26","That night, they had to leave him behind.",0.4),
("s27","Now, the last piece of him is home.",1.3),
]
T={}
