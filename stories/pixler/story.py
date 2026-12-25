"""Ross Pixler: two nights lost, one sky."""
import random
from lp import *
SLUG='pixler'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.12
SAY={'October 30th, 2007':'October thirtieth, two thousand seven','25.':'twenty-five.','Pixler':'Pixler'}
L=[
("s01","Iraq. Two in the morning. He has no weapon.",0.25),
("s02","No armor. No compass. And he's lost.",0.5),
("s03","Lieutenant Ross Pixler, from Phoenix. He's 25.",0.35),
("s04","He's been lost before.",0.45),
("s05","At eighteen, high on a Mexican volcano, he and a friend lose the way.",0.35),
("s06","Three days. Two nights. His friend can't walk anymore.",0.35),
("s07","So Ross finds a way out, and brings back help. In time.",0.5),
("s08","October 30th, 2007. South of Baghdad.",0.3),
("s09","His Bradley leads the patrol.",0.3),
("s10","Under the dust, there's a bomb.",1.5),
("s11","Three of his soldiers are killed.",0.9),
("s12","He's hurt, and dazed. He gets to a radio, and calls in air support.",0.4),
("s13","Hours later, another Bradley takes him out.",0.3),
("s13","It hits a second bomb.",1.1),
("s14","Four days in a hospital.",0.4),
("s15","So how did he end up out there?",0.5),
("s16","He walked out. Without orders.",0.4),
("s17","A helicopter pilot dropped him near his base. But he can't see it.",0.9),
("s18","So he looks up.",0.5),
("s19","The Big Dipper points to the North Star.",0.35),
("s19b","He turns his back on it, and walks south.",0.4),
("s20","Miles. Then, lights.",0.5),
("s21","It's the wrong base.",0.45),
("s22","Iraqi guards hold him at gunpoint. They question him for hours. Then, they make a call.",0.4),
("s23","And a truck takes him back to his platoon.",0.4),
("s24","He receives the Silver Star. Later, he teaches at West Point.",0.5),
("s25","Lost on a mountain, he went back for a friend.",0.35),
("s26","Lost in the dark, he went back to his men.",1.3),
]
T={}
