"""Vincent Palmieri Jr.: a tank, a bunker, a bank, and then no shelter at all."""
from lp import *
SLUG='palmieri'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.17
SAY={'Palmieri':'Palmyairy','700':'seven hundred','84':'eighty-four','July 2nd':'July second','1966':'nineteen sixty-six','1967':'nineteen sixty-seven','Quang Tri':'Kwang Tree','Con Thien':'Con Tee-en'}
L=[
("s01","This bunker is about to take a direct hit.",0.35),
("s02","Vincent is inside.",0.35),
("s03","And he's already been wounded once.",0.6),
("s04","Vincent Palmieri. His brother and two cousins fought in Korea.",0.3),
("s05","In January 1966, he follows them, into the Marines.",0.4),
("s06","His battalion has a nickname. The Walking Dead.",0.55),
("s07","March 1967. Quang Tri, Vietnam.",0.3),
("s08","He's out in front, walking behind a tank.",0.35),
("s09","It looks like good cover.",0.7),
("s10","Shrapnel hits him in the neck.",1.0),
("s11","He lives. And by July, he's on a hill called Con Thien.",0.35),
("s12","In English, the Hill of Angels.",0.45),
("s13","On July 2nd alone, more than 700 shells hit his battalion.",0.4),
("s14","84 Marines are dead.",0.8),
("s15","So they live under timber, earth and sandbags.",0.4),
("s16","But how much can a bunker take?",0.6),
("s17","Early that month, the enemy is trying to break through.",0.4),
("s18","Then it comes. Straight into the bunker.",1.7),
("s19","He's hit in the arm, the back and the hip.",0.45),
("s20","But he's alive.",0.6),
("s21","His wounds end his time as a Marine.",0.4),
("s22","So he starts again, in the mailroom of a bank.",0.35),
("s23","And he works his way up, to vice president.",0.5),
("s24","Today, he leads a group of wounded veterans in Las Vegas.",0.35),
("s25","He's helped put up signs, so people remember.",0.6),
("s26","Twice, his cover didn't hold.",0.45),
("s27","Now, he stands out in the open.",1.2),
]
T={'s01':(0,1)}; COUNT_SHOTS=()
