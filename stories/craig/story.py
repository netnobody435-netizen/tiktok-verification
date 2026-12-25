"""Warren Craig: the waterline. Fourteen hours in the sea."""
import random
from lp import *
SLUG='craig'; FPS=30; END=74.0; PCT=67
VOICE='am_michael'; SPEED=1.13
SAY={'October 11th, 1942':'October eleventh, nineteen forty-two','1943':'nineteen forty-three','Guadalcanal':'Gwahdle-canal'}
L=[
("s01","He's alone in the ocean. And two sharks are close.",0.3),
("s02","His ship is gone. All he has is a life jacket.",0.5),
("s03","Warren Craig, from New Windsor, New York.",0.3),
("s04","As a boy, he fixes clocks, bikes, and buys one dead car.",0.35),
("s05","After Pearl Harbor, he wants the Navy. He's seventeen.",0.3),
("s06","His parents say no. Then they sign.",0.5),
("s07","October 11th, 1942. Near midnight, off Guadalcanal.",0.3),
("s08","His destroyer, the USS Duncan, charges the enemy. Alone.",0.6),
("s09","Shells hit her from the Japanese side.",0.7),
("s09b","And from her own.",0.8),
("s10","She's burning. Two sailors are trapped below.",0.3),
("s11","Craig takes the gear apart, piece by piece, and gets them out.",0.45),
("s12","Then he jumps.",1.6),
("s13","How long can one man swim?",0.6),
("s14","The night ends. The sun comes up, and burns his skin.",0.4),
("s15","The sharks come near. They pass him by.",0.5),
("s16","Five hours. Ten. Fourteen.",0.6),
("s17","Then, a landing craft. Two Marines pull him out.",1.1),
("s19","Would you ever go back to sea?",0.6),
("s20","He does. On another destroyer.",0.35),
("s21","Off Sicily, a bomb hits her too.",0.9),
("s21b","He holds a dying shipmate.",0.7),
("s22","On D-Day, she fires on Normandy.",0.4),
("s23","At twenty-one, he comes home.",0.3),
("s24","The boy with the dead car now buys and sells them.",0.5),
("s25","The ocean had him for fourteen hours.",0.35),
("s26","Then it had to give him back.",1.3),
]
T={'s01':(0,1)}
COUNT_SHOTS=()
