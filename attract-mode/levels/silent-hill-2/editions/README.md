# THE EDITIONS OF THIS LEVEL

English is the source and lives at `levels/silent-hill-2/` (the files beside
this folder). Another edition lives here, under `editions/EDITION/`.

The packer builds an edition with:

    am level pack silent-hill-2 he

For the Hebrew edition (`editions/he/`) it needs these four files:

- `guide.md` -- the translated Guide, same PAGE / PICTURE structure, same
  `{names}` in curly brackets, same picture words.
- `challenge.md` -- the translated Challenge, same QUESTION / answers blocks.
- `toy.html` -- the same golden toy with its LEVEL block's words translated.
- `preview.html` -- the Level page with its words translated.

The numbers (`numbers.py`) and the pictures (`pictures/`) are shared from the
English source; they are not translated. The English package keeps its old
paths and manifest ids; the Hebrew packages are `level-silent-hill-2-he/`
with manifest ids ending `-he-...`, so the two editions cannot overwrite each
other and the live English scores keep their identifiers.
