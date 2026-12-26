"""Walter Kaczmarek: a short straw, a flag, three men face to face, and a seat at the front."""
import random
from lp import *
SLUG='kaczmarek'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.17
SAY={'Kaczmarek':'Kazmarek','Hue':'Hway','1968':'nineteen sixty-eight','Coca-Cola':'Coca Cola'}
L=[
("s01","Walter picks first. It's the short straw.",0.35),
("s02","So his squad goes in first.",0.35),
("s03","Into a building held by the enemy.",0.6),
("s04","Walter Kaczmarek. A gunsmith from a small town.",0.35),
("s05","The Army offers him Germany. He joins the Marines.",0.5),
("s06","February 1968. Hue, Vietnam.",0.35),
("s07","The enemy has a headquarters here. Marines call it the Capitol.",0.35),
("s08","And high over its courtyard flies the enemy's flag.",0.5),
("s09","A big gun fires, to help them.",0.75),
("s10","The backblast knocks Walter out.",1.0),
("s11","He gets up. And he goes in, on point.",0.4),
("s12","Office by office. Hallway by hallway.",0.4),
("s13","But will he ever reach that flag?",0.6),
("s14","He does. He and another Marine pull it down.",0.6),
("s15","There's no food, and no water. So they cook captured rice, in beer and Coca-Cola.",0.5),
("s16","Then a grenade comes in. An American one, stolen.",1.0),
("s17","He's hit. In that city, his whole platoon is killed or wounded.",0.7),
("s18","Walter heals. And he goes back.",0.4),
("s19","He's last in the line, when he meets three enemy soldiers. Face to face.",0.5),
("s20","He's still fighting, when he hears a mortar.",1.8),
("s21","It breaks his shoulder blade, and three ribs.",0.45),
("s22","But a gifted surgeon gets his case.",0.6),
("s23","He flies home with a Bronze Star, and two Purple Hearts.",0.4),
("s24","At the airport, a ticket agent sees them.",0.5),
("s25","He was first through the door.",0.4),
("s26","Now, he's in first class.",1.2),
]
T={'s01':(0,2)}
