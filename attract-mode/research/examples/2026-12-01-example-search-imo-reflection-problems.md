# Example of how we work: a search Nir carried (2026-12-01), IMO and reflection

WHAT THIS FILE IS. Nir asked for this to be kept as an example of the method in
Part 03. It is a SEARCH answer: a LEAD, never a source. The question and the
answer below are copied verbatim; nothing was cleaned, shortened or corrected.
The claim about IMO 1959 is checked against the official competition source
before it is used (Part 03, 3.3: formula pages are often read from pictures).

WHY IT IS USEFUL. It shows how a search narrows the hunt for a Boss, and why a
lead is not a fact: the summary below may have the wrong problem number, and
only the official statement can settle it.

--------------------------------------------------------------------------------
THE QUESTION (Nir, 2026-12-01, Google search AI)
--------------------------------------------------------------------------------

what IMO problems are about reflection / shortest path touching a line, please?

--------------------------------------------------------------------------------
THE ANSWER (verbatim, Google AI Overview)
--------------------------------------------------------------------------------

AI Overview
There is no single canonical IMO problem strictly dedicated to the classic "shortest path touching a single line" (Heron's reflection problem), though reflection methods and distance/angle optimization appear across IMO history and shortlists. 
Reflection & Path Problems in the IMO Context

    IMO 1959 Problem 6: Involves two intersecting planes along a line
    ⁠, points A and B in each plane, and constructing a point X on
    ⁠ to satisfy a distance ratio constraint (AX/XB = p/q).
    IMO Shortlist 1998 G5: Uses reflections of triangle vertices across opposite sides to analyze collinearity and circumcircle properties.
    IMO Shortlist 2021 G-section: Features configuration problems involving reflections across lines to establish angle and incidence relationships.
    IMO Shortlist 2025 G6: Uses reflection across a line (D as the reflection of A in line EF) to prove collinearity of points.

Core Reflection Shortest-Path Principle

    Single-line reflection (Heron's method): To minimize AC + BC for points A and B on the same side of a line touching the line at C, reflect B across the line to B' and connect A to B' with a straight segment.
    Equality condition: The shortest path occurs when C lies on segment AB', making the angle of incidence equal to the angle of reflection at the line.
    Multi-line extensions: Paths touching multiple lines or axes generalize by applying successive reflections across each boundary line.

You can explore Shortest Path Theory
for an interactive breakdown of Heron's reflection construction, or browse IMO 1998 Solution Notes
for contest-level geometry write-ups.

I can help you solve a specific reflection shortest-path problem, find an exact IMO problem, or work through a reflection proof, if you share:

    The specific problem statement or year/number you have in mind
    Any given coordinates, angles, or boundary lines
    Whether you want a step-by-step solution or general proof technique 

--------------------------------------------------------------------------------
WHAT HAPPENS NEXT (the Bible's rules, not invented here)
--------------------------------------------------------------------------------

1. These are LEADS only. The official IMO statement must be opened and saved.
2. A formula page is read from a picture, not from text (Part 03, 3.3).
3. The Boss itself is a real competition problem; its solution is settled by
   two different AI models that solve independently and must agree (D86).
4. The Level is the mirror Level of Part 11, 11.6; the game is chosen by Nir.

--------------------------------------------------------------------------------
HOP 2 -- THE OFFICIAL SOURCE, CHECKED (2026-12-01)
--------------------------------------------------------------------------------

The official IMO archive publishes a PDF of the 1959 problems:
https://www.imo-official.org/assets/documents/problems/1959/1959_eng.pdf
A copy is kept in the big-files folder, NOT in Git:
raw/2026-12-01-imo-1959-official-problems.pdf

The official text says, in short (quoted with credit and the link above):
- 1959/1: "Prove that the fraction (21n+4)/(14n+3) is irreducible for every
  natural number n." This is the Path B fallback of Part 11, 11.6.
- 1959/6: "Two planes, P and Q, intersect along the line p. The point A is
  given in the plane P, and the point C in the plane Q ... Construct an
  isosceles trapezoid ABCD (with AB parallel to CD) in which a circle can be
  inscribed, and with vertices B and D lying in the planes P and Q
  respectively." It is NOT a shortest-path or reflection problem.

SO THE LEAD WAS WRONG. The search summary gave the wrong content for 1959/6
(it spoke of a ratio AX/XB). No fact from a search answer is used without the
official page. This is exactly the two-hop rule of Part 03, 3.2.

Consequence: the mirror Level still needs a real published competition problem
about reflection / a shortest path touching a line. The search continues; if it
fails, Part 11, 11.6 Path B (1959/1) remains the fallback.
