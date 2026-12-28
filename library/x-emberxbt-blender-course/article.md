# Claude Opus 5.6 + Blender: The Full Course (8 Builds, Every Prompt)



Fuente: https://x.com/Emberxbt/status/2135430106822717726 (artículo de X, 22-dic-2026), bajado con api.fxtwitter.com. Copia local de referencia.



8 things people are building in 3D right now, the prompts to make your own, and what each one costs in time. Save it before you open Blender.

By @emberxbt

Opus 5.6 came out on December 21. A day later my feed was full of 3D: a dessert commercial, a rally car, a forest seen through the eyes of a squirrel.

The squirrel one is 2,479 lines of Python. Daniel Zambrini says there was no video model, no downloaded assets and no recorded sound. Claude worked on it for 10 hours and 40 minutes:

[post citado: https://x.com/i/status/2135352552531108343]

You don't need ten hours or a computer science degree to start. You need Blender, which is free, Claude, and prompts that tell it what "good" means.

This course gives you those prompts. Pick one build, copy, change the words in [brackets].

## The course on one screen

```
IDEA      one sentence
  │
  ▼
CARD      size, reference, camera, checks
  │
  ▼
CLAUDE    writes Python, Blender runs it
  │
  ▼
CHECK     script → render → you
  │
  ├─ wrong ──▶ fix, 2 rounds max
  ▼
PUSH      one prompt that lifts the look
  │
  ▼
SHIP      picture, video, game or print
```

- Connect Claude to Blender once. It takes one evening at most.

- Fill in a short card before every build, so Claude doesn't have to guess.

- Decide who checks each thing: a script, a render or you.

- Start with build 1. Films and games come later.

## Connect it once

There are two ways to work, and they suit different jobs.

```
LIVE        Claude ⇄ open Blender window
            you watch and interrupt
            good for: learning, small fixes

BACKGROUND  Claude Code → script → Blender
            no window, runs while you sleep
            good for: films, long renders
```

Live. Blender Lab, part of the Blender project, makes an official connector. You need Blender 5.1 or newer.

- In the Claude desktop app, add Blender from the connectors directory.

- Open blender.org/lab/mcp-server and drag the add-on into Blender.

- Drag it in a second time. The first drop adds the repository, the second installs the add-on.

- In Blender, open Edit > Preferences > Add-ons, find the MCP add-on and start its server.

- Send the test below

```
Look at the open Blender file. Change nothing.
Tell me the Blender version and list every object.
```

A new file has a cube, a camera and a light. If Claude names them, you're connected.

Background. Install Blender, open Claude Code in an empty folder and ask for a script. This is the command it will run:

```
blender -b --factory-startup -P build.py
```

Before you connect anything: Blender's own page warns that the connector runs AI-written code "without any guards in place." Blender recommends a virtual machine or a computer without sensitive data. At minimum, work on a copy of your file.

Then give Claude the house rules. Paste them into the chat, or save them as CLAUDE.md:

```
# 3D rules
- 1 unit = 1 metre. Z is up.
- Name every object. No Cube.003.
- Change only what I ask for.
- Save a new version before each big step.
- After each step, render a small preview,
  open it and tell me what looks wrong.
- Two fix rounds, then stop and show me.
- If a Python call fails, search the Blender 5
  docs. Don't guess from old tutorials.
```

Leave effort on medium, the default, for single objects. Raise it for films and big scenes.

## The one rule: decide who checks it

Every request has something that can go wrong. Before you send it, decide who will notice.

```
Can you count or measure it?
  → SCRIPT    size, gaps, names, frames

Can you see it in one picture?
  → RENDER    light, colour, framing

Do you have to feel it?
  → YOU       timing, mood, taste

```

Take a chair that hangs 3 cm above the floor. From the front it looks fine. The moment the camera moves, everyone sees it.

A script finds that gap in a second. Use this after every build:

```
Write check.py for this scene and run it.
Report PASS or FAIL with the real number:

- gap between each object and what it stands on
- objects that cut into each other
- real size against the size I asked for
- everything important is inside the camera view
- meshes with no material
- default names like Cube or Sphere.001

Fix nothing until I've seen the list.
```

Motion is the opposite. Anthropic's own guide to Opus 5.6 says a person still has to look at an animation to know if it's right.

## The card: fill this in first

Most weak results come from a prompt that names the object and nothing else. Fill in six lines and Claude has much less to invent.

```
WHAT      [a glass perfume bottle on wet stone]
SIZE      [bottle is 11 cm tall]
LOOKS     [attached photo: match light, not shape]
CAMERA    [close, 90 mm, slightly below]
CHECKS    [bottle touches stone, label readable]
STOP      [one still, two fix rounds, then ask]

Before you build, tell me what is missing
or unclear on this card. Then wait.
```

With the last two lines, Claude asks its questions before it spends an hour on the wrong thing.

Every build below has two prompts. Build gets you a solid first version. Push makes it look expensive.

## Build 1. A ten-second commercial

Start here. One object, one light, one move.

Dhruv Saroha posted this dessert shot with the words "Claude + Blender + 6 minutes." The post doesn't say what the six minutes include, but look at the sauce:

[post citado: https://x.com/i/status/2135275965295308849]

Food and drinks look best lit from behind. Light passes through the liquid and catches the edges.

```
WINDOW  big, soft, behind
           │
           ▼
CARD ──▶ DESSERT
white      ▲
bounce     │
        CAMERA  90 mm, low
```

Build

```
Make a 10-second commercial shot of [dessert].

Set: one plate on a dark steel table, nothing else.
Light: one big soft window behind the plate,
a white card on the left to fill the shadows.
Camera: 90 mm, low, very slow push-in.
Action: [chocolate sauce] pours in from the top,
lands in the centre, then runs down the sides.

Fake the pour with animated geometry first.
Use a fluid simulation only if that looks wrong,
and tell me how much longer it will take.

Show me 4 stills from the clip before rendering it.
```

Push

```
Compare the still with a real food photo.
Add what a camera would catch: tiny crumbs,
uneven edges, a wet shine, fingerprints on steel,
shallow focus. Keep the composition.
Show before and after side by side.
```

The same card works for perfume, sneakers, headphones or a can of soda.

## Build 2. A house from a drawing

Dan Fein, who works at Anthropic, turned blueprints from the family business into a 3D house:

[post citado: https://x.com/i/status/2135098550564348191]

That one was made with Claude 3D Builds, which runs inside Claude. Use Blender when you want sunlight, furniture and a camera walking through the door.

```
blueprint
    │  read the numbers
    ▼
room table  ◀── you correct it here
    │
    ▼
walls → openings → roof → furniture
    │
    ▼
sun by date and hour → walkthrough
```

Build

```
Attached: a floor plan of [my flat].

First make a table: room, width, length, doors,
windows. Copy only numbers that are on the plan.
Mark anything unreadable with a question mark.
Wait for my corrections.

Then build it: walls [2.7 m] high, real openings,
simple furniture at real size.
Finish by measuring every room in Blender and
showing plan size next to built size.
```

Push

```
Put the house at [city], facing [south-west].
Render the living room at 8:00, 13:00 and 18:00
on [21 June]. Same camera, same exposure.
Then a 15-second walk from the door to the window
at eye height, 1.6 m, no sudden turns.
```

Three renders at three hours answer a question no floor plan can: where the sun lands in your living room.

## Build 3. A room that looks filmed

Rez posted a one-minute first-person video of an ordinary room. By his account, it was built entirely in Blender:

[post citado: https://x.com/i/status/2135379666839933154]

Rooms like this work because they're a little messy, and because the camera moves like a person is holding it.

```
CLEAN 3D              FILMED
────────────────────  ────────────────────
perfect edges         worn corners
one flat white wall   patches, faint marks
objects on a grid     things left lying around
smooth camera         breathing, small steps
everything in focus   focus arrives late
```

Build

```
Build a lived-in [living room], 5 x 4 m,
seen by a person who just walked in.

Light: late sun through one window, no lamps.
Objects: 25 things that say who lives here.
Write the list first and let me edit it.
Place them the way people leave things.

Camera: 24 mm, 1.6 m high, handheld.
Walk in, look left, stop at the window.
Length: 12 seconds at 24 fps.
```

Push

```
This still looks like 3D. Find the 5 reasons,
most obvious first. Check edges, repeated
textures, exposure, camera motion and clutter.
Fix them one at a time and show me each step.
```

## Build 4. Darkness, fog and one light

Darkness is kind to beginners. It hides simple models, and one good light carries the whole picture. Avenox shared this one, made with Blender and ElevenLabs:

[post citado: https://x.com/i/status/2135226062032498837]

Build

```
A [forest path] at night, 20 seconds.

The only light is a torch held next to the camera.
It reaches about 8 metres, then fog takes over.
Build detail only where the torch can reach.
Beyond that, use dark simple shapes.

At second 14, something [reflective] shows up
at the edge of the light. Don't explain it.

Give me a brightness check: the darkest areas
must still be readable on a phone screen.
```

Push

```
Keep the scene. Change only light and air.
Give me 3 versions in the same frame:
1. cold moonlight, thin fog
2. sodium street lamp, light rain
3. first minutes of dawn, heavy mist
Label each one and tell me what you changed.
```

That second prompt is the cheapest trick in the course. The geometry stays, so you get three moods from one build.

## Build 5. A place that no longer exists

In 1915, San Francisco built a whole city of palaces for a world's fair, and then tore most of it down. People called it the Jewel City. Higgsfield gave Opus 5.6 old photographs and the original site plan, and got it back in Blender:

[post citado: https://x.com/i/status/2135388013635227891]

Higgsfield sells AI tools, so this is a showcase. The method works for something much smaller: a grandparents' house, a closed cafe, the street you grew up on.

```
OLD PHOTOS   what can we really see?
    ▼
ONE SIZE     a door, a person, a car
    ▼
PLAN         where does each thing stand?
    ▼
MODEL        sure: build it. unsure: pink
    ▼
SAME ANGLE   photo and render, side by side
```

Build

```
Attached: [4 old photos of my grandparents' house],
taken around [1965].

Don't build yet. First write down:
- what you can see clearly in each photo
- what you are guessing
- one object with a known size, for scale
Wait for my corrections.

Then build it. Colour every guessed part pink.
Put a camera where the first photographer stood
and render the same view.
```

Push

```
Put the old photo and the render side by side.
List the 5 biggest differences. Check roof angle,
window spacing, trees, shadows and distances.
Fix them.

Then replace the pink with your best guess and
keep a list of everything that was guessed.
Finish with a slow walk around it at sunset.
```

The pink parts keep you honest. Show the pink version to someone who remembers the place, and they'll tell you what was really there.

## Build 6. Something that falls apart

Adil Alimzhanov spent 6 hours and 151 million tokens on a demolition game made with Opus 5.6, Higgsfield, Blender and Unreal Engine. It has 36,623 pieces held together by 128,102 breakable joints:

[post citado: https://x.com/i/status/2135131690951712842]

Adil's profile carries a Higgsfield badge, so this is a showcase too. You don't need 36,000 pieces. A dozen plates and one good hit are enough for a clip people watch twice.

```
INTACT      whole object, real size
   ▼
CRACKS      pieces hidden inside, 20 is plenty
   ▼
WEIGHT      glass is light, concrete is heavy
   ▼
HIT         what, where, how fast
   ▼
BAKE        save the motion before rendering

```

Build

```
Make a 6-second shot: [a bowling ball hits
a stack of 12 porcelain plates].

Use Blender's rigid body physics.
Break each plate into about 20 pieces that stay
together until the hit.
Real weights: [ball 6 kg, plate 400 g].

First show me a gray preview of the motion.
Check with numbers: nothing moves before the hit,
no piece falls through the floor, no piece flies
off faster than the ball.
```

Push

```
Keep the same hit. Slow time to 20% at the moment
of contact, then return to normal speed.
Bake the motion so it can't change any more.

Now add what sells the hit: fine dust, tiny
chips, a short camera shake, porcelain sound.
Show me 6 frames around the hit before you
render the clip.

```

Baking saves the simulation to disk. Skip it, and a small change can give you a different crash every time.

## Build 7. A scene you can play

Matthew built a rally car scene and says Claude made every 3D model in it. It took 5 hours and 8% of a weekly limit at max effort, and it's playable:

[post citado: https://x.com/i/status/2135180140103790744]

A film can take a minute per frame. A game at 60 fps gets about 16 milliseconds. Tell Claude which one you're making in the first line.

```
BLENDER                BROWSER
─────────────────────  ─────────────────────
models, simple shapes  controls, camera
baked textures    ──▶  sound, rules, score
GLB file               60 fps on a laptop
```

Build

```
This is a real-time browser game, not a film.
Target: 60 fps on a normal laptop.

Idea: [drive a tiny van through a desk at night].
Make the models in Blender, export GLB, run them
in three.js. Bake procedural textures to images,
because they don't survive the export.

First version: one vehicle, one small level,
arrow keys, no menus. Time: about 60 minutes.
Print triangles, texture size and real fps.
```

Push

```
Play it yourself for 2 minutes in the browser.
Write down where you got stuck, what felt slow
and what felt good. Improve the driving feel
first: weight, grip, camera lag, engine sound.
Leave graphics alone in this round.

```

## Build 8. Something you can hold

For real objects, Claude 3D Builds is usually the shorter road. It's in beta on Pro, Max and Ultra, and it exports files for 3D printers and CAD programs.

Aneri asked for a laptop stand. Claude simulated it with three devices docked, found that it could tip over, and added a weighted base:

[post citado: https://x.com/i/status/2135104672897827060]

```
BLENDER         3D BUILDS
──────────────  ──────────────────
how it looks    how it fits
light, motion   strength, balance
image, video    STL, 3MF, STEP
```

Build

```
Design [a wall hook for two bike helmets].

Real sizes: [helmet 30 x 22 cm, 350 g each].
Printer: [22 x 22 cm bed, PLA].
It must print without supports, or tell me why
it can't.

Show me 3 different ideas as simple shapes first.
I choose one. Then test it with double the load
and show me the weakest spot.
```

Push

```
Before I print this, try to prove it will fail.
Check wall thickness, thin tips, open edges,
screw access and which way the layers run.
Give me a small test piece that prints fast
and checks the most risky fit.

```

Stress results from a simulation are estimates. Don't trust a first print with anything heavy or anything above your head.

## What it really costs

These are the authors' own numbers from their posts. I haven't verified them.

```
BUILD            TIME      THEY ALSO SAY
───────────────  ────────  ────────────────────
Dessert shot     6 min     no details given
Floating house   40 min    about $12
Rally scene      5 h       8% of a weekly limit
Demolition game  6 h       151M tokens
City             10 h      148M tokens
Squirrel film    10 h 40   max effort
```

The floating house comes from a side-by-side test. Its author preferred the Opus result, but GPT-6.3 Astra finished in 22 minutes for about $4.

The city is the most viral of the six, and it has a catch:

[post citado: https://x.com/i/status/2135136532034093296]

X readers added a note: it's promotional content from Higgsfield's head of product, and the clip is a pre-rendered animation, not a playable game. It's still an impressive scene. Read the small print before you compare your first evening with someone's launch video.

For your own clips, do the render math before you start:

```
seconds of video × 24 × seconds per frame

10 s of video,  12 s a frame  =  48 min
30 s of video,  12 s a frame  =  2 h 24 min
60 s of video,  60 s a frame  =  24 h
```

Save the final as separate images and join them later. If the computer crashes at frame 700, you still have 699.

```
blender -b scene.blend -o //frames/f_ -a
```

## When it breaks

```
Claude can't see Blender
  → restart the server in the add-on

script fails on animation code
  → "search the Blender 5 docs first"

things float or overlap
  → run check.py, fix by numbers

it looks like plastic
  → add wear, uneven edges, softer light

black picture
  → ask which camera and lights are active

render takes all night
  → smaller size, fewer samples, EEVEE first

fixes keep breaking other things
  → go back one version, ask for one change

website model lost its texture
  → bake it to an image before export
```

What to expect. Realistic hands and faces are still hard. So is clean topology, which matters if someone else will edit or animate your model. In a benchmark from October, 13 AI agents kept producing floating objects and distorted details. Opus 5.6 came out later and wasn't in that test, so check your own scenes.

## Cheat sheet

```
CONNECT   live to learn, background for films
CARD      what, size, looks, camera, checks, stop
CHECK     count it → script
          see it   → render
          feel it  → you

1 AD      light from behind, one slow move
2 HOUSE   table of sizes before walls
3 ROOM    25 objects, handheld camera
4 NIGHT   one light, fog, 3 moods
5 PAST    one known size, guesses in pink
6 CRASH   few pieces, bake before render
7 GAME    60 fps, bake, play it yourself
8 PRINT   3D Builds, try to break it

ALWAYS    work on a copy, 2 rounds, then look
```

Pick build 1 or build 4 tonight. Both need one object or one light, and you'll have something worth posting before you go to bed.

When you do, post the first version next to the last one. I'd like to see how far two rounds took you.

Follow me if you want the next course as soon as a new model lands.

## Sources

- Introducing Claude Opus 5.6 and Sonnet 5.6 (Anthropic)

- Getting the most out of Opus 5.6 (Claude blog)

- Blender MCP server (Blender Lab)

- Blender connector for Claude

- Get started with Claude 3D Builds

- Blender command line manual

- BlenderWorld benchmark