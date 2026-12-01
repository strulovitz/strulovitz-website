# GOLDEN LEVEL A -- PLAN DRAFT (synthesis, for Nir's approval)

STATUS. A synthesis of the three Stage 2 plans, built on Claude's full solution
and coverage, with Gemini's discovery language and GPT's pacing. It is NOT a
Level card and NOT final: the vault cards and the Level tools do not exist yet,
and the game is not named. It is the one golden Level, not three versions.

GAME: NIR'S GAME -- TO BE NAMED.
The moment must be a single-player PC game with a visible flat reflection
(wet street, still water, a mirror, a billiard cushion) that needs no skill to
reach. The exact game and frame are Nir's to choose (AM-LAW 2). The Bridge
below is written for that kind of moment and is finalised when he names it.

--------------------------------------------------------------------------------
BRIDGE
--------------------------------------------------------------------------------
moment: A lit object above a flat shiny surface (a lamp or sign above a wet
  street, still water, a mirror, or a billiard cushion); its upside-down image
  is visible in the surface and moves as the camera moves.
job: For each spot of the surface, find which point of the scene sends light
  that bounces at that spot into the eye.
idea: Mirror twin / unfold the bounce: reflect the object (or the eye) to the
  other side of the surface, and the straight line to the twin crosses the
  surface at the bounce spot, with equal angles.
machine: Do it for every lit point, every frame: build the twin world under
  the surface and draw it through the surface. Real games use flipped copies,
  screen tricks or ray tracing; all rest on this one mirror rule.

--------------------------------------------------------------------------------
CHECKPOINT 1 -- MIRROR TWIN
--------------------------------------------------------------------------------
idea: A point and its mirror twin are equally far from every point of the
  mirror line.
reminds: (none; first Level)
told-by: lamp and its puddle twin
picture: squared grid, mirror line, lamp, twin, two flipped 3-4-5 triangles
numbers: lamp 3 in front, twin 3 behind, spot 4 along; both distances 5. Do:
  lamp 5 in front, spot 12 along; both distances 13.
do: lamp 5 in front, spot 12 along; find both distances.
slip: putting the twin on the same side, or measuring the 3 along a slant.
new-words: mirror line; twin.

--------------------------------------------------------------------------------
CHECKPOINT 2 -- MIRROR UNFOLD (THE HEADLINE)
--------------------------------------------------------------------------------
idea: The shortest path that touches a line and goes on is the straight line
  to the mirror twin, folded back; the crossing point is the bounce spot and
  the two angles are equal.
reminds: mirror twin
told-by: wall and the two runners
picture: wall, A, B, three bent paths in grey, the straight line to the twin
  in colour
numbers: A 3 above the wall, B 3 above, 8 apart; touch at 4 gives 5+5=10;
  touch under A gives 3+8.54=11.54; touch at 2 gives 3.61+6.71=10.32. Do:
  A 3 above, B 6 above, 12 apart; twin line 15, bounce at 4, check 5+10=15;
  touching at 6 gives 15.20.
do: A 3 above, B 6 above, 12 apart; find the bounce spot and the length.
slip: believing the bounce is always halfway; it is halfway only when A and B
  are equally far from the line.
new-words: unfold; bounce spot.

--------------------------------------------------------------------------------
CHECKPOINT 3 -- REACH CIRCLE AND THE HIDDEN LINE
--------------------------------------------------------------------------------
idea: To detect a point you only need to step into the circle around it; the
  nearest point of that circle is straight toward its centre. Seen from a
  floor, the nearest point is the lowest point of the circle. This gives both
  the "stop short" step and the hidden half-height line.
reminds: mirror line; straight is shortest
told-by: coin and its reach circle
picture: two panels of the same circle: walker from the side, floor from below
numbers: coin 10 away, reach 4, walk 6; coin at height 10, reach 4, lowest
  point at height 6. Do: coin at height 8, reach 4; how high must the detector
  get (4), and how many spots on that line detect the coin (one, straight
  below).
do: coin at height 8, reach 4; find the height and the one spot.
slip: walking all the way to the coin; or thinking a coin exactly on the rim
  is missed (the edge counts).
new-words: reach circle; touch point.

--------------------------------------------------------------------------------
CHECKPOINT 4 -- CORNER RULE (COVERAGE)
--------------------------------------------------------------------------------
idea: A round stamp that covers the three corners of a triangle covers all of
  it, because a disc has no dents: the straight join between two covered
  points stays covered. One disc at a time; three corners in three different
  discs proves nothing.
reminds: reach circle
told-by: one stamp over three corners
picture: grid, one disc, one triangle inside, one corner poking out
numbers: radius 5, corners (4,0), (0,3), (-3,-4): distances 4, 3, 5, covered;
  swap the last to (4,4): 32 > 25, poking out. Do: radius 5, corners (3,4),
  (-4,3), (0,-5): all 25, covered.
do: radius 5, corners (3,4), (-4,3), (0,-5); are they covered?
slip: using two stamps at once ("each corner is under some stamp").
new-words: stamp (disc); dent-free (convex).

--------------------------------------------------------------------------------
BOSS
--------------------------------------------------------------------------------
costume: There is no mirror in the story. The mirror is the half-height line
  of the triangle; it appears only when you ask how high the soldier must
  climb to detect the top corner. The reach circle around that corner bottoms
  out on that line.
close: The shortest sweep is the straight line from the start to the mirror
  twin of the far corner, cut short by the detector's reach; the only hard
  part was noticing that the mirror is the half-height line nobody drew.

Route (7 steps, from the full solution):
1. The path must enter the circles around B and C.
2. C's circle sits on the half-height line; the path must reach that line.
3. Getting into B's circle costs at least (distance to B) - h/2.
4. Unfold: twin B' above B at height h; nothing beats the straight line AB',
   which is sqrt(a^2+h^2). The floor is sqrt(a^2+h^2) - h/2.
5. The path A -> M -> N attains it; its mirror twin does B first.
6. Three stamps at K, M, N cover the four small triangles; the helper point L
   gives the third stamp's two-hop bound.
7. Answer: sqrt(a^2+h^2) - h/2 = ((2 sqrt(7) - sqrt(3))/4) a = about 0.89 a.

NUMBERS FOR THE GUIDE (a = 8; whole-number squares)
h^2 = 64 - 16 = 48; r^2 = 12; |AB'|^2 = 64 + 48 = 112; minimum about 7.12.
Coverage squares: |KA|^2 = |KF|^2 = 7 <= 12; |KE|^2 = 3 <= 12;
|ME|^2 = |MD|^2 = 4 <= 12; |MC|^2 = |MF|^2 = 12; |LB|^2 = |LF|^2 = 7;
|LD|^2 = 3; |NL| = sqrt(12) - sqrt(7) about 0.82; |NF| <= 3.46; |ND| <= 2.55.

--------------------------------------------------------------------------------
TOY
--------------------------------------------------------------------------------
Use the existing mirror-bounce toy: slide the bounce spot by hand; watch the
readout fall; the machine shows the twin and the straight line.
Add fixed circles (stamps) for Checkpoint 4 and Boss Step 6; if the current
toy cannot draw fixed circles, a KIT GAP is recorded and the EXPERT decides
whether a small "stamp" toy is needed. Do not build a new solver.
Optional: let the spot leave the line upward, to show that going higher only
adds length.

--------------------------------------------------------------------------------
GUIDE
--------------------------------------------------------------------------------
Working outline: Claude's 28-page outline (pages 1-28), with the 7 Boss steps.
Merge pages only if pacing demands it; never drop the coverage page. Every
picture is a text brief (drawn, still, photo, painted); the line makes the
pictures later.

--------------------------------------------------------------------------------
SOURCES AND CREDITS
--------------------------------------------------------------------------------
Official statement:
  https://www.imo-official.org/assets/documents/problems/1973/1973_eng.pdf
Kalva solution:
  https://prase.cz/kalva/imo/isoln/isoln734.html
Design review (three plans, all credited):
  research/design-review/2026-12-01-golden-level-A-design-review.md
Stage 2 plans:
  research/prompts/answers/2026-12-01-gemini-4-carbon-stage2-A.txt
  research/prompts/answers/2026-12-01-gpt-6.2-astra-stage2-A.txt
  research/prompts/answers/2026-12-01-claude-fable-5.2-stage2-A.txt
The three models are credited for the design review, not as authors of the
Level. The Level is Nir's; the line builds it.

--------------------------------------------------------------------------------
WHAT IS STILL NEEDED
--------------------------------------------------------------------------------
1. Nir names the game (a flat-reflection moment).
2. The line's vault/route/level tools are built (Stage 4), then the problem
   card, route, plan, numbers, Guide, pictures, film, toy and Challenge.
