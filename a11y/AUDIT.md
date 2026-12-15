# Accessibility audit

2026-12-15. What a person who can't see the screen, or can't use a mouse,
gets from FreeBSD-X today: the screen reader in every app, the
accessibility settings, keyboard use, and input methods.

## How it was checked

[`audit.sh`](audit.sh) starts each installed app in a compositor of its own
with no screen, with the screen reader on and its speech written to a file
instead of spoken (`FBX_READER_LOG`). It presses Tab 25 times and records
what is said at each stop: the reader's whole view of the app, since it
speaks only the focused control and announcements.

```sh
sh manifest/a11y/audit.sh /usr/local /tmp/a11y            # every app
sh manifest/a11y/audit.sh /usr/local /tmp/a11y Maps Notes # some
```

It never touches the live desktop. The settings, keyboard and input-method
findings come from reading the code.

## Fixed during the audit

The first pass found controls with no name, or with the wrong one, in most
apps. These fixes are in (all pushed):

| Fix | Where | Before → after |
|---|---|---|
| A field with no label is named by its placeholder | xkit a655129 | Browser's address field "Back, text field" → "Address, text field" |
| Nearby-text naming skips other controls' captions | xkit a655129 | Video Player's volume "0:00, slider" → named by the app (below) |
| A text area is said once | xkit a655129 | "Text area, textarea" → "text area" |
| A field is announced once per Tab, not twice | xkit 0af6603 | the reader no longer restarts on every field |
| A caption's leading icon goes unsaid | xkit 6ca4f9d | "↻ Refresh" → "Refresh" |
| Icon buttons named | Music Player, Video Player, Image Viewer, PDF Viewer, Maps | "No Track, button" → "Play or pause, button"; "z12, button" → "Zoom in, button" |
| Symbol keys named | Calculator fea40d4 | ⌫ − + = were all "DEG, button" → "delete", "minus", "plus", "equals" |

## Every app now

"Tab reaches" is how many controls Tab visits before it comes round again.

| App | Tab reaches | What the reader says | Left to do |
|---|---|---|---|
| App Manager | 8 | "Search packages…", "Require signed packages, switch, off" | — |
| Archive | 4 | "Open…", "Extract Here" | — |
| Browser | 5 (toolbar) | "Back", "Address, text field" | The page itself: Tab doesn't go from the toolbar into it. Inside a page wasn't audited |
| Calculator | 25+ | "SCI", "7", "divided by", "equals" | — |
| Calendar | 25+ | "December 2026", "Week", each day | — |
| Camera | 3 | "Device: —", "Capture", "Record" | "Device: —" (no camera here) should say what it is: "Camera, none" |
| Color Picker | 5 | "H: 200°, slider", "Copy Hex" | — |
| Contacts | 2 (empty) | "Search contacts…", "Add Contact" | — |
| Demo App | 1 | one field | (a demo) |
| Disk Manager | 6 | "Refresh", "nda0", "Mount" | "nda0" is a device name: add its size or label |
| Files | 2 (empty folder) | "Up", "Snapshots" | The path above the list isn't a stop and isn't said |
| Font Manager | 25+ | "Search fonts…", "Adobe Courier, button" | A row says only the family, not its style ("Bold Oblique"): many rows sound the same |
| GPU Demo | 0 | — | (a demo, no controls) |
| Image Viewer | 8 | "Previous image", "Zoom in", "Image info" | — |
| Installer | 1 (first page) | "Get Started →" | — |
| Mail | 7 | "Compose", "INBOX", "Sync" | — |
| Maps | 6 | "Search place…", "Zoom in", "My location" | The map can't be read; nothing says where it is |
| Music Player | 8 | "Previous track", "Play or pause", "Volume, slider, 80%" | — |
| Notes | 2 (empty) | "Search…", "New Note" | — |
| PDF Viewer | 8 | "Previous page", "Next match" | The document's text isn't read |
| Settings | 25+ | "Dark Mode, switch, on", "Brightness, slider, 80%" | — |
| Task Manager | 4 | "Filter by name…", "Sort: CPU", "Kill Process" | The process list isn't reached |
| Terminal | 1 (the terminal) | nothing | **Nothing in a terminal is ever read**, neither output nor what's typed |
| Text Editor | 1 (the document) | "text area" | Tab inserts spaces there (Shift+Tab leaves). Lines aren't read as the caret moves |
| Video Player | 5 | "Play or pause", "Stop", "Position, slider" | — |
| Weather | 2 | "Enter city…", "Search" | The forecast isn't reached |

The commonest gap left is **content that isn't a control**: a list, a map, a
document, a terminal, a forecast. The reader says only what takes focus, so
this content is silent.

## The accessibility settings

The shell's quick settings and its Accessibility panel offer eight
switches. When this audit was written, only the screen reader and cursor
size did anything. Since 2026-12-15 all of them are applied (xserver
1e52235, xkit beb9b5f):

| Setting | Works? | How |
|---|---|---|
| Screen reader | **Yes** | Speaks focus and announcements with espeak-ng |
| Cursor size | **Yes** | One setting now (`a11y.cursor_size`, 1–4); the cursor tops out at 2× (64×64 hardware cursor) |
| High contrast | **Yes** (headless) | The compositor's shader: dark goes black, light goes white, colours keep their hue |
| Magnifier (and its zoom) | **Yes** (headless) | The screen is zoomed around the pointer; clicks land on what is under it |
| Large text | **Yes** (headless) | xkit draws and lays out all text at 0.875, 1, 1.25 or 1.5×, live; the Display panel's Text Size is the same setting |
| Reduce motion | **Yes** (headless) | One setting for both switches; windows jump instead of sliding (fades stay), scrolling lands at once, xkit animations jump to the end |
| Sticky, slow and bounce keys | **Unit-tested** | Filters in the compositor's input; headless key injection bypasses them, so they need checking on screen |

They were hard to reach, though: Quick Settings ran off the bottom of the
screen without scrolling, and slow and bounce keys had no switch. Now all of
them are in Settings > Accessibility, and Quick Settings scrolls.

None of these have been checked on the real screen yet (see the live
checklist).

## Keyboard

- Tab and Shift+Tab move between controls in every app. Enter and Space press
  the focused one. A focus ring shows where focus is.
- A field that keeps Tab for itself (Text Editor indents with it, Terminal
  completes with it) can always be left with Shift+Tab, so it doesn't trap.
- Alt+Tab switches windows; Super+Q closes one.
- Not checked: whether every shell panel and menu (launcher, quick settings,
  notifications) can be reached and left from the keyboard alone.

## Input methods

Korean works (Hangul, switched with the Hangul key or Shift+Space; Hanja with
the Hanja key or F9). Japanese
gets as far as hiragana: no katakana and no kanji. There is nothing for
Chinese. [INPUT-METHODS.md](INPUT-METHODS.md) has what's missing and the plan.
Keyboard layouts for other languages come from xkb and work.

## What to do next, in order

1. ~~Take away what doesn't work, or make it work.~~ Done 2026-12-15: every
   switch is applied (see the table above). What's left is checking them on
   the real screen.
2. **Let the reader read content, not only controls.** A review mode (move
   through everything on screen, not only focus stops) through the
   accessibility tree, which apps already send (`UpdateTree`) and nothing
   reads yet.
3. **Terminal**: speak new output and the line being typed.
4. **Lists** (Files, Task Manager, Font Manager, Weather): rows as focus
   stops that say their whole row.
5. **Run `audit.sh` in CI** and fail when a control is named after another,
   or has no name: the first pass showed how easily that slips in.
6. **Input methods**: Japanese and Chinese, if those users matter
   ([INPUT-METHODS.md](INPUT-METHODS.md)).
7. **Live check** with espeak-ng on the real desktop: the audit heard the
   words, not how they sound.
