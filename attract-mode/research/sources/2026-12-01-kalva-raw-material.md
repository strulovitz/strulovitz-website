# Kalva: what the raw material looks like (2026-12-01)

WHAT THIS IS. A first, small use of the HTML olympiad archive "Kalva" (John
Scholes' collection), before building the RAG pipeline. Read-only; nothing was
built and no GUI was made. This note records what the source is like and what
it changes in the plan.

--------------------------------------------------------------------------------
THE SOURCE
--------------------------------------------------------------------------------

Name: Kalva (John Scholes).
Mirrors used: https://prase.cz/kalva/ and https://mks.mff.cuni.cz/kalva/ .
The site is a FRAMESET: a top frame and a main frame (index2.html).

Size and coverage, from its own front page:
- about 4,100 olympiad problems and about 1,700 other problems;
- solutions for about 2,300 olympiad problems;
- IMO, IMO shortlist, APMO, Balkan, Junior Balkan, Tournament of Towns,
  national olympiads (Russia, China, Poland, India, Brazil, etc.), Putnam, IMC.

WHAT WAS CRAWLED (a small test):
- All IMO year pages from the archive: 44 years, 1959-2003 (no 1980).
- All linked IMO solution pages: 266 pages, 1.2 MB of HTML.
- Each solution page contains the problem statement and the solution, and
  links to the year page and to two printed books (Greitzer; Reiman).
- No search function and no API. Navigation is by competition, then year, then
  problem; solution filenames are predictable (`isoln/isoln734.html`).

--------------------------------------------------------------------------------
HOW THE RAW TEXT LOOKS
--------------------------------------------------------------------------------

- Old, simple HTML: `<b>A1.</b>`, `<sub>`, `<sup>`, `&ang;`, `&radic;`,
  `&ge;`, `<p>`, line GIFs. No MathJax, no images for most formulas.
- Problems are ALSO available as LaTeX source: `/imo/tex/imo73.tex` (plain
  `.tex`, formulas in `$...$`). This is better than OCR for the problems.
- Solutions are HTML only, with formulas inline as HTML entities and
  sup/sub, e.g. `&radic;3/4`, `&ang;DAB`. They must be normalized to LaTeX.
- Wording is often plain and concept-rich: the 1973/4 solution says "by the
  usual reflection argument"; the 1971/4 solution says "unfold it".

--------------------------------------------------------------------------------
SMALL CONCEPT SEARCH (solutions, not statements)
--------------------------------------------------------------------------------

Searching the 266 IMO solution pages for "reflect" and "shortest" found:
- IMO 1973/4 (isoln734): soldier sweeps an equilateral triangle; reflection +
  shortest path. The best candidate so far.
- IMO 1966/3 (isoln663): a point minimizing the sum of distances to the four
  vertices of a regular tetrahedron; the solution reflects C and D in a line.
- IMO 1971/4 (isoln714): shortest closed polygonal paths on a tetrahedron;
  the solution unfolds the tetrahedron (reflection across edges). Hard 3D.
- Other reflection problems: IMO 2000/1, 2000/6, 1982/2, 1969/1, 1979/3,
  1989/2, 1995/2, 1999/1; most are not least-path problems.

--------------------------------------------------------------------------------
WHAT THIS CHANGES IN THE RAG PLAN
--------------------------------------------------------------------------------

1. The corpus is MULTI-FORMAT: PDF (books, official shortlists), HTML
   (Kalva solutions), TeX (Kalva problems). The reader must handle all three.
2. For Kalva problems, use the `.tex` source; for Kalva solutions, parse HTML
   and normalize entities/sub/sup to LaTeX. No OCR needed for Kalva.
3. There is DUPLICATION with the IMO Compendium and the official PDFs: the
   same competition/year/problem appears in more than one source. Deduplicate
   by (competition, year, problem) and a text hash.
4. Coverage: Kalva gives IMO 1959-2003 and many national/junior contests;
   the official shortlists cover 1990-2025; the Compendium covers 1959-2009
   with solutions. Together they close the gaps.
5. No search API: the index must crawl politely and store metadata (source
   URL, competition, year, problem label, page/line). Kalva is static HTML,
   so a batch crawl is cheap (266 IMO solutions = 1.2 MB).
6. The solution text is where the concept lives ("reflection argument",
   "unfold"), so the index must be on SOLUTIONS, not problem statements.

--------------------------------------------------------------------------------
NEXT
--------------------------------------------------------------------------------

When Nir says go, build the index (no GUI) over: Kalva HTML/TeX, the IMO
Compendium, the official shortlists, and the five other books. Then document
the pipeline in the BIBLE, marked as DeepSeek's addition with Nir's permission.
