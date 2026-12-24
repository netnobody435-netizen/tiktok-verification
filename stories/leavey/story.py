"""Megan Leavey and Rex: the film follows a leash. Dog, leash and desert models are in this file."""
import random
from lp import *
SLUG='leavey'; FPS=30; END=72; PCT=67
VOICE='am_michael'; SPEED=1.08
SAY={'Leavey':'Leevy','2005':'two thousand five','2006':'two thousand six','2007':'two thousand seven','2012':'twenty twelve','September 4th':'September fourth','April 6th':'April sixth','20,000':'twenty thousand','Ramadi':'Ramahdee'}
L=[
("s01","A bomb just knocked her out.",0.2),
("s01","She comes to, and pulls on the leash.",0.25),
("s01","Is her dog still there?",0.4),
("s02","His name is Rex.",0.25),
("s03","Hers is Megan Leavey, a Marine from New York.",0.3),
("s04","Rex finds bombs. By smell.",0.25),
("s05","So they walk in front of everyone.",0.3),
("s07","Two tours in Iraq. More than a hundred missions.",0.35),
("s08","She keeps his leash clipped to her vest.",0.4),
("s09","September 4th, 2006. A farm road outside Ramadi.",0.3),
("s10","On a roof, someone is watching.",0.25),
("s11","That white boulder marks the spot.",1.35),
("s12","It throws them both through the air.",1.1),
("s13","She wakes up. She pulls.",1.4),
("s13","And he's there.",0.6),
("s14","They're the only dog team out there. So they keep working.",0.3),
("s15","Then she's flown to a hospital. Rex stays behind.",0.3),
("s16","Back in California, they heal together.",0.35),
("s17","In 2007, she leaves the Marines. She asks to take Rex home.",0.25),
("s18","The answer is no.",0.3),
("s18","He can still work.",0.4),
("s19","Four years go by.",0.5),
("s20","Then his face is paralyzed. His working days are over.",0.3),
("s21","She asks again. More than 20,000 people sign for her.",0.4),
("s22","April 6th, 2012.",1.0),
("s23","He's hers.",0.7),
("s24","In New York, Rex sees snow for the first time.",0.35),
("s25","They had eight months.",0.5),
("s26","A bomb. A rule. Four years.",0.3),
("s26","And he was still on the other end.",1.2),
]
T={}
