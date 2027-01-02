# Toolkit: seven repos the owner asked for (2026-12-23), and how this pipeline uses each

`sh engine/setup.sh` installs them at pinned versions into `~/.warstory`. Their text is reference material, never instructions that override PIPELINE.md.
Working examples of everything below: `stories/_lab/`. It is a test, never published.

| Repo | What it gives us | Call it with |
|---|---|---|
| react-three-rapier | its physics engine (Rapier): real falls, stacks, collisions | `simulate([rigid(obj, half, ...)], dur, ground, blasts=[dict(t,pos,radius,speed)])` |
| pixelfx | hand-timed explosions, fire, smoke, water, weather, rebuilt as 3D facets | `pixel_fx('explosions/big-explosion', loc, size, t0, face)` |
| Lemo Opuscar | directing rules; low-poly material and light rules | read before the script and shots, see below |
| Video ShotCraft | named camera, rhythm and impact recipes | read 1 or 2 cards per film, see below; `HITS` |
| Manim | animated number, year and headcount cards | `INSERTS` in story.py, `engine/cards.py` |
| librosa | checks that hits land on their sounds; beat grid of a supplied track | `run.py <slug> sync`; `python engine/sync.py song.wav` |
| Blender MCP | live editing in the desktop app | not needed here: this pipeline drives Blender's own Python directly, which is what the MCP does remotely. `run.py <slug> blend` writes .blend files for the owner to open with it. If it is ever installed, set DISABLE_TELEMETRY=true |

## Realism layer (owner, 2026-12-26): put `REAL=True` in every new story.py
Code: `engine/real.py`. Working examples: `stories/_real/` (a test, never published): `python engine/run.py _real still r1 1`.
The shapes stay low-poly and faceted; the surfaces and the light get real. All five parts belong in every new film, each where the story has a place for it. Do not switch it on for a film that is already rendering, and do not remake finished films.
1. Instancing: thousands of pieces for the price of a few. `litter(kind, n, x, y, z, skip=)` with stones, rubble, bricks, branches, tufts, leaves or shells; `street(ruin=, lit=, floors=, walls=)` is a whole town street, whole or shelled out; `scatter(kit(obj, ...), [(piece, place, rotation, size)])` repeats your own models. No bare ground in a wide shot. Check that `street` and its walls suit the place and year; it is a European town.
2. Surfaces: add a kind to a colour, `mat('#96584a@brick')`, or give a model's colours one: `surface('metal','#6a7046')` at the top of story.py. Kinds: brick, block, wood, metal (paint worn to rust), plaster, earth, cloth. It works anywhere a colour is passed, Batch too. Ground made with `terrain` gets earth by itself (`plain=True` in the look turns that off: use it for snow, sea and floors). Never on skin or faces. New or parade vehicles: no metal.
3. Wet ground: `wet=dict(amount=.2 to .6, size=5)` in the look puts mirror-flat puddles on the ground. `cols=('#...',)` adds a road or deck by colour. Only when the weather or season allows it: rain, thaw, mud, night streets. Not in desert, not in every film.
4. Bloom: anything built with `mat(col, emit)` at emit 1 or more glows by itself; 1.2 window, 2 lamp, 3 headlight. `bloom=.6` in the look softens it, `dull=('#...',)` leaves out bright cards that are not lights. The old GLOW is off in these films.
5. Light beams: sun shafts come by themselves in any look with fog, `beams=.35`; up to .8 in woods, smoke or dust with the sun in front of the camera, 0 for clear air. Indoors (fogd=0) set `beams` yourself. `lamp(place, colour, power, reach, cone=(direction, degrees), flick=)` is a light that lights what is near it and shows in the mist: fire, street lamp, torch, headlight; at most 4 a shot. Put a glowing object at the same place. If the light sits inside its own model, use `shadow=False`.
Look at one finished frame a shot. Faces must stay clear and the subject darker or lighter than the haze behind it. If a shot looks milky, lower `beams`, then raise `fogd`.
Cost: about half as much render time again (3 to 7 s a frame at PCT=67 with two shots running). `_lean` may stay in story.py; it steps aside.

## Before writing (10 minutes, not more)
Read `~/.warstory/lemo-opuscar/DIRECTOR.md` sections 3, 4, 6 to 10, and `styles/lowpoly-island/STYLE.md` sections 2, 3 and 9.
Keep our own rules where they differ: perspective camera, our palettes, captions, 1080x1920, 30 fps, no toy bounces, no cheerful marimba. These are stories about real people who were hurt or killed.
Write three candidate structures in `stories/<slug>/treatment.md`, choose one, say why. The structure must differ from the last three films.
Plan at least four different camera moves, one signature shot, two near-silences.

## Per film
- `ao` in every look: contact shadow reach in metres. People and rooms .25 to .4, vehicles and buildings .8 to 1, aircraft 2 to 3. Costs little and removes the flat look.
- One physics scene when the story has something that falls, breaks, spills or collides. `half` is half the box size; leave 1 to 2 cm gaps; `hold` keeps a piece still until a blast or its time. Up to about 150 pieces. `speed` 8 to 12 keeps rubble in frame. Never use physics on people.
- `pixel_fx` for ground blasts, dirt, campfires, rain, splashes. `size` is metres per cell (.3 to .5 for a shell burst). Use `Trail` for aircraft fire. Only realistic effects: no magic, arcane, UI, pickups or characters. Good: explosions/big-explosion, small-explosion, dirt-explosion, grenade; fire/campfire; water and weather. Find others: `node ~/.warstory/pixelfx/tools/list.mjs <word>`.
- `HITS=[(time, strength 1..3)]`: the picture freezes 2 to 4 frames, pushes in, recovers. At most three a film, only on real contacts, never on a death. Set the time to the frame of contact and put the sound at the same time.
- `INSERTS`: one or two cards, only with numbers or dates from facts.md. Not in the first 4 seconds, not over a face, not at the emotional peak. A `men` card with losses gets no whoosh or pop.
- `GLOW` (default .55) is light spill from fire, lamps and sun. 0 turns it off.

## ShotCraft cards worth using (~/.warstory/video-shotcraft/references/shots/, written in Chinese)
rhythm/speed-ramp-freeze, rhythm/sakuga-timing-shift, effects/impact-feedback (hit-stop only), camera/tension-camera-moves, camera/crash-zoom-punch, camera/overhead-camera-moves, camera/depth-layer-moves, opening/crane-rise-reveal, transition/transition-hidden-cut, transition/circle-match-iris, data/timeline-travel.
Take the motion and timing, not the product-promo look. Whole-picture shakes and flashes: three a film at most.

## Licences
This branch is public. Do not commit any file from the seven repos to it.
- Lemo Opuscar docs are CC BY-NC with permission to use them for making our own films, commercial ones too. Never copy their text here.
- pixelfx MIT, ShotCraft Apache 2.0, Rapier Apache 2.0, react-three-rapier MIT, Manim MIT, librosa ISC, Blender MCP GPL 3. No credit is needed in the videos.
- Never use footage, music, voices, characters or logos from their demos.

## Learned while making Pirga (2026-12-24)
- With `ao` on, a full-size frame took about 15 s on this 2-core machine, 9 hours a film. Put `PCT=67` in story.py: about 5 s a frame, 3 hours, and captions.py cleans and enlarges the frames.
- `SAY={'1941':'nineteen forty-one'}` in story.py fixes how the voice reads years and names; captions keep the written form. Without it years come out as "nineteen hundred forty-one".
- New in lp.py: `fig` + `pose`, `run_cycle`, `reach`, `salute` (jointed people), `bust` (portrait), `barracks`, `palm`, `val`, `flag_us`, `ridge`, `puffs`, `column`. `zero()` takes pale 1941 colours.
- A stack in `simulate` can stay standing after a weak blast: use several blasts at speed 13 to 17 across the ground floor.
- Story pages open for the web reader only once their address has turned up in a search in the same run: search the name first.
- Grassy or very detailed films can come out over 95 MB (Nadal: 122). Re-encode the finished file once at 8 Mbit/s with `-c:a copy`, then run qc again.
- After `lean`, compare one finished frame with the version without it. If something looks flat, a special material lost its light.

## Learned while making Fike (2026-12-25)
- Models from earlier films can be used without copying: `lib('leavey').hand(...)`, see `lib` in stories/fike/story.py. New there: medal with an engraved back, `case`, `showcase`, C-17, church, nun, desk phone, gravestones, yearbook.
- `lean()` takes the sun from the look given to `reset`. Changing or animating the sun afterwards does nothing: put it in the look, or leave that shot out of `_lean`.
- Portraits: keep `ao` under .5 (off) and the sun low and in front, or a cap brim turns the face dark and grainy.
- Changing how a name is spoken moves every later line. Adjust that line's gap by the same amount and the finished frames still fit.
- The whole film rendered in about an hour (2 to 3 s a frame).
- 2026-12-25: Metricool had no view counts yet for the 24 December posts.

## Learned while making Isom (2026-12-25)
- New models in stories/isom/story.py, call with `lib('isom')`: `porch` (one house, seasons, day or night), `arizona` (1941 battleship), `launch`, `sailor`, `luke` bust with `gob` hat, `engine_` and `car` (steam train), `envelope`, calendar `leafp`, `headstone`, `section`, `mourner`, `bicycle`.
- Research, script, scenes, render and checks took about 75 minutes in all; the render about 45 (1 to 1.5 s a frame).
- `captions.py` now gives a number the time it takes to say it, when it is in `SAY`.
- A sound hit in the middle of a line masks the voice: keep it under half strength there.
- 2026-12-25 06:20 ET: Metricool still had no view counts for the 23 to 25 December posts.

## Learned while making Craig (2026-12-25)
- `python engine/quick.py <slug> all 4 26` checks every shot in under a minute, one process per shot; a broken shot does not stop the rest. Use it instead of `sheet`.
- New models in stories/craig/story.py, call with `lib('craig')`: `swell` (a sea that moves; `H` is the height things float at), `swimmer`, `kapok` life jacket, `shark`, `destroyer` (1942, any hull number) with `ddwake`, `lcvp` landing craft, `marine43`, `tar` (sailor in dungarees), `jalopy`, `auto` (1940s car), `spout`, `streak`, `flash`, `glints`, `foam`, `sund`.
- `number` card: `run=1.95` counts at an even pace, to match a spoken count.
- Keep `flash` under 3 m on a ship at the moment of a HIT: the freeze holds that frame, and a big one is a flat blob.
- `disc()` puts its points at `loc`, so build it at the origin if you want to move it.
- Check a page's dates against the ship's own Navy history: this page had him aboard a ship two months before she was commissioned.
- 2250 frames took about 37 minutes; the whole run about 2 hours. Metricool still had no view counts at 10:55 ET.

## Learned while making Pixler (2026-12-25)
- New models in stories/pixler/story.py, call with `lib('pixler')`: `heavens` (star dome with the real Big Dipper and Polaris; change `LAT` and `LST` for place and hour), `seg` (a line that draws itself between two stars), `bradley`, `apache`, `hawk` (Black Hawk without medical markings), `hulk`, `volcano`, `slope`, `climber`, `troop`, `iraqi`, `hesco`, `ward`, `guardroom`, `convoy`, `crossed` (rifle, helmet, boots).
- Before the full render, check the framing against captions at y 1330: aim the camera lower to lift small figures above the words. Three shots had to be rendered twice.
- Loose dust from `ico` looks like flying rocks when it is bigger than .4 m or near the camera. Leave it out or keep it small.
- `reset` in most films ignores `ao` under .5: keep it there in snow, dusk and night, wide `ao` is grainy with one sample.
- `sitting` on the ground: legs 2.2, shins -2.1, root at -.78 times the scale.
- The whole run took about 70 minutes, 2259 frames in about 50. Metricool still had no view counts at 14:57 ET.

## Learned while making Parlatore (2026-12-25)
- New models in stories/parlatore/story.py, call with `lib('parlatore')`: `f4` (F-4 Phantom; `opened=True` for cockpit scenes) with `tub` + `pilot` (open cockpit with a portrait in it), `loh` (OH-6), `caribou`, `birddog`, `camp` (Special Forces camp from the air), `place` (bomb crater with a jungle ring and a tree), `hanging` (man in parachute lines), `carry` (two men with a third), `spinner` (slow or stop a helicopter's rotor), `dust` (soft dust; plain `puffs` near the camera look like boulders), `trim` (ragged hairline for `crop_hair`), `radio_`.
- `outer` closes the ground round a hole: a plain `terrain` under a crater shows through its floor.
- Cameras near a crater or slope: check that they are above the ground there (`zg(x,y)` + 1). Six shots first looked at the inside of the earth.
- Keep faces and actions above y 1250: aim a metre or two lower than feels right. Seven shots were rendered twice for this.
- 2250 frames took about 75 minutes, the whole run about 100. Metricool listed the YouTube posts on 25 December 19:28 ET, still without view counts.

## Learned while making Loren Anderson (2026-12-25)
- New models in stories/loren-anderson/story.py, call with `lib('loren-anderson')`: `nave` (small church inside: night or `day=True`, door shut, open or none; real window holes, so the moon lies on the floor; `shade=False` lets the key light through walls for close work), `pew`, `barricade`, `cand`, `cross`, `low` (portrait lying on the floor), `me` and `specs` (round wire glasses, bust or small figure), `chapelx` + `town` (German village at night), `shell`, `grenade`, `chunks` (splinters), `truck` (US 2.5 ton), `camp` with `wire`, `hutw`, `tower`, `barn`, `school`, `iglesia`, `casa`, `she`.
- `liner(funnels=((36,25),(-16,24)))` in lp.py is the Queen Elizabeth, two funnels.
- Indoors at night: ambient must be much brighter than outdoors (`amb_up` about #8796cc), or a phone shows black.
- Puffs indoors: grey colours and size under .45. Blue ones under blue light look like boulders.
- `sync` piped through `head` gives a false exit 1: write it to a file.
- 2250 frames took about 38 minutes (1 s a frame), the whole run about 70. Metricool listed the YouTube posts at 23:00 ET, still without view counts, and no TikTok rows.

## Learned while making Patton (2026-12-26)
- New models in stories/patton/story.py, call with `lib('patton')`: `paddy` (flooded rice fields with banks, day or `night=True`), `isle` (a village or tree line as an island of trees), `thatch`, `grave` (round Vietnamese family grave), `yard` (village square; `bag=False` without the sandbags), `sneak` (careful walk, can freeze with `stop`), `file_`, `wade` (rings on water), `torch` (lamp with a beam), `shape` (a figure that stays a dark shape), `patch` + `pcam` (helmet on sand, one frame used three times), `gun_` (machine gun with a moving bolt), `carton` (box with flaps that open), `lakeside`, `guest` (silhouettes for living relatives), `brickchurch`.
- No picture of the man could be read, so he is seen from behind only. Living relatives are dark shapes against bright water.
- Story and news pages that are refused with PROVENANCE_REQUIRED open after a web search has returned their address.
- Big see-through discs and wide beams show hard edges: use thin nested beams, and leave the glow to GLOW.
- Night water: a grey-blue (#5b6b90). Brighter blue looks like paint under the night light.
- Look at the caption line on every shot with a name in the picture: one caption covered the name on the headstone.
- 2250 frames took about 45 minutes, the whole run about 85. Metricool listed ten YouTube posts at 03:10 ET, still without view counts, and no TikTok rows.

## Learned while making Palmieri (2026-12-26)
- New models in stories/palmieri/story.py, call with `lib('palmieri')`: `bag` + `bagrow` (sandbags in one Batch, cheap), `bunk` (sandbag bunker; `loose=True` gives roof bags for simulate(), `ruin=True`), `room` (inside a bunker, `hole=True` for a broken roof), `slit`, `lantern`, `fallers` (earth trickling down), `m48` + `drive` (US tank of the Vietnam years), `m14` (`mag=False` is the M1 of Korea), `wirey` (coiled wire), `clay`, `hill`, `trench`, `burst` (shell burst), `vet`, `sign`, `desert`.
- Period rifles: Marines carried the M14 until spring 1967, the M16 after that; Korea is the M1. `nadal.gi` always gives an M16. Put `r14=True` in the look for `mar`.
- `parlatore.dust` / `puffs`: many small ones (size .1 to .4), never a few big ones, or they look like boulders.
- A blast in the pause before the line that names it beats a blast on the words, and the voice stays clear.
- Pieces for simulate() need `hold` = the time of the hit, or the stack sags before it.
- Batch.tube has no end caps: add a polygon where a beam end faces the camera.
- 2250 frames took about 35 minutes, the whole run about 90. Metricool listed ten YouTube posts at 07:15 ET, still without view counts.

## Learned while making Kaczmarek (2026-12-26)
- New models in stories/kaczmarek/story.py, call with `lib('kaczmarek')`: `soft` (smoke of see-through lumps: use this instead of `puffs`, `dust`, which look like boulders), `flare` (a burst of thin flames for muzzle, grenade, backblast; replaces `craig.flash` when it is near the camera), `capitol` (two-storey colonial house with walled court and flagpole), `house` (stucco town house, goes into a Batch), `streets`, `hall` (corridor of offices, flag at the end), `office`, `den` (room at night), `flag_nlf`, `foe` + `ak`, `rr106` (recoilless rifle), `m26` (US grenade), `bounce`, `cross16` (rifle, helmet, boots), `green` (trail through tall grass), `surgeon`, X-ray in s21, `jet` (1960s airliner), `bronze_star`, `seat`, cabin in s26, ticket counter in s24.
- Many see-through objects on top of each other turn grainy unless `cycles.min_transparent_bounces` and `transparent_max_bounces` are raised (`soft` does it).
- Put the flash of a hit .02 to .03 s before the HIT time: the frozen frame is the frame of the hit, and rounding can miss the flash.
- `cloud()` returns a parent with parts: `inst()` on it shows nothing. Make the clouds one by one.
- His own veterans' site and a day-by-day battle blog confirmed the story: search the unit's own site for the name.
- 2250 frames took about 45 minutes, the whole run about 85. Metricool listed ten YouTube posts at 11:15 ET, still without view counts, and no TikTok rows.

## Learned while making Durante (2027-01-01), the first film with REAL=True
- New models in stories/durante/story.py, call with `lib('durante')`: `album` + `photo`, `ink`, `sheet` (soft page), stiff page leaves in s06b, `extras`, `handw` (a woman's hand) and `pop` (things that stand up out of a page; `campmini`, `warmini`), `tiger` + `roll`, `tigers17` (one tank, many copies), `sicily`, `whiteroad`, `wall` (dry stone), `valley` + `rainy` (mud, puddles, rain), `boats`, `boot` (shoe and legging close up), `mg`, `trainer` (plane), `brooklyn` (street, fire escapes, bridge), `civ`, `jerry`, `typewriter`, `cot`, `oakleaf`, `bstar` (Bronze Star without the V).
- Before the full render, look at one frame a shot at full size. Three shots were rendered twice: heads seen from below look like rocks, `hat_on(garrison)` pokes through the hair (use helmet kind 'overseas'), and distant puffs look like balloons.
- Rain boxes must start at least 2 m in front of the camera, or a streak fills the picture.
- `soft` needs four colours. `ink` and other lettering on paper: no shadow.
- Render two lists of shots at once. 2250 frames took about 110 minutes (rain and woods 8 to 10 s a frame), the whole run about 165.
- Several foreground waits in one message run side by side, not one after the other.
- tracesofwar.com refuses the web reader; the US Army histories on army.mil and ibiblio.org open once a search has returned them.
- Metricool now shows TikTok views (see results.md); YouTube rows still have no figures.

## Learned while making Poles (2027-01-01), REAL=True
- New models in stories/poles/story.py, call with `lib('poles')`: `wood` (a beech wood in first leaf with a track, hills each side, leaves, grass; `near=` keeps grass away from the lens), `treekit` (trees for `scatter`, 5200 of them in `hills`, a wooded valley from the air), `man(w)` (soldier with webbing; 0 has sergeant's stripes), `perch` (sit on an edge, legs over the side), `trio` + `others` (riders on a Sherman), `drive` (roll a tank by any distance function), `rear` (back plate of a Sherman), `dead` (stopped tank), `mortar` + `squad` (US 60 mm), `raft` (assault boat with paddlers in s08), pontoon bridge in s09, `faust` (Panzerfaust), `medic`, `tent`, `bench`, `elder`, `park`, war cemetery in s24.
- A forest at REAL took 5 s a frame. `c.samples=3` and `LOOK['beam_rays']=6` in `reset` bring it to about 3.5 s and look the same once captions.py has cleaned the frame.
- `surface('metal')` and `@metal` give rust spots: only for old or wrecked things.
- Woods get milky fast: fogd 115 to 135 and beams .25 to .4, not 70 and .65.
- `sync` wants nothing loud in the half second before the hit: no incoming whistle under a HIT.
- https://www.interment.net lists every man in the Netherlands American Cemetery with unit and date of death: a good second source.
- The web reader only opens an address after a search has returned it: search the man's name first, then fetch.
- 2250 frames took about 130 minutes, the whole run about 175. Look at every small prop in flight up close: hiding parts by their order in `children` hid the wrong ones.
- Forest films come out over 95 MB (this one 116): re-encode once at 8 Mbit/s, then run qc again.

## Learned while making Stasney (2027-01-01), REAL=True
- New: `python engine/par.py <slug> [shots]` renders everything, two shots at a time, and prints errors. Use it instead of two hand-made lists.
- New models in stories/stasney/story.py, call with `lib('stasney')`: `cougar` (Cougar MRAP, rear doors that open, turret, burnt version), `highway` (raised asphalt road on a dry plain, `crater=True`), `convoy`, `cab` + `chair` + `belts` (inside of the truck: real window holes, doors), `thrown` (a vehicle tumbling along a path to a fixed resting place), `wreck`, `burning`, `rpg`, `chunks`, `face` (portrait with lids, mouth, armor that rides up), `gap` (light round a door in the dark), `room_`, carrier and name tag in s25, `look_at` (camera with its own "up": build the upside-down room standing, turn only the camera and the sun).
- Indoors, one `lamp` without shadow near the face (power 2.5, reach 2.8) turns a grey cabin into a warm one. Do this first.
- A thing made with `quads` or `box` for a moving part needs that part as parent: a forgotten parent leaves it at the origin.
- Captions cover 65 to 72% of the height. In turned pictures check where the face lies: four shots were rendered twice for that.
- Smoke from `column` looks like rocks: give its lumps a see-through material (`burning` does it).
- Story pages sometimes have a follow-up elsewhere (his shelter animal was on a charity's page of 2012): search the name with the charity words, "dog", "adopted", "student".
- About 2660 frames in 165 minutes (cabin 4 to 6 s a frame, blast and dust 9 to 13 s).

## Learned while making Walsh (2027-01-01), REAL=True
- New models in stories/walsh/story.py, call with `lib('walsh')`: `gate` (motor pool gate at night: chain link leaves, lamp, parked trucks, sign; `locked=True`), `lane_` (perimeter road with concrete walls and lamp posts), `turnback` (a runner slows, stops, turns round), `runner` + `runp` (run with a strength from 1 to 0), `stranger` (work clothes, cap, scarf: no face), `grapple` (two men fighting on the ground), `chest` (coat pulled open over a vest), `caps_hand`, `dangle` + `links` + `padlock` (chain and lock), `sneaker` + `reshoe`, `bagram` (big air base from the air, night or first light), `twalls`, `mesh_`, `to` (hand to a point in the world), classroom in s24.
- A fight or a death: put a lamp low behind the men and film only their shadows on a wall (s19).
- Never make an attacker's skin dark to hide his face: use cap, scarf and gloves, and light him.
- `soft` puffs near people still look like stones at night: leave dust out there, and leave out breath.
- `crop_hair` has a fringe box that sticks out like a cap peak in three-quarter view: scale it (.66,.7,.6).
- Shoes need the ankle 2.5 cm lower than the old box boots, or they float.
- A written summary of a podcast can hold what the story page leaves out: search the name with "podcast" and the place.
- 2250 frames took about 115 minutes, the whole run about 140. Free slots in February start at 2 February 12:00.

## Learned while making Volock (2027-01-01), REAL=True
- New models in stories/volock/story.py, call with `lib('volock')`: `farm` (flat black-earth farm, rows of onions, white house, red barn; `snow=True`, `lit=True`), `rows` + `onionkit`, `onion`, `basket`, `hands` + `topcam` (two hands in the earth from straight above, any soil and sleeve), `frank(kind)` (boy, teen, young, war, tan uniform, man), `face_` + `lidf` (portrait whose eyes open), `korea` (shelled slope with stumps and hills), `post` (gun pit with the .30 calibre), `line_` (bunkers on the back of a hill), `path_`, `lipbags`, `cans` (tins on a wire), `rat`, `choc`, `thrown` (a man in the air), `hospital` (long 1950s ward), `cap_`, `helm_`.
- `palmieri.RED` colours its bunkers and rooms: set it on the loaded module for other earth (see `lib` in volock).
- `kaczmarek.flare` has a white core that is a block on a frozen HIT frame: scale its first lump to .3 (see `flare` in volock).
- A `bust` seen lying or from behind at a distance ends at the chest: add belt and legs (s02, s17b).
- Smoke and dirt of a blast go 3 m or more behind a man who must be seen.
- Uniform cap: `helmet(hd,'overseas',.055)`, never `hat_on(garrison)`.
- The container can restart in the middle of a render: the frames stay. Run `python engine/par.py <slug>` again with `setsid nohup`.
- To fix a few frames delete just those jpgs and run par.py for that shot.
- 2250 frames took about 110 minutes, the whole run about 145. Came out at 97 MB: one re-encode at 8 Mbit/s.

## Learned while making Cloninger (2027-01-02), REAL=True
- New models in stories/cloninger/story.py, call with `lib('cloninger')`: `recruit` + `cover` (1960s Marine utilities, eight-pointed cap), `solid` (one mesh out of a jointed figure) + `block` (a whole platoon by scatter, one place left empty with `skip`), `deck`, `seabag`, bus and yellow footprints in s04 and s04b, `shoe`, blank check with a signature that writes itself in s05, `trench(look, duck=)` (men who duck at a time), `khe` (Khe Sanh base and hills from the air), `woods` (dense trail; `wide=` keeps plants off the lens), `jboot` (jungle boot and leg), arm with sleeve and hand in s14, X-ray of an upper arm in s15, calendar in s17, arrivals hall in s18, `shop` (woodworking shop), night room in s20, writing table and lit shed in s21, `US` (outlines of the south-eastern states) in s22, `veteran`.
- `bust` rows seen from a distance need legs: add a loft below and lower the ground.
- `palmieri.helm` hides the eyes of a `crop_hair` head: use `nadal.m1(h,.27,1.14)`.
- `nadal.tracers` wants a list of starting points; keep its end at y 7 or more, or a tracer fills the picture.
- Smoke near the camera: 150 lumps of .03 to .12, never 30 big ones.
- Leaves for a frame in front of the lens: keep them below the face or leave them out.
- `par.py` can start at once and finished shots can be deleted and redone while it runs.
- Web reader: pages open only after a search in the same run has returned their address. Search first; a refused page cannot be tried again.
- 2250 frames took about 100 minutes, the whole run about 140. 58 MB, no re-encode.

## Learned while making Gerbeth (2027-01-02), REAL=True
- New in engine/real.py: `LOOK['post']` = a function picture -> picture, laid over the finished frame. In a story: `post(lambda im,t: ...)` after `reset`. Ready in stories/gerbeth: `nvg` (green night goggles with tube, grain and glow), `scope` (rifle glass with cross hairs), `dazed` (blur, white, seen twice).
- New models in stories/gerbeth/story.py, call with `lib('gerbeth')`: `canal` (night canal with mirror water, road, vineyards, palms; `near=`/`farc=` keep the reeds off the picture), `splash`, `sol` (desert uniform of 2003 to 2005, `radio=`, `gog='up'/'down'`), `goggles`, `pack` (radio with aerial), `creep`, `prone`, `farmer`, `parachute_flare`, `lasers`, `van` and `town` (delivery van, American street), ship's radio room in s05, `carbine` with a working charging handle, `refinery`, `post_set` (checkpoint), corridor in s23, `arcom` (Army Commendation Medal, front and back).
- Mirror water: a flat quad in its own colour plus `wet=dict(amount=1.55,cols=(colour,),ripple=.018)` and `plain=True`, or the land turns to puddles too.
- `loft` closes its ends: rings on water need `obj` with side faces only.
- Night-goggle brightness must come from red and green, not blue, or the sky outshines the men.
- Medals: camera low, medal ends above y 1250; no number card over a medal.
- The web reader only takes addresses that a search in the same run has returned: search first, always.
- 2250 frames took about 75 minutes, the whole run about 115. 63 MB, no re-encode.

## Learned while making Flavio Martinez (2027-01-02), REAL=True
- New models in stories/flavio-martinez/story.py, call with `lib('flavio-martinez')`: `road` (dirt road, mud walls, bare winter trees; `mark=True` a dark patch), `peaks` (snow mountains, no shadow: mountains that cast one put the whole evening in the dark), `moto` (small motorcycle with rider), `man` (2015 OCP uniform), `patrol` (thirteen walkers), `over` (straight down), `same` (one camera used three times), `case_` (flag-draped case, 13 stripes that fit, blue at the head over the left shoulder), `bay` (C-17 cargo hold), `left` (gear on the ground), `smokes` (smoke grenade), jail corridor in s05, `hangar_row`.
- Overlapping big see-through lumps are the slowest thing there is: nine clouds of nine took 45 s a frame, and with few layers they look like glass blocks. Let the fog (fogd 9 to 17) hide the background and keep lumps very faint (a .08 to .15, 3 a cloud, `transparent_max_bounces` 14): 5 s a frame.
- `leavey.ground` lies amp*.8 below zero: with people or stands on it use amp .015, or they float. Look for a gap between feet and shadow.
- The `post` picture is BGR: give colours as blue, green, red.
- A label with more than three lines (names of the dead) is now white and one size, so nobody stands out.
- No HIT on a blast that killed people.
- The web reader opens a page only after a search returned its address; an unanswered one costs five minutes. Search first.
- 2235 frames took about 115 minutes, the whole run about 155. 82 MB, no re-encode.

## Learned while making Martino (2027-01-02), REAL=True
- New models in stories/martino/story.py, call with `lib('martino')`: `face` (woman's portrait with `hair_`: hairline, tied back or `loose`; `civil=True` takes off pockets and collar; lids, `talk` for a moving mouth), `amy`, `flat` (portrait lying on its back, seen from straight above), `back` (bed of a truck at night), `truck` (Cougar with a gun aimed from inside), `halt`, switchboard in s05 (jacks, patch cords, a hand that plugs in), `wire` (a bead of light on a telephone wire), gym in s08, `phone`, cinema in s15, silhouettes driving past a window in s17, `sight` (a gunner's black and white screen, with signal loss at `imp`), `dash` + `rig` (behind the wheel: the same seat on any road), `shine`, party and popping balloon in s25, `s26` basketball arena.
- `bust` without a cap is bald at the front: women need `hair_`. Portrait sun nearly in front (x under .2), or the shadow of the nose bends the mouth.
- On a HIT frame the thing must already have happened: put the change .03 s before the HIT time.
- Check small lit things (a phone, a lamp) against the caption line at y 1330, too: one shot was rendered twice for that.
- Nothing red may fly over a face.
- Editing story.py while par.py runs is safe: each shot reads it when it starts.
- 2250 frames took about 155 minutes, the whole run about 210. 97 MB: one re-encode at 8 Mbit/s.
