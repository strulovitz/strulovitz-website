# Real mirror/reflection problems for the golden Level (2026-12-01)

WHAT THIS FILE IS. Four real, published competition problems, each resting on
mirror image / reflection or on the least path, found and checked from the
official PDFs and from The IMO Compendium on 2026-12-01. Nir chooses; this file
only lays out the choice. The full PDFs are kept in the big-files folder (NOT
in Git):
  raw/2026-12-01-imo-1973-official-problems.pdf
  raw/2026-12-01-tot-38-spring-junior-o-level.pdf
  raw/2026-12-01-bamo-2010-problems-solutions.pdf
  raw/2026-12-01-bamo-2011-problems-solutions.pdf

Candidate 0 was found by searching the SOLUTIONS, not the statements: the word
"reflect" is absent from the problem, but the solution uses it. That is the
correct method.

Every statement below is a short quote from the official source, with credit
and the link. Under D86 the solution is settled by two different AI models
solving independently and criticising each other; an official solution, when
one exists, is an extra check. The load limit of Part 02, 2.13 still decides
whether a Boss is usable for an ordinary 14-year-old.

--------------------------------------------------------------------------------
0. IMO 1973, PROBLEM 4 -- FOUND BY SEARCHING THE SOLUTIONS
--------------------------------------------------------------------------------

SOURCE: https://www.imo-official.org/assets/documents/problems/1973/1973_eng.pdf
The official solution/extra check: The IMO Compendium, 2nd ed. (2011), solution
of shortlisted 1973 problem 14, page ~404 (the same problem). Kept locally.

LEVEL: IMO 1973, Problem 4 -- an actual IMO contest problem.

STATEMENT (quoted): "A soldier needs to check on the presence of mines in a
region having the shape of an equilateral triangle. The radius of action of his
detector is equal to half the altitude of the triangle. The soldier leaves from
one vertex of the triangle. What path should he follow in order to travel the
least possible distance and still accomplish his mission?"

WHY IT FITS THE MIRROR LEVEL (and why the search was wrong before)
- The statement never says "reflect". The word is not there.
- The SOLUTION reflects C across the line MN (M, N are midpoints) and then uses
  the straight line / triangle inequality: AD + DC >= AD + DF >= AF. This is
  the same mirror trick as the bounce spot.
- It is a least-path problem: the shortest route that covers the triangle.
- A game moment can be a stealth/mine-detector game: a visible circle of
  detection and a soldier's path. The idea shown is the same reflection trick.

PROS
- Actual IMO problem, not a shortlist or a regional contest.
- Least path + reflection in the solution; no published book is needed (D86).
- The reflection is the key step, exactly the concept of the Level.
- The game moment (a detector radius sweeping a field) is visual and needs no
  skill to see.

CONS
- IMO difficulty; the load may be 4-5, so the Part 02 check must decide.
- The reflection is a solution trick, not a visible mirror in the game.
- The geometry also uses arcs and equality conditions; the walkthrough must be
  careful.
- The toy goal (bounce spot) and the Boss goal (cover a triangle) differ, but
  both use the same "reflect an endpoint, straight line is shortest" step.

--------------------------------------------------------------------------------

SOURCE: https://www.turgor.ru/en/problems/38/spring-38-O-eng-auth.pdf
LEVEL: Junior O-Level, grades 8-9, ages 13-15. Five points. Proposed by
Alexandr Kuznetsov.

STATEMENT (quoted): "An acute-angled triangle ABC is such that angle A = 60
degrees. A billiard ball goes from vertex A along the bisector of angle A,
reflects about the side BC according to the law 'the angle of reflection
equals the angle of incidence' and continues along a line without any further
reflections. Prove that the path of the ball contains the circumcenter of
triangle ABC."

WHY IT FITS THE MIRROR LEVEL
- The moment is a ball bouncing off a straight cushion: exactly a reflection.
- The job is "find where the ball must hit the cushion": the same job as the
  wet-street bounce spot and the golden mirror-bounce toy.
- The idea is mirror image / equal angles; the Boss uses the same law.

PROS
- Right age: junior olympiad, grades 8-9.
- Short statement; a real official PDF; no book needed.
- Strong fit with the existing golden mirror-bounce toy.
- Likely load within the limit (reflection + equal angles + circumcenter).

CONS
- It is a proof about the circumcenter, not a "find the shortest path"
  construction; it needs the central-angle idea as well as the reflection.
- The Boss goal (circumcenter) differs from the toy goal (bounce spot); the
  bridge still holds, but it is one step wider.
- The game moment must be a billiard/light reflection.

--------------------------------------------------------------------------------
2. BAY AREA MATHEMATICAL OLYMPIAD (BAMO) 2010, PROBLEM 6
--------------------------------------------------------------------------------

SOURCE: https://www.bamo.org/archives/examfiles/bamo2010examsol.pdf
LEVEL: 12th BAMO, February 2010; high-school olympiad.

STATEMENT (quoted): "Acute triangle ABC has angle BAC < 45 degrees. Point D
lies in the interior of triangle ABC so that BD = CD and angle BDC = 4 angle
BAC. Point E is the reflection of C across line AB, and point F is the
reflection of B across line AC. Prove that lines AD and EF are
perpendicular."

WHY IT FITS THE MIRROR LEVEL
- Two points are reflected across two lines; the mirror image is the centre of
  the problem.
- A striking "wow" result: two reflected points produce a perpendicular line.

PROS
- Real, official BAMO problem; pure reflection; no shortest path needed.
- Elegant and memorable; good glamour for a Boss.

CONS
- High-school level; likely load above 4 (reflection + isosceles triangle +
  similarity + angle chase), so the Part 02 check may set it aside.
- Weak fit with the bounce toy: it reflects points, not a ray.
- Not for the first Level unless the load check passes.

--------------------------------------------------------------------------------
3. BAY AREA MATHEMATICAL OLYMPIAD (BAMO) 2011, PROBLEM 4
--------------------------------------------------------------------------------

SOURCE: https://www.bamo.org/archives/examfiles/bamo2011examsol.pdf
LEVEL: 13th BAMO, February 2011; high-school olympiad.

STATEMENT (quoted): "In a plane, we are given line l, two points A and B
neither of which lies on line l, and the reflection A1 of point A across line
l. Using only a straightedge, construct the reflection B1 of point B across
line l. Prove that your construction works."

WHY IT FITS THE MIRROR LEVEL
- The whole problem is the reflection of a point across a line.

PROS
- Perfectly on the idea; hands-on construction; real official BAMO problem.
- A natural "machine" page: reflect one known point, then construct another.

CONS
- Straightedge-only construction, with projective ideas; definitely too hard
  for a first Level; load above the limit.
- Not a shortest path; weak link to a game moment and to the bounce toy.

--------------------------------------------------------------------------------
RECOMMENDATION
--------------------------------------------------------------------------------

For the golden mirror Level: candidate 0 (IMO 1973, Problem 4) is the strongest
real IMO option. Its statement says nothing about reflection; its solution uses
the exact mirror trick. Candidate 1 (Tournament of Towns, Junior O-Level 2017,
Problem 3) is the junior fallback: right age, but not IMO. Candidate 2 is the
glamour option for a later, stronger Level if its load passes. Candidate 3 is
not for a first Level.

The Part 02 load check still decides: if IMO 1973/4 needs more than four ideas
above ground, it is set aside and the junior fallback is used.

THE FALLBACK, already agreed with Nir: IMO 1959, Problem 1 (the irreducible
fraction). It is official and low-load, but it is not a mirror problem; its
game moment would be about things that repeat in step, and it would need a new
toy type.

--------------------------------------------------------------------------------
WHAT NIR NEEDS TO DECIDE
--------------------------------------------------------------------------------

1. Which Boss: 1, 2, 3, or the fallback.
2. The game: for candidate 1, a game with a visible billiard/light reflection
   that needs no skill to reach. For candidate 2 or 3, a game where a mirror
   is central and visible early.
