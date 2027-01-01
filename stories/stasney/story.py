"""Cole Stasney: a door closes, a door opens, and an hour between them is gone."""
import random
from lp import *
SLUG='stasney'; FPS=30; END=75.0; PCT=67; REAL=True
VOICE='am_michael'; SPEED=1.19
SAY={'2010':'twenty ten','500-pound':'five-hundred-pound','Stasney':'Stazny','Doohen':'Doo-en','Ghazni':'Gahz-nee','Bagram':'Bah-grahm','Io':'Eye-oh'}
L=[
("s01","He shuts the truck door, and sits down.",0.3),
("s02","Next thing he knows, he's upside down, and he can't breathe.",0.45),
("s03","The hour in between is gone.",0.75),
("s04","Specialist Cole Stasney, Vermont National Guard.",0.35),
("s05","May 1, 2010. Highway 1, Afghanistan.",0.35),
("s06","Four trucks, heading back from a mission. His is the third.",0.45),
("s08","The bomb weighs 500 pounds.",1.25),
("s09","The truck flips. Twice.",1.05),
("s10","It lands in a ditch, facing the wrong way.",0.4),
("s11","Behind it, rockets set the fourth truck on fire.",0.5),
("s12","Cole knows none of this. He just wakes up.",0.45),
("s13","Feet above his head. Body armor against his throat.",0.4),
("s14","The gunner's legs aren't moving.",0.45),
("s15","His seat belt is locked. He screams for help.",0.45),
("s16","But everyone in here is hurt. So who's coming?",0.55),
("s17","The man hanging above him. His team leader, Sergeant Doohen.",0.4),
("s18","There's a deep cut in his head. He gets himself loose.",0.45),
("s19","Then he cuts Cole free.",1.45),
("s20","Air.",1.05),
("s21","Then their platoon gets the door open.",0.4),
("s22","They all crawl out alive. Even the gunner.",0.45),
("s23","Helicopters take the wounded to Bagram.",0.4),
("s24","Cole has a brain injury. That hour never comes back.",0.45),
("s25","Two years later, a shelter animal joins him. Her name is Io.",0.35),
("s26","She's always there when he needs her, he says.",0.55),
("s27","One door closed. One door opened.",0.35),
("s28","And in between, somebody cut him loose.",1.3),
]
T={}
