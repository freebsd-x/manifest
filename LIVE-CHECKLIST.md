# Live checklist

What has been seen working on the real screen, and what has only passed
headless or VM tests. Headless runs prove the drawing and the logic; they don't
prove scanout, real input devices, the panel, sleep or the backlight.

Statuses:

- **Confirmed**: seen working on the real screen, on the date given.
- **Headless only**: passes headless or VM tests; never checked on screen.
- **Not checked**: never tried on screen.
- **Not recorded**: probably used, but nobody wrote down that it works.
- **Not built**: the feature itself is missing.

When you confirm something, change its row (status, date, which build) in the
same commit as anything else, or on its own. Machine: ASUS ZenBook UX331UAL,
Intel UHD 620, FreeBSD 15.1, unless a row says otherwise.

## What went wrong in use

Faults met in daily use on the iMac (roadmap step 2). Each is closed by a fix **and a
test that would have caught it**; one without a test stays open. Newest last.

| Seen | What went wrong | Why | Fixed | Test that catches it |
|---|---|---|---|---|
| 2026-12-17 | The wheel scrolled 15 times too far | One notch was taken as 7,500 px | xkit 675af28 | e2e WHEEL_NOTCH (scripts fbd762d) |
| 2026-12-17 | The locked, dark screen woke every few minutes all night | A mouse trembling by one unit counted as a move | xserver 6b33d8e; the log says what woke it | e2e idle-lock (scripts d49dcf9). Seen dark all night 2026-12-23/24: locked at 00:37, nothing woke it before the 06:10 restart |
| 2026-12-17 | The Installer in the launcher couldn't start | Listed from an old copy left in its bundle | Installer 46fb352; xshell 737eea1 (only a program that can be run is listed) | Unit xshell app discovery (build 1270bb8) |
| 2026-12-17 | A test run took the live desktop's socket and broke sign-in | A headless run defaulted to /tmp/freebsdx.sock, and the compositor removed whatever was there | xserver: a socket something answers on is never taken, and a headless run needs XBUS_SOCKET; check.sh and the smoke script take their own | e2e socket-kept (fails on the build before), unit socket_claim |
| 2026-12-18 | Black screen, and only half of the pointer drawn | The arrow was drawn without its other half | xserver b8585a3 | The pointer arrow's unit test (build f1a9491) |
| 2026-12-18 | Wi-Fi scanned round and round once its list was open | Every NetworkChanged asked for a new scan | xserver 5158460, xshell d3f9981 | e2e wifi-scan-once (scripts bdb01a7) |
| 2026-12-18 | Archive: a wrong password opened the zip, giving garbage | It passed the zip's own one-byte check | xserver 9d67e6a | Unit archive_ops |
| 2026-12-19 | After a restart, xsessiond refused the seat to the new desktop | Its connection leaked into the programs the desktop starts, which kept the seat | xserver 57f39e9 (in the next xsessiond; meanwhile `sudo service xsessiond restart`) | Unit spawn_util |
| 2026-12-19 | The chime after signing in kept playing | A stream was never closed | xkit d430222 | e2e chime (scripts d9ea409) |
| 2026-12-19 | A video's sound repeated after a pause or the end | The sound ring looped what it had played | xkit 95ebd04 | Unit clocked_ring |
| 2026-12-19 | Terminal: `exit` left the tab stuck | A shell that ended didn't end its session | xserver ac6a5a3, Terminal eba892d | e2e terminal-exit (scripts 3cdfef6) |
| 2026-12-19 | The update notice was told again at each sign-in, and once as "0" | The count before the first check was announced | xserver 037703b, xshell a9b0c9b | e2e update-notice (scripts 5a1bb62) |
| 2026-12-19 | Files opened inside a USB stick had no Eject; later it said the wrong "taken out" | The stick list came after the header was drawn; an old eject's words were kept | Files 225e999 | e2e phones (a second phone's Eject), sticks |
| 2026-12-19 | The unit suite failed beside a build: font_atlas at 213 ms against 200 | Glyphs timed on a wall clock | xrender ceb5824 | font_atlas itself: ten runs at load 11, all pass |
| 2026-12-23 | Settings' Bluetooth list stayed empty after Scan (the earbuds seemed not connected) | Scan emptied the list and nothing filled it again; the device list repeated its first device | Settings 3eeb942, xserver 9148b01, xshell 525aea8 | e2e bluetooth (scripts 6ca4af0; fails with the old Scan put back) |

## Session and seat

| Feature | Status | How to check |
|---|---|---|
| Login screen and password login (xsessiond, PAM) | Confirmed 2026-10 | `fbx-startx`, log in |
| Desktop draws after login | Confirmed 2026-10-17 | The panel and wallpaper appear, not a black screen |
| VT switch away and back (Ctrl+Alt+F1, then Ctrl+Alt+F9) | Confirmed 2026-12-13 | The desktop comes back by itself, without moving the mouse |
| Compositor killed: console comes back | Confirmed 2026-12-08 | `kill -9` the compositor over ssh; the console is readable and takes keys |
| Clean exit (Ctrl+Alt+Esc) restores the console in one press | Not checked (fix 3292ea9) | One press; the console is readable at once |
| Typing in the desktop doesn't reach the console's shell | Headless only (VM) | Type in an app, then Ctrl+Alt+F1: nothing was typed there |
| Long session: no "slow XBus handler", "completion not seen" or "Device busy" in the log | Not checked | After a few hours: `grep -E 'slow XBus\|completion not seen\|Device busy' ~/.local/state/freebsdx/freebsdx.log` |
| Suspend and wake (`acpiconf -s 3`, lid) | Confirmed 2026-12-14 | The login screen or desktop comes back without moving the mouse |

## Lock, idle and power

| Feature | Status | How to check |
|---|---|---|
| Super+L locks; the lock screen covers the desktop | Confirmed 2026-10-22 | Super+L |
| Unlocking with the password | Not checked | Lock, type the password: the desktop returns |
| Idle dims the screen | Headless only | Leave it idle for the dim time in Settings: the screen darkens; a key brings it back |
| Idle locks, then goes dark | Headless only | Leave it idle longer: lock screen, then black with no cursor |
| The panel actually powers off when dark (DPMS) | Not checked | The backlight goes off, not just a black picture |
| A key or the mouse wakes the dark screen | Not checked | Press a key: lock screen back |
| Brightness keys and Settings brightness | Not checked | The backlight changes |

## Display

| Feature | Status | How to check |
|---|---|---|
| Display scale 100%, 150%, 200% (HiDPI) | Headless only | Settings > Display: text stays sharp, windows stay on screen; restart the desktop and it comes back at the same scale (it was never saved before 2026-12-15) |
| Sharp at 150% and 200% | Headless only | Open Chromium and a PDF, then change the scale with both open: text and icons stay sharp, Chromium's menus open at their buttons, scrolling a page stays smooth |
| Wallpaper from Settings, PNG or JPEG | Headless only | Pick a photo from a phone: it shows at once, the right way up |
| Wallpaper fit modes | Headless only | Change the fit in Settings > Wallpaper: a square picture shows the difference |
| Night light and colour profiles (CRTC colour matrix) | Headless only | Turn on Night Light: the screen turns warmer. The kernel accepts the matrix (TEST_ONLY commit); the change itself hasn't been seen |
| External monitor hotplug | Not checked | Plug one in: the desktop extends to it |

## Input

| Feature | Status | How to check |
|---|---|---|
| Keyboard, touchpad, clicks | Confirmed | Daily use |
| Key repeat (held key repeats) | Not checked (db8c2eb) | Hold a letter in Text Editor |
| Korean input (한/영, Shift+Space) | Not checked | Toggle, type 한글 in Text Editor |
| Hanja conversion (Hanja key or F9) | Not checked | Type 한 in Text Editor, press F9: a list by the cursor; a number, the arrows or a click picks one. Then in Terminal and the browser |
| Touchpad swipe and pinch settings | Not checked | Settings > Keyboard and touchpad > Gestures: off stops three-finger swipes; a higher Swipe needs a shorter one |
| Natural scrolling and touchpad on/off in Settings | Headless only | Toggle each: scrolling reverses; the touchpad stops |
| Start menu and Quick Settings (2026-12-17) | Headless only | Start button or the Super key: search box, pinned apps (drag one; right-click for Unpin), Used lately, All apps, and Lock, Sleep, Restart, Shut Down; typing goes on in the search; arrow keys and Enter work. The speaker icon opens Quick Settings: 12 tiles, Choose the tiles (pencil), the arrows on Wi-Fi and Bluetooth list networks and devices. The clock or bell: notifications with the month and today's events. A click next to any of them closes it |
| Super+Q closes the focused window | Not recorded | Super+Q in any app |
| Sticky keys | Not checked (xserver 1e52235) | Turn on; tap Ctrl, then C in Text Editor copies; tap Ctrl twice locks it, a third tap unlocks |
| Slow keys | Not checked (1e52235) | Turn on; a quick tap types nothing, a key held past the delay types once |
| Bounce keys | Not checked (1e52235) | Turn on; a key pressed twice quickly types once |

## Accessibility

All of these, and the sticky, slow and bounce keys above, are in Settings >
Accessibility.

| Feature | Status | How to check |
|---|---|---|
| Screen reader | Not recorded | Turn on; Tab through Calculator, each button is spoken |
| High contrast | Headless only (1e52235) | Turn on; backgrounds go black, text white, the whole screen at once |
| Magnifier | Headless only (1e52235) | Turn on at 200%; the view follows the pointer and clicks land on what is under it |
| Large text | Headless only (xkit beb9b5f) | Larger in the Accessibility panel; open apps and the taskbar grow at once |
| Reduce motion | Headless only (1e52235) | Turn on; windows appear without sliding, a flicked page stops at once |
| Cursor size | Not checked (1e52235) | Largest: the cursor doubles, and stays sharp |

## Apps

| Feature | Status | How to check |
|---|---|---|
| Launcher opens apps; their windows stay | Confirmed 2026-10-18 | Click an app in the launcher |
| Terminal | Confirmed | Daily use (Claude runs in it) |
| Text Editor: find, replace, go to line, zoom, save prompts | Headless only (2026-12-15) | Ctrl+F, Ctrl+H, Ctrl+G, Ctrl+=; edit, then close the window: "Save changes?" |
| A frozen app still closes (second close after 3 s) | Headless only (2026-12-15) | `kill -STOP` an edited Text Editor, close it twice 3 s apart |
| Settings: Expander, Stepper, DatePicker widgets | Headless only | Settings pages using them look and work right |
| xscreenshot (Settings > Developer access) | Confirmed 2026-12-15 | Turn the switch on, run `xscreenshot`: a PNG and a notification |
| Package Updates: looking for and installing a new FreeBSD-X | Not checked | Needs a package repository, which there isn't yet |
| Network permission for an outside app | Headless only | An app from outside that lists hosts asks on its first connection; Don't Allow keeps it offline |
| Clipboard History: Copy | Headless only | Copy two texts, press Copy on the older: it pastes whole, and the list stays |
| Music Player: a folder of songs, gapless, shuffle, playlists, carries on after closing | Not checked | Choose your music folder; play an album whose songs run into each other; close it and open it again |
| Video Player: subtitles, full screen, speed, next video | Not checked | Choose a folder with a film and an .srt or .smi beside it; press F; wait 3 s: controls and pointer go; Esc |
| Folders Apps May Read (Settings > System) | Not checked | Take Back: the open player loses its songs at once |
| Notifications: a card in the corner, the list that keeps them, Later, Mute | Not checked | Take a screenshot: the card goes by itself, the bell shows 1; restart the desktop: it's still in the list; click it: the picture opens |
| Search (Super+Space): apps, settings, notes, contacts, events, files, sums | Not checked | Type a note's title, then Enter: that note opens; `5 km in miles`; a file deep in your home folder |
| Browser (xweb): pages, video with sound | Not recorded | Open a news site and a video |

## Hardware services

| Feature | Status | How to check |
|---|---|---|
| Sound out, volume keys | Not recorded | Play a video; volume keys change the level |
| Wi-Fi from Settings | Not recorded | Join a network |
| Wi-Fi strength in the taskbar | Headless only (2026-12-15) | The bars drop as you walk away from the router |
| USB: Eject | Not checked | Plug in a stick, press Eject: "You can pull the drive out", and its light goes off. With a file on it open, it says why not |
| Saved Wi-Fi: Forget and Auto-connect | Not checked | Forget a network you can join again: it's gone from the list, and after a restart of the computer too |
| Restart and Shut Down (2026-12-16) | Asking, headless only | Save your work first. Start > Restart > Restart restarts the computer; Settings > Power > Shut Down > Shut Down Now powers it off |
| A joined Wi-Fi network is saved (2026-12-16) | Never joined a real one | Join a network with its password: it appears under Saved Wi-Fi, and the computer joins it by itself after a restart. A wrong password gives a notice and saves nothing |
| Keyboard light tile | Not checked | Quick Settings > pencil: Keyboard Light is offered only if FreeBSD has a light for the keyboard (here: `acpi_asus_wmi` loaded); also Settings > Keyboard and touchpad |
| Bluetooth (xblued) | Not checked | Needs `iwmbt-firmware` installed (root); then pair a device |
| Disk Manager: Mount, Unmount, Erase (2026-12-16) | Refusals only | With a USB stick you don't need: Unmount, Erase as FAT32, Mount; it's in /media and files can be put on it. A partition of the computer's own disk gives "The system uses that disk" |
| Power profile in Settings (2026-12-16) | Not checked | Choose Power Saver: `sysctl dev.hwpstate_intel.0.epp` says 100, Balanced 50, Performance 0; it's kept after a restart |
| VPN: Import, on, off (2026-12-16) | Refusals only | Needs a WireGuard .conf from a provider. Import it, switch it on: `wg show` (as root) has a handshake and pages load; off: pages still load. One with PostUp in it isn't added |
| Files: Snapshot (2026-12-16) | Not checked | Snapshots > + Snapshot: it's in the list; open it and the home folder is there as it was |
| Lid: Sleep or Shut Down, and Sleep After (2026-12-16) | Headless only | Settings > Power: lid to Sleep, close the lid; open it again and the lock screen is there |
| Task Manager (2026-12-16) | Headless only | The graphs move when a video plays or a page loads; your apps are there by their names; click each heading. End Process asks, closes an app, and is grey for the system's programs |
| Calculator (2026-12-16) | Headless only | `200 + 10%`, hexadecimal, inches into centimetres; Copy, then paste elsewhere; the history is there after closing it |
| Maps (2026-12-16) | Made-up results only | Search for a name there are many of and choose; Save it as Home; measure a walk; close and open: the same view. Pinch to zoom |
| Dragging a file out of Files (2026-12-16) | Not checked | Drop a text file on Text Editor, a picture on Image Viewer, a video on Video Player: it opens at once, with no picker. A plain click on a file opens it too |
| Files: copy, move, rename, the Trash (2026-12-16) | Not checked | Right-click a file: Copy, then Paste in another folder; Cut the same way; Rename; Move to Trash, then Trash > Put Back. Ctrl+click and Shift+click pick several. A big copy shows how far it is and can be cancelled |
| Files: a USB drive (2026-12-16) | Not checked | Mount a stick in Disk Manager: "Drive da0p1" appears in Files; copy a folder to it and back, move one to its Trash and empty it |
| Files: columns, filter, places, undo (2026-12-16) | Headless only | Click Size and Modified: sorted, again: the other way. Type: only names with that. Ctrl+H: hidden files. Drag a file onto Documents or Trash at the left, then Ctrl+Z: it's back. Closed and opened, the sorting is as it was |
| Printing (2026-12-16) | Not checked on paper | Ctrl+P in Text Editor, Notes, PDF Viewer, Image Viewer: the print window, "Save as PDF" > a PDF to open. On paper: start CUPS (`sudo service cupsd onestart`), add the printer at http://localhost:631, then it is in the list; a page, two copies, both sides. Printer switched off: a message says what waits |
| Notes, Calendar, Contacts (2026-12-16) | Not checked live | Your earlier notes, events and people are all there (the old files `~/.freebsdx-notes`, `-calendar`, `-contacts` stay as a copy); a long note saves itself; an event that repeats weekly, then "Only this one" changed; its reminder comes with Calendar closed; a birthday in Contacts shows in Calendar; export .ics and .vcf and import them on a phone |
| Mail (2026-12-16) | Made-up server only | Account settings: the server, and for Gmail, Naver or iCloud an "app password" made on their website. The folders are those of the web page; a shop's mail reads as text and its link shows where it goes; a picture attached opens; delete one: it is in the Trash on the web page too; send yourself one: it is in Sent once; leave a message half written, close, open: it is in Drafts |
| Clock (2026-12-16) | Headless only, silent | An alarm two minutes from now, Clock closed: it's heard and shown; Snooze, then Stop. Another with the screen locked and dark: the screen lights up, Snooze and Stop work without unlocking. A timer under a full-screen video. An alarm while the computer sleeps: said as missed after waking |
| Weather (2026-12-16) | Made-up reports only | Your place and two others; °F and back; the network off: the last report stays, with its time; "Show on the Desktop": the taskbar's changes |
| Archive, and Files' Compress and Extract Here (2026-12-16) | Headless only | A zip from Windows with Korean names; one with a password; a big one, Cancel halfway; extract twice: it asks; Undo |
| Apps remember their settings and windows (2026-12-16) | Not checked | Move and resize Text Editor, zoom it, close it, open it: as it was. Music Player and Video Player keep their volume, PDF Viewer its zoom, Color Picker its colours. Again after restarting the computer. Settings > System > Reset App Settings puts all back |
| PDF Viewer (2026-12-16) | Headless only | A PDF from a bank or shop with letters in all its pages (Korean too); Ctrl+F finds a word in it and marks it; drag over a line, Ctrl+C, paste; pinch to zoom; close it on page 5 and open it: page 5 |
| Image Viewer (2026-12-16) | Headless only | See the Folder > Pictures: the strip has your photos, one taken upright is upright. Crop one, Save a Copy: the copy has its date in Info, the original is as it was. Pinch to zoom, swipe to the next |
| Camera: preview, photo, recording (2026-12-16) | No camera here | With a webcam (`webcamd`): the picture moves, a photo appears small at the side, a recording plays |
| Icons and the emoji window (2026-12-17) | Headless only | The bell and every icon in the taskbar, Quick Settings and Settings show, sharp, also in the light theme and high contrast. In Text Editor press Super+. : search "heart" or 하트, Enter types it, in colour; Esc gives the keyboard back. In Chromium it says it's copied, and Ctrl+V puts it in |
