"""Robert Cloninger: ninety-two men, one gets Hawaii. He is one of the other ninety-one."""
import random
from lp import *
SLUG='cloninger'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.17
SAY={'1967':'nineteen sixty-seven','1968':'nineteen sixty-eight','2026':'twenty twenty-six','Cloninger':'Cloninger','Khe Sanh':'Kay Sahn','Tet':'Tett'}
L=[
("s01","Ninety-two Marines in one training platoon. One of them gets Hawaii.",0.45),
("s02","The other ninety-one get Vietnam.",0.6),
("s03","Robert Cloninger is one of the ninety-one.",0.4),
("s04","He's twenty. He signed up in August 1967.",0.35),
("s05","Like a blank check, he says, with your life on the line.",0.5),
("s06","1968. The Tet Offensive. Khe Sanh.",0.45),
("s07","Six thousand Americans, surrounded. The siege lasts seventy-seven days.",0.5),
("s08","Then comes the jungle. Thirty, forty days at a time.",0.35),
("s09","Heat. Then monsoon rain. He never takes his boots off.",0.45),
("s10","And he's always waiting for something to happen.",0.45),
("s11","Normally, he says, it did.",0.6),
("s12","An ambush. A grenade, right beside him.",1.6),
("s13","He doesn't even know he's hit.",0.5),
("s14","Then he sees the blood running down his arm.",0.45),
("s15","The metal went down to the bone, close to the nerves.",0.4),
("s16","A field dressing. A helicopter. Thirty days in hospital.",0.7),
("s17","And then? They send him back to the war.",1.3),
("s18","When he does get home, there's no welcome. Kicked to the curb, he says.",0.45),
("s19","He works in insurance. He builds things out of wood.",0.4),
("s20","But he's still on guard. You can ask his wife.",0.5),
("s21","She's the one who sends in his name. She doesn't tell him.",0.45),
("s22","2026. One wounded veteran is picked for North Carolina.",0.5),
("s23","This time, the one is him.",1.6),
]
T={'s01':(0,1)}
