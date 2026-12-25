# Our own fonts, Korean and English: a study

Written 2026-12-25 for the roadmap's "a Korean font of our own, in the weights the icons
have" (section 10), widened at the user's request to English as well. Nothing is decided
here; this says what it would take, what's uncertain, and what to try first.

## Where we are

- **English text is DejaVu Sans**, by fontconfig's choice (`fc-match sans-serif`): a 2004
  design (from Bitstream Vera) with wide letters and a large x-height. It reads well, but it
  looks older than the rest of the desktop. Nothing chooses it on purpose.
- **Korean text is NanumGothic** (NAVER, SIL OFL), the system's if it's there, else the copy
  shipped in `share/freebsdx/fonts` (Regular and Bold only). Korean gets two weights while
  the icons and the English text get four. Light Korean is drawn Regular, and Semibold is
  drawn Bold.
- **The icons are already our own font.** `sdk/xrender/icons/icon_font.cc` (610 lines, no
  outside tools) reads skeletons from `icons.txt` on a 24-unit grid: lines, arcs, curves and
  discs. It thickens them at four weights (lines 1.2, 2.0, 2.4 and 2.9 of 24), traces the
  outlines from a distance field, checks that a heavier line never closes a hole or joins
  two parts, and writes TrueType `glyf` and COLR tables. The renderer draws text from SDF
  atlases (FreeType outlines), so no hinting is needed at any size.

The fonts named here, and their licences: **DejaVu Sans**, the Bitstream Vera licence
(permissive; a changed copy must be renamed) with DejaVu's changes in the public domain;
**NanumGothic** (NAVER) and **Noto Sans / Noto Sans CJK** (Google, Adobe), both under the
SIL Open Font License 1.1; **Inter**, named only for comparison, also under OFL 1.1. None of
them would be a base: the aim is a font drawn here.

This study belongs to the roadmap's existing item for our own Korean font (section 10, parked
for later); it adds no item of its own.

## What a font of our own means

The same rule as the icons: drawn here, copied from no one. Not a modified Nanum or Noto,
whose licence (OFL) would allow it, but under another name, with their shapes still
theirs. Released under the SIL OFL 1.1, the usual licence for fonts. MIT is possible, but
it says nothing about a font being embedded in documents, and OFL does.

## Korean: the size of the job

A Korean font must have **all 11,172 modern syllables** (19 initial consonants × 21 vowels
× 28 finals, with "no final" among them). The 2,350 of KS X 1001 cover most text, but not
all of it (똠, 햏 and 뷁 are among those missing), and a font with gaps shows boxes in
people's names. Drawing 11,172 syllables one by one is what large foundries do, with
teams, over months to years.

Syllables are built from jamo, but a jamo's shape changes with the syllable it is in. ㄱ
in 가 is tall and narrow; in 고 it is wide and short; in 각 it shares the height with the
final; and ㅏ is shorter when there's a final below it. The classic answer is **sets
(벌)**: a few drawings of each jamo, one for each kind of place it can be in. A common
scheme, used in the 조합형 fonts of the 1980s and 1990s, is:

| | sets | why | drawings |
|---|---|---|---|
| Initial (19) | 8 | by the vowel's kind (beside, below, both) and whether there's a final | 152 |
| Vowel (21) | 4 | by the initial (ㄱ and ㅋ bend it) and whether there's a final | 84 |
| Final (27) | 4 | by the vowel's kind | 108 |
| | | | **344** |

So about **344 jamo drawings make all 11,172 syllables**: a builder places them by rule, as
`icon_font` places an icon's lines. The roadmap's worry is right, though. Built from 8/4/4
sets alone, the syllables come out uneven: some look crowded (뷁), some hollow (이), and
their weight and middle drift. The 조합형 fonts looked like that. Modern fonts start from
sets too, but with more of them (10/4/4 and beyond), and then they correct by hand the
syllables that look wrong, often a few thousand.

### Two ways to compose

1. **When the font is built** (recommended): the builder writes all 11,172 syllables as
   glyphs, each made of its jamo, with a rule for each set. The font works in every
   program, with any shaper. Its size is a guess: a few MB for one weight in TrueType. A
   variable font with a weight axis keeps the four weights in about one file's size.
2. **When the text is drawn**: a font of jamo alone, with OpenType rules (`ljmo`, `vjmo`,
   `tjmo` and contextual substitutions that pick a set). HarfBuzz can break a syllable into
   jamo when the font has no glyph for it. The file is much smaller, but the rules are
   delicate, and programs that don't shape Hangul (some PDF tools, the console) get
   nothing. Not worth it.

## English: the size of the job

About 230 glyphs for English and Western Europe (Latin-1): letters, figures, punctuation
and symbols. Add Latin Extended-A (about 130 more) for Central Europe and Turkish. What
takes the time isn't the drawing. It's the **spacing and kerning**, done pair by pair for
the common ones, and the **optical corrections**: round letters overshoot the line, joins
are thinned, and stems are thicker on capitals than on lowercase. Without those, a font
looks homemade at once, more than any icon could.

## Korean and English together

- **Weights**: the same four as the icons (300, 400, 600, 700), as one variable font with a
  `wght` axis. The renderer already sets the axis (`FT_Set_Var_Design_Coordinates`).
- **Sizes**: Hangul fills a square, Latin doesn't. The Hangul box is usually drawn a little
  taller than the Latin capitals, with its middle on the middle of the capitals, as the
  icons already are.
- **Colour on the page**: a Hangul syllable has more strokes than a Latin letter. At the
  same weight it looks darker, so its strokes are made a little thinner.

## What our builder can and can't do

`icon_font` makes monoline shapes: every line the same width, round or square ends, no
contrast. That's enough for a **rounded, geometric, monoline sans**, a style that suits the
icons and many interfaces. The same builder could take letter skeletons: an `a` as a bowl
and a stem.

It can't yet:
- vary a stroke's width along its length (contrast, thinned joins);
- set spacing per side, or kern;
- write `GPOS`, `fvar` or `gvar` (kerning, variable weights);
- check a glyph against its neighbours (the evenness of syllables).

Each of these is ordinary font engineering. The variable-font tables are the hardest part.
fontTools (MIT, Python) writes them, at the cost of a Python step in the build.

## The risks

- **Quality.** A font is seen in every word of every app. A plain one, well spaced, is
  fine; an uneven one is worse than DejaVu. The Korean sets want a designer's eye, as the
  roadmap says, and code alone won't give it.
- **Time.** Even the monoline route has a lot of drawing to do: about 344 jamo and 230
  Latin glyphs, four weights each, then the review.
- **Coverage.** Hanja, kana and symbols stay with Noto and Nanum as fallbacks. That's fine,
  but text that mixes them shows two designs.

## A plan, if it goes ahead

1. **A test sheet first** (done 2026-12-25: `sdk/xrender/tools/font_sheet`, below): one page that draws the 2,350 KS X 1001 syllables and a
   Latin pangram in the four weights, from whatever font is chosen. It's how any font will
   be judged here, ours or another, and it's useful now.
2. **Latin in monoline** (done with X Hangul 0.6, 2026-12-25: `sdk/xrender/hangul/latin.txt`, ASCII,
   Western European letters and kerning) (one to two weeks): letter skeletons in a text file like
   `icons.txt`, built by an extended `icon_font` (side-bearings, overshoot), a–z, A–Z, 0–9
   and basic punctuation. Judged on the test sheet beside DejaVu and Inter.
3. **Hangul from 8/4/4 sets** (X Hangul 0.6, 2026-12-25: `sdk/xrender/hangul`, all 11,172 from
   rules and one or two forms of each jamo a place, and the check, `hangul_check`) (two to four weeks): the 344 jamo as skeletons, all 11,172
   composed, then a check that finds the uneven syllables (each one's ink and middle
   against its row's) and lists the worst.
4. **A designer's review**: the sets redrawn where the check and the eye disagree, more sets
   where needed, and corrections by hand. Without it the font stays a prototype.
5. **Weights and the variable font**, kerning, and the rest of Latin-1.
6. **Shipping**: as the desktop's text font, with Nanum and Noto behind it for what it
   lacks, and a setting to go back to the system's fonts.

Steps 1–3 can be done here and are worth doing even if the font is never shipped. Steps
4–6 decide whether it's a font for the desktop or an experiment.

## Meanwhile, if the look matters sooner

Two choices that cost little, neither our own:
- **A deliberate Latin font**, not whatever fontconfig picks: one the desktop names and
  ships, under OFL, in four weights.
- **Korean in four weights** from Nanum (Light, Regular, Bold and ExtraBold are all OFL),
  so Korean text follows the weight asked for, as English does.

## The test sheet

`font_sheet` (sdk/xrender/tools, built on asking: `ninja -C out font_sheet`) draws one PNG
for any fonts: what each weight was drawn with, English and Korean text in the four weights
at the desktop's sizes (13, 17 and 26 px), a large line where shapes show, the text sizes
from 11 to 32 px, figures and punctuation, how many of the 11,172 syllables there are (the
first missing ones in red), and the 2,350 of KS X 1001 in a 50-column grid, where an uneven
syllable stands out. A letter no font has is a red box.

    font_sheet sheet.png --desktop
    font_sheet sheet.png --name "Ours 0.1" --regular ours.ttf,NanumGothic.ttf --bold …
    font_sheet sheet.png --name "Ours 0.1" --variable ours-vf.ttf

Fonts given as a list are tried in turn for each letter, as the desktop does. A weight not
given is drawn with the nearest one, and its line says so in red.
