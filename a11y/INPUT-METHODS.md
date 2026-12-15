# Input methods: where they stand, and the plan

Read from the code on 2026-12-15 (core/xserver/src/ime_service.cc, xkit's text
fields). Not tried with someone who types Japanese or Chinese.

## Today

| Language | State |
| --- | --- |
| Korean | Works: 2-beolsik. Hanja for a syllable or a word: the Hanja key or F9 (2026-12-16) |
| Japanese | Romaji to hiragana only. No katakana, no kanji, so no ordinary text |
| Chinese | Nothing |

Steps 1 and 2 below are done (2026-12-16); 3 to 5 wait for someone who needs them.

The Hangul key or Shift+Space switches a field between Latin and the default
method, which Quick Settings picks.

## What was missing for Japanese and Chinese

Both turn a whole phrase into one of many readings, and the user picks one. The
input path was made for one Hangul syllable at a time:

1. **Text length.** `ImePreedit` and `ImeCommit` carry 8 bytes (two Japanese
   characters, and the rest is cut). A phrase needs its own message, with the
   cursor and the part being converted.
2. **A candidate list.** Nothing shows choices. It belongs to the shell, beside
   the text cursor, so fields have to say where their cursor is.
3. **An engine with a dictionary.** Tens of MB, and parsers for it: in a
   process of its own, sandboxed like xfetch, not in the compositor.

## Engines

| Engine | For | Licence | Package |
| --- | --- | --- | --- |
| librime | Chinese (pinyin, zhuyin and others) | BSD-3 | zh-librime |
| Mozc | Japanese | BSD-3 (dictionary: NAIST) | ja-mozc-server |
| libpinyin | Chinese | GPLv3 | zh-libpinyin |
| Anthy | Japanese | GPLv2 / LGPL | ja-anthy-unicode |

librime and Mozc fit the project's licences. librime is a library (it brings
boost, leveldb, yaml-cpp and opencc); its schemas are separate packages with
their own licences, to be checked. Mozc's server is spoken to over its own
socket, with protobuf messages.

## Steps

1. Longer composition text, from the compositor to xkit's fields, the Terminal
   and the browser. Korean goes on working throughout.
2. Fields report the cursor's place; the shell draws the candidate list (number
   keys, arrows, Page Up and Down, a click; the screen reader speaks the choice).
3. `ximed`, the engine's own process, and its protocol. Optional: without it,
   only Korean and Latin are offered.
4. Chinese with librime.
5. Japanese with Mozc. Until then, take "romaji-kana" off the list, or call it
   what it is.

Steps 1 and 2 also gave Korean its Hanja conversion.
