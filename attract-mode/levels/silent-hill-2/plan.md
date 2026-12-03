# PLAN level-silent-hill-2

## Bridge
moment: The opening of Silent Hill 2, as Nir's full beginning broadcast shows it: a mirror in the first room, and the wet surfaces of the town.
job: For each spot of the mirror or wet surface, find which point of the scene sends light that bounces at that spot into the camera.
idea: [[m-mirror-unfold]]
machine: Do it for every lit point, every frame: build the twin world under the surface and draw it through the surface. Real games use flipped copies, screen tricks or ray tracing; all rest on this one mirror rule.

## Checkpoint 1
idea: [[m-mirror-twin]]
reminds:
told-by: lamp and its puddle twin
picture: squared grid, mirror line, lamp, twin, two flipped 3-4-5 triangles
numbers: lamp 3 in front, twin 3 behind, spot 4 along; both distances 5
do: lamp 5 in front, spot 12 along; find both distances
slip: putting the twin on the same side, or measuring the 3 along a slant
new-words: mirror line; twin

## Checkpoint 2
idea: [[m-mirror-unfold]]
reminds: [[m-mirror-twin]]
told-by: wall and the two runners
picture: wall, A, B, three bent paths in grey, the straight line to the twin in colour
numbers: A 3 above, B 3 above, 8 apart; touch at 4 gives 5+5=10; touch under A gives 3+8.54=11.54; touch at 2 gives 3.61+6.71=10.32
do: A 3 above, B 6 above, 12 apart; find the bounce spot and the length
slip: believing the bounce is always halfway; it is halfway only when A and B are equally far from the line
new-words: unfold; bounce spot

## Checkpoint 3
idea: [[m-reach-circle]]
reminds: [[m-mirror-twin]]; [[m-straight-is-shortest]]
told-by: coin and its reach circle
picture: two panels of the same circle: walker from the side, floor from below
numbers: coin 10 away, reach 4, walk 6; coin at height 10, reach 4, lowest point at height 6
do: coin at height 8, reach 4; how high must the detector get, and how many spots on that line detect the coin
slip: walking all the way to the coin; or thinking a coin exactly on the rim is missed (the edge counts)
new-words: reach circle; touch point

## Checkpoint 4
idea: [[m-corner-rule]]
reminds: [[m-reach-circle]]
told-by: one stamp over three corners
picture: grid, one disc, one triangle inside, one corner poking out
numbers: radius 5, corners (4,0), (0,3), (-3,-4): distances 4, 3, 5, covered; swap the last to (4,4): 32 > 25, poking out
do: radius 5, corners (3,4), (-4,3), (0,-5); are they covered?
slip: using two stamps at once ("each corner is under some stamp")
new-words: stamp (disc); dent-free (convex)

## Boss
costume: There is no mirror in the story. The mirror is the half-height line of the triangle; it appears only when you ask how high the soldier must climb to detect the top corner. The reach circle around that corner bottoms out on that line.
close: The shortest sweep is the straight line from the start to the mirror twin of the far corner, cut short by the detector's reach; the only hard part was noticing that the mirror is the half-height line nobody drew.

## Toy
type: mirror-bounce
light: lamp
eye: eye
mirrorLeft: street-left
mirrorRight: street-right
sign: sign
label light: lamp
label eye: eye
label twin: twin lamp
unit: m
task 1: Slide the spot until the light from the lamp reaches the eye.
task 2: Now the twin lamp is shown. Find the spot in one move.
task 3: Press the button. The machine does it for the whole sign.
