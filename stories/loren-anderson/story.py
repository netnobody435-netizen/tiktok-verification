"""Loren Anderson: the aisle. A chapel at night, a camp gate, a church by day."""
import random
from lp import *
SLUG='loren-anderson'; FPS=30; END=75.0; PCT=67
VOICE='am_michael'; SPEED=1.16
SAY={'1945':'nineteen forty-five','1946':'nineteen forty-six','Neuendorf':'Noyen-dorf','Ohrdruf':'Ohr-droof','Loren':'Loren'}
L=[
("s01","Midnight. He's lying under a church pew.",0.25),
("s02","The enemy is outside.",0.3),
("s03","And a shell is coming down the aisle.",0.5),
("s04","Loren Anderson was a farm boy from Ohio, drafted out of high school.",0.3),
("s06","He sailed on the Queen Elizabeth, and joined Patton's army.",0.4),
("s07","Early 1945. Neuendorf, Germany.",0.3),
("s08","He's at the head of a night patrol when the Germans open fire.",0.3),
("s10","There's a little chapel. They run for it.",0.35),
("s11","They block the door. Loren and a buddy crawl under two pews.",0.25),
("s12","Others take cover by the altar.",0.4),
("s13","Then the shell comes in. Past Loren, into the altar.",1.05),
("s14","Next come the grenades.",0.95),
("s15","His helmet takes most of it. His glasses are gone.",0.45),
("s16","But he's alive.",0.45),
("s17","Three weeks in a hospital. Then back to the front.",0.35),
("s18","And the war has one more place to show him.",0.5),
("s19","Ohrdruf. The first Nazi camp freed by American troops.",0.35),
("s20","Eisenhower orders nearby units to go and see it.",0.4),
("s21","Loren walks in. Decades later, he still remembered the smell.",0.75),
("s22","The war ends. He helps send other soldiers home.",0.3),
("s23","In February 1946, it's his turn.",0.35),
("s24","He goes to college, meets his wife, and they leave for Guatemala.",0.3),
("s25","As missionaries, for decades.",0.35),
("s26","The Army, he said, just delayed him a little.",0.4),
("s27","He once hid from the war in a chapel.",0.35),
("s28","When it was over, he went back to church.",1.35),
]
T={}
