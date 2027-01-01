# FreeBSD-X Platform Roadmap

## What comes next, in this order

*Decided by the user, 2026-12-27.* The features are there; much of it has only been proven in
tests and virtual machines. No new apps or features meanwhile: dependable before features, as
below.

1. **Proven on real hardware.** Installed from the USB stick on a second real computer (the
   installer, Recovery, disk encryption, the resets and Wi-Fi after installing have only run in
   virtual machines); one real update, and one real move from FreeBSD 15.1 to 15.2; the live
   checklist on the laptop (Sleep, brightness keys, swipes, headphones, HDMI, a USB stick).
   (Sections 6, 11 and 21.)
   Put off by the user, 2026-12-27: there's no spare computer. A way without one, for when it's
   taken up: installed onto an external USB drive from this laptop, with a stick that offers only
   USB drives, and no entry written to the computer's firmware for such a drive.
   (2026-12-29: written, `make-live.sh -U`, and passed in a virtual machine: installed on a drive
   beside a disk with a system of its own, started twice from it, that disk the same to the byte,
   `packaging/test-usb-install.sh`. The same day from a real stick onto a real 128 GB drive, the
   laptop's own disk left as it was. Left: that drive's system started and tried.)
   Shared folders too: a real Windows computer and a real network disk. Only made-up ones and a
   Samba server on the same machine have been tried.
2. **A first release on GitHub.** The updater, Recovery's Reinstall and the Install button for
   shared folders need a real place to download from. It needs the user's signing key and OK.
   With it, the SDK for app developers as a preview (section 24).
3. **Faster testing.** Four sessions queue for one 8 GB laptop, and a full run takes 40 minutes:
   a short run chosen by what changed, the full run once a night; a second machine for test runs.
   - [x] The short run's choice: `scripts/e2e-pick.py` follows a change through the build to the
     programs it's in, and names the scenarios that start them (a change in Files: 23 of 201).
     Not used in daily work yet.
   - [ ] The scenarios' fixed waits (about 600), the slowest scenarios first: wait for the thing
     itself. A fixed wait is too long on a quiet computer and too short on a busy one.
     (Added up, 2026-12-28: 336 s are waits on purpose, for what mustn't happen, and stay; the other
     540 s are in many small ones, about 3 minutes of a run three at a time. So: when a scenario is
     changed anyway, or fails on a busy computer.)
   - [x] (2026-12-28) The scenarios timed anew: `--jobs 3` takes 23 minutes (27 in three
     fixed parts, as the laptop's full runs were)
   - [x] (2026-12-28, scripts `e2e/BUSY.md`) A list of the tests that failed in a full run and passed alone, each with its cause.
     (One, 2026-12-27, was a real fault: a pause of the desktop typed a letter twice.)
   - [x] (2026-12-28) A short run, `--changed`, and several scenarios at a time, `--jobs N`
   - [x] (2026-12-28) Scenarios that mostly wait run beside the others: all of them in about 26
     minutes on the laptop, three at a time
4. **Battery and idle load, measured.** A test that fails when an idle desktop or app uses more
   of the processor than it should (2026-12-27: an app that draws every frame drew 250 a second,
   found by chance); hours on battery. And its pauses: since 2026-12-27 the log says when the
   desktop stood still for a quarter of a second or more, and whether it worked or waited. What a
   week of use shows chooses what leaves the main loop next.
   - [x] (2026-12-28) The test, `idle-load`: at most 4% of a core for the desktop and for each
     app, with nothing happening. It found Font Manager at 22%, now 1%.
   - [x] Every app laid its window out ten times a second when idle; cheap in most, not free.
     - [x] (2026-12-28) Once a second while no one can see it: ten open apps behind a locked
       screen went from 5.2% of a core to 0.8%.
     - [x] (2026-12-28) In sight, twice a second once nothing has changed for three seconds: the
       same ten went from 5.2% to 1.3%.
   - [ ] A dark screen. The laptop's own night at the sign-in screen, 2026-12-28: the desktop woke
     the processor 83 times a second for nothing, 0.25% of a core.
     - [x] (2026-12-28) Its timers go slowly while it's dark, and the sound mixer sleeps while no
       one plays (it went round 43 times a second, day and night).
     - [x] Measured on the laptop itself, over a night, 2026-12-29: 0.06% of a core. (Pausing
       the taskbar was tried and left out: its gain was too small to see.)
     - [x] (2026-12-29) That night showed the sign-in screen, busier than the desktop itself
       (0.26%): it and the lock screen never rested, and the bridge looked ten times a second.
       13 wake-ups a second are 6, and the bridge's 10 are 4. A paused video woke its player a
       hundred times a second, and doesn't now.
     - [x] (2026-12-29) While the screen is dark, those two are told so and draw nothing: 4
       wake-ups a second in a test (`sign-in-dark`). Not yet measured on the laptop overnight.
5. **The desktop server made safer, to the end** (section 20): contacts and the calendar, then
   the hardware services, then what was gained, measured.
6. **Later: apps simpler to write** (section 9).
7. **Later: a library for games** (section 23), on the 2D and 3D engines there are.
8. **Later: a code editor** (section 25), for writing FreeBSD-X apps on FreeBSD-X.

Also proposed, with no place in the order yet: Tab, Enter, Esc and the arrows looked at in the
Browser's pages, Installer, Recovery, Mail, Contacts and the Assistant. The first look, at the
other apps (2026-12-27), found about fifteen faults. (2026-12-29: Installer and Recovery work by
keyboard alone. Mail, Contacts and the Assistant too, tested since 2026-12-29: `mail-keys`,
`contacts-form-keys`, and Enter in `assistant-panel`. In the Browser's
pages eight gaps were found by reading, to be tried: a page's dialog doesn't take the keyboard,
`autofocus` does nothing, a slider has no arrows.)

Shortcuts (2026-12-29): each does one thing and no app hears its keys. Super+F is Files, Super+S
Settings, Super+D the desktop, Super+1 to 9 the taskbar's apps: named after our own apps.

## Now: dependable in daily use

*Written 2026-12-18.* The lists below are mostly ticked: the features are there. What
isn't yet is a desktop that can be used all day without tripping. One evening's ordinary
use (2026-12-17) found five faults that 169 unit tests and 57 desktop scenarios hadn't:
the wheel scrolled 15 times too fast, brightness was buried in a scrolling panel with Lock
under it, a locked screen woke every few minutes all night, the Installer in the launcher
couldn't start, and a test run took the live desktop's socket and broke sign-in.

So for now: **no new features until 1–4 are done**, and after that a feature is picked
because daily use showed it missing. In order:

### 1. Everything finished is on main
Work that exists on one machine only is work that can be lost, and that others rebase onto blind.
- [x] round2 (windows, the taskbar, Super opens the launcher, brightness kept across a restart;
      then the wheel's speed, the wake reason, Ctrl+Space) — tested, pushed
- [x] shell-restart (a shell that crashes or freezes is started again, windows kept) — rebased, tested, pushed
- [x] whole-messages (messages arrive whole; frozen-shell watch; `buildtype=debugoptimized` by default) — rebased, tested, pushed
- [x] The shell batches #21–#41 (the Start menu, Quick Settings, widgets board, snap layouts, Welcome and
      more) — each rebased onto the above and pushed once it has its pictures and the user's OK.
      With them: Wi-Fi shows as connected after a scan (the scan-done broadcast was empty), and
      the taskbar's app icons are drawn again (decoded before the shell's sandbox)
      (2026-12-18, up to xserver 6239143 and xshell 716597d; used daily since)
- [x] The Browser's animation and redraw fixes (an idle tab uses far less processor), then its tabs (2026-12-18, xweb cd1594e)

*Done when:* no workspace on the development machine is ahead of `origin/main`, and the nightly run is green on it.

### 2. Used every day, and what's hit is fixed
- [x] The desktop starts at boot on the development machine (xsessiond enabled), and is what's used
      (the ZenBook, since 2026-12-21: the sign-in screen comes up by itself)
- [x] A short log of what went wrong in use (`LIVE-CHECKLIST.md`, "What went wrong in use"), each entry closed by a fix **and a test that would have caught it**: started 2026-12-19 with 14, now 15; all closed (the overnight wake on 2026-12-24)
- [x] Locked overnight: the screen stays dark (2026-12-23/24: locked at 00:37, dark until the 06:10 restart;
      the log says what wakes it, `Screen on, woken by …`)
- [x] Locked 30 minutes and more, then unlocked (the ZenBook's own log, 2026-12-25: locked 1 hour
      53 minutes, and 46 minutes with the lid closed; each time unlocked seconds after waking, with
      no "Unlock refused" line, so at the first try. On 2026-12-23, after 28 minutes, the first
      try had been refused as a wrong password)

*Done when:* a week of daily use adds nothing new to the log.

### 3. A test run can't hurt the live desktop
- [x] The compositor doesn't unlink a socket another compositor is listening on (it says so and stops): checked before the seat or the screen is touched (`socket_claim.h`); only a dead socket is removed, never a file, and at the end only its own (2026-12-19; e2e socket-kept, unit socket_claim)
- [x] A headless run never defaults to the live socket (`/tmp/freebsdx.sock`): it must be given its own; `tools/check.sh` and `scripts/runtime_smoke_test.sh` now take one (the smoke test used to `pkill` every freebsdx) (2026-12-19)
- [x] The same for anything else a second instance shares with the first (state files, the session's log):
      fbx-startx runs one at a time (a lock: a second says so and touches nothing; it no longer
      removes the socket); the GPU timings go to the session log, not `~/.freebsdx-perf.log`; the
      Vulkan pipeline cache is per GPU and written whole (xserver 6aeb5e8)
- [x] Tests don't read the real computer: a headless desktop asks no pkg for updates (done: an
      update pending on the machine made shell-crash fail); look for the rest (Wi-Fi, weather, disks).
      Headless: no weather fetched; Wi-Fi only read (scan, join, forget aren't sent); disks were
      only listed; root actions were already refused (xserver 6aeb5e8)
- [x] Tests pick free ports: the Mail scenario's fake server binds fixed ones, and two runs at
      once collide ("Address already in use"); `assistant-chat` already binds port 0. Now the
      fake server asks for free ones (scripts 3816104)
- [x] Window tests wait for what they check, not for time: `taskbar-clicks` ("the window is at
      360") and `title-bar` ("at 1,0, not filling the screen") failed while two e2e runs shared
      the machine, and passed alone, twice. Now `locate_until` (title-bar, taskbar-clicks, snap),
      and `tab-session`/`websettings` wait for the Browser's processes to end (scripts 49997fb)
- [x] Build folders configured before 2026-12-18 are `debug` (-O0), where `xweb js` takes ~120 s,
      exactly its timeout, and times out under load (38 s in `debugoptimized`, the default now):
      `meson configure out --buildtype=debugoptimized` in each, or a longer timeout for that test.
      Now 480 s for `xweb js` in a `debug` folder (xweb meson.build). On the development
      machine on 2026-12-25 four were still `debug`: freebsd-x-next (`out`, `out-base`),
      freebsd-x-shellback and freebsd-x-split (`out`); each is its owner's to reconfigure

*Done when:* starting a second compositor by hand, with no environment set, leaves the first one working.

### 4. The log can be read after the fact
- [x] Every line carries the time (most have none: wakes couldn't be matched to input events): xlogd, one log per session with the shell and apps in it, the last 5 sessions kept; `xlog` reads it (xserver 21ae83f)
- [x] What matters is said once, at a level: started, signed in, locked, woke (and why), crashed, restarted: `[event]` lines, `xlog --events` (xserver 72baf13, include dfa8b83, xshell d29891f)
- [x] Frame-by-frame lines (`FrameReady`, `Painting frame`) are off unless asked for: they are most of the log (first frame only; `FBX_LOG_FRAMES=1`; xkit 2fde7f9)
- [x] The computer's own record, beside each person's: the events and xsessiond (whose output was thrown away) also go through syslog to `/var/log/freebsdx.log` (root and wheel, kept by newsyslog); `xlog --system`. The reader is `xlog` now (was `xlogs`) (xserver fa8960e, include 19e9ea9, packaging f578344)

*Done when:* "what happened at 03:10?" can be answered from the log alone.

### 5. Nothing blocks the desktop
The compositor already reports a handler that holds its loop too long (`slow XBus handler`).
- [x] `com.freebsdx.SysLog` op 1: 76–190 ms, several times a session — off the loop, its lines kept
      (xserver 6aec238; Disk, Network and Bluetooth too, each on a worker of its own). The e2e
      runs fail if one of them is slow on the loop again (scripts c9e4f74).
- [x] List the rest from a week's logs, and move each off the loop or make it quick. Left, each
      seen once in a week: AppSettings Get 121 ms (as the desktop started), Shown 277 ms, Fetch
      TabList 56/95 ms (in-memory work only), Audio SetVolume, Window op 1, BatteryHealth (86 ms
      each); the machine busy, not slow code (reading every manifest, which identifying an app
      does, measured: 1 ms). Lock Unlock 59–78 ms on every unlock is the password hash, slow on
      purpose; unlocking changes the screen anyway, so it stays. Look again if one repeats.
- [x] The network service's scan and connect threads broadcast when they finish: checked
      (2026-12-22): the status (wpa_cli, ifconfig: ~90 ms) is read on that thread; the broadcast
      holds the clients' lock only to send, each socket's send has its own lock and never
      blocks (accepted non-blocking), and the GetStatus that follows is on the network worker.
- [ ] Start to a usable taskbar: 0.58 s optimised (2.07 s at `-O0`); keep it under 1 s, measured locally.
      (The ZenBook's log, 2026-12-25 and 26: 0.52 to 0.57 s; 0.9 to 1.5 s only at the first
      start after a package was installed, fonts and graphics read anew.)
      The compositor logs "Taskbar drawn N ms after the desktop started" (the shell's first
      frame), so every real start shows it in the desktop's log; e2e `startup-time` and meson
      `startup time` hold the middle of three headless starts under 1 s (734 ms on the iMac,
      lavapipe, 2026-12-22). GitHub Actions is off in every repo (2026-12-19, by choice), so
      the local test runs are the check; `ci/build-test.sh` keeps a warn-only step for it in
      case CI comes back.

- [ ] The laptop's logs of 2026-12-25 to 27, read again: the volume held the loop up six times
      (up to 0.4 s, waiting for the sound chip); it has a worker now. Updates and disks were off
      the loop already, in newer code. Saved settings, file lists and the Browser's list of tabs
      (a dozen, one of 1.3 s) only touch memory: a slow call's line now says how many pages were
      read back from disk, so the next logs tell whether the laptop was short of it.
      (2026-12-28, 25 hours more: eleven slow calls, the longest 0.28 s; the volume, updates and disks
      among them are off the loop in newer code. The laptop was short of memory: about 7 GB read
      back from swap in 38 hours, with builds beside the desktop.)
      (2026-12-29 evening, on 202612291926: four slow calls, all with the processor busy elsewhere;
      but the desktop stood still about 0.65 s each time the screen went dark, eight times: the
      driver waited for the panel's power to go off. Fixed in xdrm, branch `panel-off-quick`
      (a9a77a9), for the next kmod; to be seen gone in the log after that.)
      (2026-12-30, on 202612300725: seventeen, mostly the processor busy or pages read back;
      the screen paused about 0.65 s each time it went dark, thirteen times, never when it came
      on: a9a77a9 was installed at 06:12 but the laptop had started at 00:37 on 087a095, so it
      hadn't run yet; the Browser session's `displaysOff()` takes it off the loop too. Of our own doing: a screen recording's start, three
      times 79-206 ms, as the spawn of xrecord waits for the new program, 0.2-90 ms on a loaded
      machine; xrecord now starts on a thread of its own. The sound's two (an app's stream
      opened, 111 and 193 ms), the clipboard's and the file chooser's each had pages read back
      from disk while the builds ran: the device opens in under 1 ms, nothing else in them waits.)
      (2026-12-30 evening, 20:21 to 23:04, the same desktop: sixteen pauses. Eleven 0.6 s after
      "Screen off", the old driver's, as above; three screen recordings starting, fixed in
      202612310014 (installed 06:17 on the 31st, runs from the desktop's next start); three "woke
      late" with builds running (the keyboard driver said it lagged too); one while switching away
      to sleep. And the Video Player's window took 1.55 s to open, the second time: the new "window
      N took T ms to open, M of it <step>" line will name the step.)
      (2026-12-31, 23:04 to 08:22, the same desktop, locked and dark all night: one pause, 0.63 s
      after "Screen off" at 23:03, the old driver's; one slow call, the network's list at 06:25,
      70 ms of waiting with none of its own, the processor busy with builds. The lid was shut
      at 06:22 and the desktop went on, as the lid is set to do nothing. Next: the logs after a
      start on 202612310014 and its kmod, to see the screen-off pause and the recordings' gone.)

*Done when:* a week's logs have no `slow XBus handler` line.

### 6. Proven on a second machine
Proven on an iMac (Radeon), and used daily on a ZenBook 13 laptop (Intel UHD 620, on our own
`xdrm_intel`); the laptop's own parts are checked with `scripts/laptop/CHECKLIST.md`.
- [x] The battery doesn't surprise: told at 20% and 10%, Battery Saver on by itself at 10% (off
      again plugged in), and nearly empty it locks and sleeps a minute later unless plugged in;
      time left and to full from the battery's own rate; charging and critical were misread
      (FreeBSD's state is bits) (xserver fa8960e, xshell b08b482; e2e `battery`)
- [x] Three-finger swipes for the desktop: show the desktop, switch apps, all windows (2026-12-21,
      xserver f786d7f and 1c247c9, xshell 9a28de8; e2e `swipes`; by hand on the ZenBook: the checklist)
- [x] Battery and plugged-in settings apart: screen off, sleep, brightness (2026-12-21, xserver
      6ebc2b1, Settings 0972867; e2e `power-each`; by hand on the ZenBook: the checklist)

Graphics drivers are where it will break.
- [ ] `scripts/laptop/CHECKLIST.md` run on the ZenBook; what fails, fixed
      (Its log answers three of the fifteen, 2026-12-26: the lid, asleep and awake four
      times; dark by itself, 36 times, woken only by a key or the lid; Bluetooth earbuds
      paired and playing. By hand still: the battery, sleep from the menu, the keys, an
      external screen, the touchpad, headphones, Wi-Fi off and on, battery against plugged in)
      (The logs of 2026-12-29 to 31 answer more. 1: unplugged and plugged in four times,
      each told, but on the 30-second look: that desktop started at 20:21 on the 30th, before
      the charger news from devd (07ae119, 23:21), which the installed package has; to be seen
      at once after the next start. 5: dark by itself 18 times, woken 16 times, always by a key
      or a monitor plugged in, never on its own. 10: the HDMI monitor woke the screen twice;
      its sound is still to be heard. 15: on battery and plugged in each kept 62%, as nothing
      was changed in between. 6 (heat) can't be read while builds run (71 °C at load 6); the
      processor picks its own speed (Intel Speed Shift: one level listed, 2000), and the
      profiles set its energy preference (epp 0 / 50 / 100), so they do change it.)
- [ ] `packaging/ANOTHER-MACHINE.md` followed start to finish on an Intel and on a newer AMD machine
- [ ] What's found, fixed; the remote-test suite (`scripts/remote-test`) run against each
- [ ] The text console draws through xdrm, as Linux's fbcon does on a DRM driver's fbdev and
      FreeBSD's drm-kmod does with vt_fb: xdrm gives vt(4) a framebuffer of its own instead of
      the firmware's picture, so the console keeps working once a driver changes the mode or
      the firmware's picture can't be kept (xdrm_intel first; on the iMac the console already
      shares the firmware's mode). Done when: a VT switch and back, a panic message and sleep
      from the console, on the iMac and the ZenBook; `set xdrm_*.skip=1` still boots without;
      the iMac's VT switch (xdrm_radeon handing the firmware's mode back) never regresses on
      the way. Laptop session; the lead reviews how the compositor gives the console back.
      2026-12-25: in xdrm, off by default (`hw.xdrm.fbcon=1`); switching, reloading and a
      panic message pass in a bhyve VM with xdrm_fb. On the ZenBook (xdrm_intel) the same day:
      sharp text, there and back twice, the lid, and one sleep of 2 minutes, with no driver
      errors; it stays on there. Left: a panic message on the ZenBook, then on by default for
      Intel, then xdrm_radeon.
- [ ] The port (`packaging/ports`): pinned to the 202612282129 package (2026-12-29), with a complete `pkg-plist` (32
      files were missing, `freebsdx-session` among them), the same post-install step as
      `mkpkg.sh` (one file), and a note from `mkpkg.sh` when the list falls behind. It
      configures from the GitHub sources alone. Built whole with our own ffmpeg and
      llama.cpp, 2026-12-29: every file of the package, the same needs, `test-sdk.sh` passes.
      Left: installing it for real, and poudriere (a clean computer)

*Done when:* the same package installs and passes the remote suite on three machines.

### 7. Files small enough to work in
Moves only: no behaviour changes, one area a commit, the full test run after each. Each
waits for the work queued on its file, since a split makes every unpushed change to it
a rebase by hand.
- [x] `scripts/headless-e2e.py` (7,950 lines) into a shared helper module and one file per
      group of scenarios (scripts 2b4c061: scripts/e2e/, base + fakes + eight areas)
- [x] `core/xshell/src/main.cc` (11,800 lines; the taskbar, launcher, Quick Settings,
      notifications and app tracking in one file, where sessions collide) into one file per
      area (xshell d73ce38, 2e54105, b91918e: 3,052 lines to 1,131, eleven new shell_*.cc
      files plus shell_tiles.h and shell_taskbar_theme.h; what's left is putting it together)
- [x] `sdk/xkit/src/widget.cc` (4,300 lines, every widget) into one file per widget family
      (xkit ddb65bb: nine files of 150–850 lines)
- [x] A `Spacer` honours flex grow and basis (xkit 19d9aeb: grow, basis and margin, as any widget's;
      every app checked: only Settings' accounts row set them, and its Remove now sits at the right;
      a `ContainerWidget`'s padding, ignored the same way, was fixed: d5d339b)
- [x] `core/wayland-bridge/src/wayland_bridge.cc` (4,100 lines) by protocol (2026-12-26: nine
      files, the largest of 844 lines)
- [ ] The web engine's largest (`style.cc`, `layout.cc`, `xweb_view.cc`: 6,700–8,300 each)
      only if the Browser work asks for it: they're self-contained

*Done when:* no file that several people change is over about 3,000 lines.

### 8. Then features, chosen by use
Candidates seen so far, none started: the installer (now step 11); a debug overlay for frame times; per-device
pointer settings (the trembling mouse).

Started ahead of steps 1–4, picked by the user (2026-12-19): **phones (MTP) and cameras
(PTP)** next to USB sticks. Our own MIT client (`ptp.h`, `mtp_session.h`, `mtp_tree.h`)
over the base system's libusb, run as `xmtp`, one per device, as the user, in Capsicum;
xsessiond's `media.grant` hands it the device's nodes for the seat owner only, and takes
them back when the session ends. Files shows it as `/media/<name>`, not on disk: browse,
copy off and on, new folder, delete (for good: said first), open (a copy in
~/.cache/freebsdx/devices). Tested on a made-up device (MTP over packets, with and without
zero-length packets; e2e `phones`). Not yet: a real phone and camera; rename and move on
the device; GetObjectPropList for folders of thousands of photos (each is asked for now).
(The GPL FUSE tools, jmtpfs and gphotofs, were set aside for their licences.)

### 9. Apps describe their screen from their state (as in Flutter)
For app developers. Today an app builds its widget tree once and then changes it by hand
(`label->setText(…)`, rebuilding a list of children itself), and the bugs we keep fixing
come from that: a button left enabled, a list rebuilt under a click. Instead an app says
what the screen *is* for its state, and the toolkit works out what changed.

The toolkit already has Flutter's layers (widget → element → render node) and reuses an
element when the *same widget object* comes back. What's missing is the rest:
- [x] (2026-12-26) Reconcile by widget type and an optional key, not by object, so a freshly built tree
      keeps its elements, and with them focus, scroll position, the caret and half-typed
      text; containers update their children in place (today an update rebuilds them all)
- [x] (2026-12-26) `Component`: a widget with state and a `build()`; `setState()` marks it, and the next
      frame rebuilds that component's subtree only
- [x] (2026-12-28, `xkit/ui.h`) A short way to write trees: `Column{ Text("Hi"), Button("OK", onOk) }.padding(16)`
      next to today's `make_shared<FlexColumn>(std::vector<…>{…})`, which keeps working
- [x] (2026-12-31) What a callback may hold: `Component::whileHere(fn)` and `fromAnywhere(fn)`
      are `fn` while the component is there and nothing after, for whatever answers later (a
      download, a thread, a timer); the guide says so, a test ends a component with its
      callbacks still waiting, and Calculator's kept settings come in through it. (C++ can't
      forbid a `[this]`: it's a tool and a rule, not the compiler's.)
- [x] (2026-12-31) Focus and keys as each control's contract, in the guide ("Keys on controls")
      and tested (`KeysOnControls`): a held Enter or Space is one press except on a number's −
      and +; only plain Enter and Space press; Esc is a dialog's Cancel where it has one; a
      section's header and radio buttons work from the keyboard; disabled ones do nothing.
      Left: plain list rows aren't Tab stops (a switch in such a row would stop being one);
      the arrows don't move among segments, tabs and table rows.
- [ ] Proven on Calculator and one Settings page: both were written this way on 2026-12-26
      (Calculator's window; Settings' Notifications page) and their e2e pass. Not shown yet:
      that a frame takes no longer than before.
- [ ] A guide in the SDK (written 2026-12-27, with both starter apps made this way); new apps use it, old ones move when they're next changed
- [x] (2026-12-29, `Value<T>` in `xkit/component.h`) Values that have the screen said again by themselves when they change, over `setState()`
- [ ] Maybe later: reloading an app's UI without restarting it (hot reload)

After 1–4 and the `widget.cc` split (item 7). Done when: Calculator and a Settings page
are written this way, and the guide shows a new app built with it.

### 10. One look: a design system every app draws from
The values are in `sdk/xkit/docs/DESIGN.md`. Today the apps and shell type in 106 colours,
10 text sizes and 6 corner radii, and the theme offers four colours, so each app picks its own.
- [x] The theme carries the guide's colour roles (`surfaceRaised`, `border`, `textSecondary`,
      `accentFill`, `onAccent`, `success`, `warning`, `danger`) for dark and light and each accent,
      with a unit test that every text role reads at 4.5:1 on every surface
- [x] An app can set a role, not a copy of its colour (`setColor(ThemeRole::TextSecondary)`),
      so it follows a switch of dark mode or accent; the shell's colours are roles, its blues
      the accent's (`accentText`, `accentFill`, `accentSubtle`), and `contrast` runs with each accent
- [x] Named spacing (4–32), radii (6, 12, pill) and text styles (caption 11 to largeTitle 24)
      (xkit 602b78f: `space::`, `radius::`, `TextRole`, `textSize()`); body text 12 to 13 goes
      with each app below
- [x] A check that counts typed colours, sizes and radii in apps and the shell, failing when
      the count rises (`scripts/lint-design.py`, the unit test `design lint`, counts in
      `scripts/design-counts.txt`: on 2026-12-24, 567 colours, 741 sizes, 138 radii)
- [ ] Then the count brought down, app by app, with the shell first; `lint-design.py --list xshell`
      shows each
  - [x] The shell's colours: 131 down to 6 (xshell 9e50595; the theme's new `hover` and `pressed`,
        xkit 465c4fb). Left: the sticky notes' five and the network chart's line, categories
  - [x] The shell's sizes and radii: 197 to 2 and 52 to 6 (xshell 30a36fb, 9fc8347). Left: the
        two display numbers (34, 44) and the marks and thin bars (1.5–4)
  - [x] Settings: 128 sizes to 1, its 5 colours and 4 radii to none (Settings b71ff9d)
  - [x] Calendar and Mail: 82 colours to 2 (birthdays' and events' own), their sizes and radii
        to none; both follow light mode now (Calendar 9324d33, Mail dbacdc6). On 2026-12-24
        what's left is 353 colours, 373 sizes, 80 radii
  - [x] The toolkit's own widgets on named sizes and radii, and the check counts them now
        (xkit 9054ecf); menus, drop-down lists, tooltips and dialogs on a raised card with an
        edge and shadow (xkit 53d89d4); buttons and menu rows lit under the pointer (xkit
        aca0859, xserver f4e031d)
  - [x] Disk Manager, Installer and Font Manager: 87 colours and 48 sizes to none, but for
        the Installer's five display headings (DiskManager c83d181, Installer 4f2fb97,
        FontManager cb0c1ea). On 2026-12-25 what's left is 303 colours, 331 sizes, 80 radii
  - [ ] Next: the remaining apps, largest count first (`lint-design.py` lists them)
- [ ] Shared components: main and secondary buttons, grouped Settings lists, fields with
      their error line, empty states; Settings and Files converted first
- [ ] A monochrome icon set drawn by xkit in theme colours, replacing the emoji in the shell
  - [x] Icons in four weights, picked by the text's own, and centred on its capitals; a heavier line never closes an icon's holes (2026-12-19; unit xrender icons; the rules are in `sdk/xkit/docs/DESIGN.md`, Icons)
  - [x] Colour: icons in layers, each in a colour of the theme (OpenType COLR/CPAL); Files'
        folders, documents, home, trash, snapshots and drives are such icons now, and follow
        the accent (2026-12-19, xrender 81e8cc3)
  - [x] Values: Wi-Fi, volume and battery with their parts lit up to the level, the rest faint
        (`iconAt`), in the taskbar, Quick Settings and the volume pop-up (2026-12-19)
  - [ ] Small motion (a bounce when a notice comes, a pulse while connecting; none with
        Reduce Motion). (The Welcome app's Wi-Fi list and the lock screen's Wi-Fi icon are on
        `iconAt` since 2026-12-26.)
  - [ ] Redraw the ones that hold back in bold (file, bed, rocket, showers, battery, thermometer)
      (they don't follow the theme and vanish where the emoji font is missing)
- [ ] Korean text that never depends on a package (before, with no Korean font installed,
      every Hangul letter was drawn as nothing, in every app)
  - [x] An open Korean font shipped with the desktop: NanumGothic Regular and Bold (SIL OFL),
        in `share/freebsdx/fonts`, used only when the system has no font with Hangul; a log
        warning when Korean text has no font at all (sdk/xrender/fonts)
  - [x] Korean fonts on a system the installer made, with no network: nothing more to add.
        The desktop's package brings NanumGothic and X Hangul itself and depends on
        `noto-sans-kr`, which is among the stick's 389 packages (2026-12-25; checked in the
        installed system of the virtual machine test: `pkg check -d -a` clean)
  - [ ] To consider: a Korean font of our own, in the weights the icons have. All 11,172
        syllables are needed; built by rule from the jamo (initial, vowel, final, as the icons
        are drawn from `icons.txt`) they come out uneven, as each jamo's shape changes with the
        syllable it is in, so it would want a designer's hand per jamo set, not only code
        (studied 2026-12-25, with an English font too: `OWN-FONTS.md`)
- [x] Each converted screen looked at in dark and light, the three accents, 100% and 200%,
      and with the screen reader; `contrast` and `layout-audit` cover the apps, not only the shell
      (2026-12-23: `layout-audit-200` in English and Korean, text that wraps; the screen
      reader's role and state words and the compositor's own in Korean; the login screen)
- [ ] Translucent panels as an option, on only when a graphics chip draws (not in software)

Goes with item 9: an app moved to `build()` is moved to the tokens in the same change.

*Done when:* no app or shell file types a colour, and the `contrast` scenario passes on every
app in both themes.

---

### 11. A graphical installer: from a USB stick to FreeBSD-X on the disk
Added 2026-12-19, at the user's request. Today FreeBSD-X goes on an installed FreeBSD
(`packaging/ANOTHER-MACHINE.md`: FreeBSD first, then the package by hand). The aim: boot
a USB stick, see the desktop, click Install, answer five questions, restart into
FreeBSD-X. `packaging/make-live.sh` makes the stick (it replaced the old `make-iso.sh`
and `make-usb.sh`), and `packaging/test-installer.sh` installs from it in a virtual
machine and starts what was installed.

How it's split: the app only asks and shows. A small root helper (`xinstalld`, on the
live stick only, started by xsessiond) makes the partitions and the ZFS pool, installs
FreeBSD, the desktop and the Wi-Fi firmware from the packages on the stick, and reports
each step. What it does is a plan (`install_plan.h`), checked by unit tests. The app
stays in Capsicum and never touches a disk itself.
- [ ] **The live image.** `make-live.sh` builds a FreeBSD 15.x image that boots (UEFI
      today; BIOS too in the end) straight to the FreeBSD-X desktop as a guest, with the
      Installer open, and carries FreeBSD's and FreeBSD-X's packages, so installing needs
      no network. Built by a script anyone can run; no `--mock`.
      Begun 2026-12-25: `packaging/make-live.sh` makes the stick without root, UEFI only;
      in a bhyve VM it starts to the sign-in screen, signs in and shows the desktop
      (`test-live.sh`). Since then: it signs "live" in by itself, lists the Installer, and
      carries the 389 packages to install from (3 GB), and the Installer is open when the
      desktop comes up. Firmware for newer Wi-Fi cards (Intel iwlwifi, Realtek rtw88 and
      rtw89, MediaTek mt76, Qualcomm ath10k) is on the stick and installed to the disk
      (2026-12-25, virtual machine: 394 packages installed; no such card tried). BIOS too since
      2026-12-26, to try FreeBSD-X (`bios-loader.sh`: FreeBSD's own BIOS loader has no
      graphics; started in QEMU). Left: a start on a real computer.
- [x] **The questions**, one page each, Back on every one:
      language and keyboard; Wi-Fi (optional: only for updates afterwards); the disk
      (each by model, size and what's on it now; never the stick it booted from); name,
      user, password (and whether it's also root's); time zone (guessed, from the network
      when there is one). (No Wi-Fi page yet; the time zone starts from the language's country.)
- [x] **One clear warning before anything is written:** the disk's model and size, "everything
      on it will be erased", and Install / Go Back. Nothing touches the disk before it.
- [ ] **The install:** whole disk, GPT, ZFS (UFS as a choice; encryption with GELI as a
      choice), boot loader for UEFI and BIOS; base sets, then the FreeBSD-X package from the
      stick; the user made, in `wheel` and `video`; `xsessiond` and the login screen enabled.
      Progress by step, with the log a click away; on failure, what failed in words and
      the log saved to the stick.
      2026-12-25: whole disk, GPT, ZFS, UEFI, by `xinstalld` with `pkg --rootdir` from the
      stick's packages (not bsdinstall); the language and keyboard chosen are the installed
      system's; where Windows was, the computer's clock is taken as local time, as Windows
      kept it. 2026-12-26: the log is a click away ("Show details": the last steps while it
      installs, the last 200 lines when it fails or is stopped; it stays on the stick in
      /var/log/freebsdx-install.log), and the time zone page asks whether the computer's
      own clock keeps local time, for where no Windows gives it away.
      A failed try's log is kept beside the next one's (.1).
      2026-12-26: "Encrypt the disk" on the page where the disk is chosen (GELI, swap too;
      the loader asks for its password at each start, and Recovery before anything else),
      passed in bhyve with `packaging/test-installer.sh -e`. The installer says so on a
      computer with a BIOS, before anything is erased.
      The disk's password can be changed in Settings > Accounts (the new one tried in a
      second key slot before the old one goes).
      2026-12-26: the installed system finds its updates: the desktop's and its drivers' from
      the release (`make-live.sh -K`, `packaging/mkupdates.sh`), FreeBSD's security updates
      from FreeBSD's own repository, all with Settings' one button and a restore point.
      It looks once a day and says so when there's something (a switch in Settings; nothing is
      installed by itself).
      FreeBSD's loader on the EFI partition is renewed with them, when it's its own (still
      to be seen in a virtual machine).
      Moving on to the next FreeBSD release: with the same button, once we've tried that release
      and listed it (2026-12-27: tested with made-up updates; a real move not tried yet).
      Wi-Fi works on a computer just installed: it had none, as nothing made the adapter ready
      (`freebsdx_wifi`, 2026-12-27; not yet on a real computer).
      2026-12-29: one name for each partition, as FreeBSD's own installer has it: a disk that had
      changed its place didn't start, as `fstab`'s names for it were gone.
      And an EFI partition that can't be checked or mounted no longer stops the start (after a USB
      drive was pulled out, say): it's said in the log.
      Left: UFS as a choice; BIOS
      (the boot code is put on the disk but was never tried, and FreeBSD's loader there
      shows no graphics).
- [x] **Done:** Restart; the stick can be taken out; first boot reaches the login screen
- [ ] **Tests:** a dry-run helper (it writes the installerconfig and reports made-up
      progress, touching no disk) for desktop tests of every page, Back, the warning and a
      failure; a unit test that the installerconfig is right for each choice; the real
      thing installed in a bhyve VM by a script (`scripts/install-test`), booted, and the
      login screen checked, before each release.
      2026-12-25: all there but in other places: `FBX_INSTALL_DRY` and the `installer` e2e,
      `install_plan_test`, and `packaging/test-installer.sh` (passed in bhyve: installed,
      started from the disk alone, sign-in screen, signed in, desktop).
      2026-12-26: the `installer` e2e goes Back and forward, and has a step fail (what
      failed in words, the log a click away), then installs to the end.
- [x] The open fault (the Installer in the launcher couldn't start, 2026-12-17) gets its test;
      the Installer is listed again only on the live image
- [ ] **A recovery partition** (as macOS Recovery), added 2026-12-19 at the user's request.
      The installer's live image, about 1 GB, on a partition of its own that the installer
      makes; reached from "Recovery" in the boot menu, and started by itself when the system
      has failed to boot twice (the loader's boot-once). Its first screen offers:
      - *Reinstall over the network:* the newest base sets and FreeBSD-X package, fetched
        and their signatures checked, installed keeping /home
      - *Go back to an earlier version:* ZFS boot environments, one made by the update tool
        before each update, the last three kept; also in the boot menu
      - *Repair:* check the disk (`zpool scrub`), reset a password, a terminal
      - *Copy files to a USB stick*, and *erase the disk* (to give the machine away)
      Nothing there without an administrator's password, or the disk's passphrase when it's
      encrypted. Wi-Fi as the installed system had it (its networks copied over at each
      update); Ethernet as it comes. The update tool refreshes the partition only after the
      new version has booted once, so one bad update can't break both. Tested in the same
      bhyve VM as the install: each choice, and the start after two failed boots.
      2026-12-26: the installer makes the partition (3 GB, on disks of 20 GB and more), with
      "Recovery" in the boot menu; it starts by itself after two starts that failed. The
      Recovery app and its root helper (`xrecoverd`) check the disk, go back to an earlier
      version and set a new password, after an administrator's password. Tested in bhyve by
      `packaging/test-installer.sh`, four starts: installed, two failures made up, repaired
      by itself in Recovery, started again. It copies a person's files to a USB stick too, and says what
      couldn't be copied. Left: a real computer; reinstalling (written, but
      nothing to download until there's a release on GitHub Releases); a terminal.
      2026-12-27: the update tool refreshes the partition once the system has started with the
      update, and copies the Wi-Fi networks to it (not when the disk is encrypted: the
      partition isn't). Still to be seen in a virtual machine.
      - [ ] **On USB drives too** (asked for by the user, 2026-12-29): installing onto a USB drive
        makes its recovery partition as well (3 GB, on drives of 20 GB and more). Left out so far
        because Recovery finds the system by names every computer's own disk has (`fbx-recovery`,
        the pool `zroot`): with the drive in a computer that has FreeBSD-X, one could repair, reset
        or erase the other's. So the drive's mark goes into all of them: the partition's name, the
        boot menu's entry and the start by itself after two failed ones (`local.lua`), Recovery and
        `xrecoverd`, and the update tool that refreshes it; each works only on the disk it was
        started from. Tested in a virtual machine with FreeBSD-X on both the computer's disk and
        the drive: repair, reset and erase from either one's Recovery leave the other the same to
        the byte. After: folding in Code, the new images and the next package.
      Not planned: recovery from the firmware over the internet with an empty disk (Macs can,
      their firmware does it; PCs mostly can't, and iPXE is GPL): a stick from `make-live.sh`
      is the answer there.
- Later, not in this step: keeping another system on the disk (dual boot), installing
  from the running desktop to a second disk, choosing apps to install.

*Done when:* on the iMac's spare disk and in a VM, a stick made by `make-live.sh` installs
FreeBSD-X with nothing typed outside the Installer, and the first boot reaches the login
screen.

---

### 12. XTFS, the X Transfer File System: a light exchange file system of our own (MIT)
Added 2026-12-19, at the user's request, to be considered later;
started 2026-12-25, and called XFAT until then. exFAT's drivers on FreeBSD
are GPL and its patents are licensed around Linux (OIN); XTFS is a format of our own instead,
as simple as FAT, not compatible with FAT32 or exFAT on disk, and made to survive a
stick pulled out or the power cut. (Cameras, phones and TVs will still write FAT32 or exFAT:
reading those stays a separate question.)

Design (v0.1 draft, 4 KB blocks):
- Two superblocks, A and B, written in turn (ping-pong): magic `XTFSv1\0\0`, version,
  block size, a generation counted up at each commit, total and free blocks, where the
  bitmap and the root directory are, CRC32C. Mounting takes the valid one with the higher
  generation. Metadata checksummed (CRC32C), no full journal.
- An allocation bitmap, a bit a block (32 MB for 1 TB), kept in memory once mounted.
- Files as extents (start block, length), not cluster chains: a few inline in the entry,
  an indirect extent block only for a fragmented file. Sizes 64-bit.
- Directory entries: a 64-byte fixed header (type, id, size, UTC times in ns, mode bits),
  then the name in UTF-8, padded to 4 bytes. Names compared byte for byte (case-sensitive),
  no up-case table. Owner and group overridable at mount (`-o uid=,gid=`).

Steps:
- [x] A spec (`docs/xtfs.md`): every structure byte by byte, and how a commit is ordered so
      a cut at any point leaves either the old state or the new one
- [x] `libxtfs`: the core in plain C, no OS in it, under MIT
- [x] In user space first: `newfs_xtfs`, `fsck_xtfs` (bitmap, extents and checksums checked)
      and `mount_xtfs` over fusefs; tests that cut the power at every write of a commit
      (on an image), fill the disk, write very large files and clashing names
      (2026-12-25: 62 of 62 checks on real mounts in a virtual machine; 46 of 46 on a real card in a USB reader, pulled out three times; all of it in `freebsd-x/xtfs`)
- [x] Format a stick as XTFS (in Disk Manager, not from Files), and open one, by the root
      service (2026-12-25: 56 of 56 checks in a virtual machine; not yet on a real stick)
- [x] An XTFS stick's name where sticks are listed (2026-12-26; root reads it, `disk.name`; not
      yet on a real stick: the next package)
- [x] Then a kernel module (`xtfs.ko`, vfsops and vnodeops; 2026-12-25: 51 of 51 on a real card, 115 of 115 checks in a
      virtual machine, on FreeBSD's kernel and on one with INVARIANTS and WITNESS). Left:
      NFS export, read-only to writable without an unmount, read-ahead
- [ ] Other systems through `libxtfs`: Linux libfuse, macFUSE, WinFsp (and what case-sensitive
      names mean where the system's aren't)
- `mount_xtfs` speaks to `/dev/fuse` from our own code: no libfuse (LGPL), so the tools stay MIT
- To check before it's published: that the name XTFS isn't taken

*Done when:* a stick formatted XTFS on FreeBSD-X is read and written on FreeBSD-X and one
other system, and the power-cut test never leaves it unreadable or with a file that's wrong.

---

### 13. The Browser, as Edge has it
On our own engine (`sdk/xweb`; the Browser is `sdk/xweb/tools/xweb_view.cc`). The user wants
it to look and work like Edge on Windows 11. Each step: pictures first, a full verify, then
pushed with the user's OK.
- [x] Tabs, a process each, in one window; Ctrl+click opens one behind (xweb cd1594e)
- [x] A blank New tab page, Ctrl+T and + (xweb d95d22c)
- [x] Tab row, toolbar and new tab in the theme's navy (xweb 4214721)
- [x] Find on page: Ctrl+F, Enter or F3, Shift+Enter, Esc (xweb 3797c21)
- [x] Zoom: Ctrl+plus, minus and 0, Ctrl+wheel, 25–500%, kept for each site (xweb 5f4ba2f)
- [x] Right-click menu for links, images, fields and the page (xweb 671e977)
- [x] Downloads: kept by the compositor (closing the tab doesn't end one), streamed to
      ~/Downloads with no size limit; the list (↓, Ctrl+J) with progress, Cancel, Open and
      Show in folder (2026-12-19, xweb 46e4f80; e2e `downloads`)
- [x] Favourites and history: Ctrl+D or the star in the address field, the Favourites panel
      (Ctrl+Shift+O, Ctrl+H) with search and Clear all, suggestions under the address field
      from both; kept by the compositor's WebData service in ~/.freebsdx/browser (core b7c1b7c,
      xweb e59ac6a; e2e `bookmarks`). Not yet: a favourites bar under the toolbar
- [x] Reopen a closed tab (Ctrl+Shift+T), and the session's tabs back on start (web pages and
      new tabs only); Alt+D and F6 to the address field, Esc puts it back; what's typed in it
      comes before the page's own work (core 6be3496, xweb 0d271c4 and 5af00d2; e2e `tab-session`)
- [x] Selecting text: a drag, a double-click's word, a triple-click's paragraph, Ctrl+A;
      Ctrl+C and the menu's Copy; part of a field's text by drag, Shift+click and Shift+arrows,
      with Cut and Copy on it (2026-12-20, xweb 87f18a8; e2e `select`)
- [x] Print (Ctrl+P, or Print… in the menu) through the print service, and Save as PDF: laid
      out again for the paper with the page's print rules, no line cut between pages, text
      kept as text, backgrounds not printed, date, title, address and "1 / 3" on each page
      (2026-12-20, xkit 50189ac, xweb 6fc3298; e2e `webprint`). Not yet: links in the PDF,
      iframes, fixed headers on every page
- [x] PDFs opened in the PDF Viewer: a PDF gone to is kept in Downloads and opened there
      once it's here; one sent as an attachment is only downloaded (2026-12-20, core 51e2086,
      xkit 8830ea4, xweb 701367d; e2e `webpdf`)
- [x] A Settings page for it (the panel's third part): the search engine, default zoom, ask
      where to save, clear history and cookies (e2e `websettings`; its notes wrap, xweb 8f4f7b0)
- [x] Back, Forward, Reload as icons and a Home button (Alt+Home: the new tab's page), with
      a house of our own in the icon set; a main menu (⋮) at the toolbar's right end, as
      Chromium's: New tab, Favourites, History, Downloads, Zoom, Find, Print, Settings, Open
      in Chromium; Settings is found there, and the word buttons left the toolbar
      (2026-12-27, xweb 07f0df0, xrender 2652076; the Browser's scenarios and layout-audit-200)
- [x] Pages make their own sound: Web Audio (games, music tools), on our own mixer; sound
      files decoded two at a time with bounds for each and for the page (2026-12-31, xweb
      72d1b3a, xkit e1bfd75; e2e `web-synth`). Not yet: the microphone, a page's own video or
      sound element in its graph, AudioWorklet
- [x] Text as pages ask for it: justified to both edges, tab stops, words too long for their
      line broken (overflow-wrap), word-spacing, wrapping and spaces kept apart, capitals in
      every alphabet, a page's own quote marks; copied paragraphs whole with a blank line
      between, and nothing copied that isn't to be selected; scroll bars a page hides stay
      hidden; fields marked wrong only once answered (2026-12-31, xweb 72d1b3a; e2e `select`,
      `web-selection`)
- [x] A page gives back the memory it's done with: removed elements are emptied and their
      memory returned to the system, and shaped text is kept by its size, 8 MB at most, in
      every app. A busy chat page after 100 s: 460 MB before, 351 MB after (2026-12-31, xweb
      30a91ef, xkit d54ee6e). Freed memory isn't held either
      (malloc's retain:false, xweb a01fe52): over minutes 260-317 MB, not 550, for about 2% more
      processor time
- [x] A half filled form can be kept and put back: the engine's part (2026-12-31, xweb 30a91ef)
- [x] A page wider than the window scrolls sideways: Shift and the wheel, a touchpad, Left and
      Right, a bar along the bottom, and its scripts; Back comes to where it was (2026-12-31,
      xweb b801948, xkit 259c051; e2e `web-page-across`). Not tried on a real touchpad yet
- [x] A press on the page takes the keyboard from the address field (2026-12-31, xweb 7f8c9b1;
      e2e `web-page-keys-back`), and Korean is seen in a page as each letter is put together
      (xweb a8bfdd6; e2e `web-korean-composing`)
- [x] A video goes on while the page's scripts keep it busy: 20 to 30 pictures a second as a
      YouTube page starts, mostly 2 to 12 before; the start itself ends some 3 s later
      (2026-12-31, xweb 7c45b0b, xkit 0fe3f89; e2e `webvideo-busy`)
- [x] Settings > Network: a long list of networks stays in its card (2026-12-31, xkit 6345c97;
      e2e `settings-networks`)
- [x] Shift+Space is a space; Ctrl+Space and the Hangul key switch the language (2026-12-31,
      xserver b856bf2)
- Not yet, beside Chromium: a new window and a private one, a favourites bar, a menu on a tab
  (reload, duplicate, close the others), "Save image as" and "View page source", tooltips,
  full screen (F11); in Settings: what opens at start, a home page's address, the sites'
  permissions. An idle tab draws without rest (naver.com: most of a core in software, also
  minimized): the browser session has it
- [ ] The camera and the microphone for web pages (asked for 2026-12-27): today a page can use
      neither, so a video call's site can't see or hear the user. In parts:
  - [ ] the engine: `navigator.mediaDevices.getUserMedia` and `enumerateDevices`, a
        `MediaStream` shown in a `<video>` and drawn to a canvas; the pictures from the
        compositor's Camera service, the sound from the desktop's microphone (the browser
        session's; a tab's sandbox opens no device itself)
  - [ ] the Browser: asked each time a site first wants one ("naver.com wants to use your
        camera": Allow, Block), a sign in the address field and on the tab while one is in
        use, and the answer kept for the site
  - [ ] Settings: the sites allowed and blocked, to look through and change
  - [ ] then, for calls themselves: WebRTC (a far larger piece; not planned yet)
  - On the iMac no camera is seen at all yet: webcamd isn't installed (no /dev/video0), and
    its FaceTime camera is untried
- (2026-12-28) A pointer shape lost in every app was this: over a window's own edge the desktop
  shows its arrows, and back inside the plain arrow stayed over a text field. The desktop keeps
  what the app asked for last. Back from the taskbar or another window it was right already
- Open: no "Save link as…" (downloads always go to Downloads: ask the user); a POST answered
  with a file still says it can't be shown; a download link on another site is first handed
  to a new process; zoomed SVG and canvas pictures are a little soft

---

### 14. Bluetooth audio: headphones and the headset microphone (xblued)
Added 2026-12-20, at the user's request: their QCY T13 earbuds (Bluetooth 5.1, music and
calls) for listening and for talking to the Assistant. Who does it (since 2026-12-20, the
user's choice): the "FreeBSD-x development" session all of it, xblued, sound and the
microphone (steps 1–4); the Assistant session the Assistant's side, once the earbuds'
microphone is an input like any other. Each step ends with a live test on the T13; root
steps are the user's to run.

What there is (2026-12-20):
- The adapter is a Broadcom, HCI/LMP 2.1 (`ubt0`, not the Intel 8265 xblued's design
  assumed). Its feature bits have Secure Simple Pairing, SCO with CVSD, transparent SCO
  data, and eSCO (EV3–EV5, EDR 2/3 Mb/s). It drops some devices' answers to extended
  inquiry (mode 2), the T13's among them: xblued asks for results with RSSI (mode 1)
- Pairing and A2DP need no kernel change: FreeBSD 15's `ng_hci`, `ng_l2cap` and
  `ng_btsocket` carry them as they are. xblued's reset leaves `ng_hci` "not ready" (every
  L2CAP connection refused) until the node is marked initialized again, as
  `rc.d/bluetooth` does: xblued does that now
- The microphone (SCO) does need kernel work (found 2026-12-21):
  - `rc.d/bluetooth` never wires the voice sockets to the adapter (`btsock_sco`):
    connecting one gives "No route to host". xblued wires them now
  - `ng_ubt` sets the voice interface's largest USB setting once, at attach, instead of
    the one for the voice links open (as the USB Bluetooth spec and Linux have it): with
    one link, its data came through misframed, and sending to the earbuds crashed the
    adapter off the USB bus
  - `ng_ubt` copies each USB frame's second SCO packet from the frame's start, not from
    where the first ended: every packet began with its own header and lost its last 3
    bytes. FreeBSD's stock driver can't have carried a headset microphone's audio
  - Both fixed in a patched `ng_ubt` (about 170 lines, tested on the iMac, loaded by hand
    for now; the patch not in a repo yet). To be offered to FreeBSD; till it's in a
    release, FreeBSD-X would ship the module
- `hcsecd` can't do Secure Simple Pairing, which current headsets expect: it stays off
  (xblued replaces it)
- The T13 takes SBC up to bitpool 38 (44.1 kHz joint stereo) and has a second endpoint
  (likely AAC, unused)

Steps:
- [x] 1. xblued on this Broadcom: power, discovery, the T13 found by its name (2026-12-20)
- [x] 2. Pairing: Secure Simple Pairing (Just Works: the T13 has no screen), link keys kept
      (in xblued's device list, 0600), reconnecting with the key; only the device asked for
      may pair (2026-12-20)
- [ ] 3. Listening. Done: our own SBC encoder (`sbc.h`, MIT, checked against ffmpeg's
      decoder) and AVDTP (`avdtp.h`); a test tone played to the T13 (2026-12-20); the
      compositor streams to a connected paired audio device (`A2dpSource`, no root), the
      default output moves to it while it plays, and it's in Quick Settings' and Settings'
      output lists by its name. Installed: xblued (2026-12-21), and round2 has the desktop
      side. xblued also drops a key the earbuds have forgotten (paired with a phone since)
      and carries on when they connect to us by themselves. Next: the live test on the
      desktop, the T13 reconnecting by itself out of its case, volume (AVRCP absolute
      volume)
- [ ] 4. The microphone. Done (2026-12-21, test program): SDP finds the T13's Hands-Free
      channel; our HFP audio gateway (`hfp_ag.h`) does the handshake (its battery, gains,
      and voice recognition, so its button can start the Assistant); a SCO link opens and,
      with the patched `ng_ubt`, 8 kHz 16-bit speech arrives at the right rate. Open: the
      samples come in one byte off (whole-stream, once; being traced). Next: the earbuds'
      microphone as a desktop input ("bt:" and its address, as the output), the button's
      AT+BVRA=1 to the Assistant and its end back (both agreed with the Assistant session),
      then compared with the built-in microphone through whisper.cpp. To try after: mSBC
      (16 kHz) over eSCO
- Open: how well whisper.cpp hears 8 kHz call audio; whether the T13 keeps music playing
  while its microphone is in use (most earbuds drop to call quality for both)

*Done when:* the T13 pairs from Settings, music plays through it, and a question asked into
its microphone is answered by the Assistant, all after a reboot without a command typed.

---

### 15. An AI server for the home (an idea, for when there's hardware for it)
Added 2026-12-20, at the user's request, as an idea only: nothing is to be done until the
user has a machine for it (a graphics card with enough memory for a bigger model). Like
Apple's Private Cloud Compute on a small scale: what the Assistant can't do well on its own
computer goes to a stronger one in the home, and still never leaves it.

What works already, with no new code: the Assistant talks to any OpenAI-style server chosen
in its Settings, one on the local network too (`llama-server` on that machine, the address
`http://<its address>:8080/v1`); the desktop asks once before it may connect.

What it could become:
- Found by itself on the home network (mDNS), instead of an address typed in
- Only the household's computers let in (a key each), and the connection encrypted (TLS)
- Work split as Siri splits it: timers, volume and the like on the computer's own model,
  harder questions to the server; and the server's model used when it's there, the local
  one when it isn't (a laptop away from home)
- Speech on the server too (whisper.cpp, Piper), for computers too slow for it
- A FreeBSD-X package for the server machine: the models, the service, its key

*Done when:* (to be decided when it's started)

---

### 16. Each person's own desktop, as on Windows and macOS
Added 2026-12-21, at the user's request ("it is our goal"). Before it, the desktop ran as
whoever started it, and signing in as someone else only changed the name: their apps ran
as the first user, could read that user's files, and might use every root action. Now
the sign-in screen comes up at boot, and whoever signs in gets a desktop that is their own
account. In use on the ZenBook since 2026-12-21, with two people. The design is core/xserver/docs/xsessiond-design.md §17.

- [x] The sign-in screen at boot, from xsessiond, as its own account (`xgreeter`) (2026-12-21,
      xserver 50ba7ad; e2e `own-desktop`)
- [x] The desktop as the person who signed in: their own processes, environment, files
      and socket; the seat handed over from the sign-in screen
- [x] Signing out goes back to the sign-in screen; a restart keeps the same person; a
      desktop that keeps crashing stops and leaves the text console
- [x] Root actions (Wi-Fi, updates, disks, accounts, time) for administrators only; anyone
      else is told to ask an administrator (xserver 95a7627; e2e `root-asks`)
- [x] Switching user without signing out: up to three desktops, the ones behind silent
      (2026-12-22, xserver be756e9, 75025fb and f0adea5; e2e `switch-user`)
- [ ] By hand: the second person, a standard account, is told "Ask an administrator" when they
      try a root action

*Done when:* two accounts on the laptop, one an administrator and one not, each sign in at
boot, see only their own files and settings, and the second can't do the first's root
actions; Ctrl+Alt+F1 always reaches the text console.

### 17. Drawing on the iMac's graphics card (Radeon 3D in xdrm_radeon)
Added 2026-12-25, at the user's request. The iMac's Radeon HD 6770M shows the screen
through our driver, but everything is drawn by the processor. Its copy engine was tried on
the machine (kernel/xdrm docs/radeon.md, step 5) and is no faster than the processor, so
the desktop isn't built on it. The 3D engine needs AMD's firmware files: free to pass on,
not open source, kept as files of their own beside our MIT code. The desktop keeps drawing
with the processor whenever a step here fails.

- [x] The firmware loaded and the 3D engine started from a test boot; one command run and
      its result read back
      (2026-12-26: it drew a rectangle and a triangle of a texture, right to the pixel, and
      its page table let it read and write the computer's memory; kernel/xdrm
      docs/radeon.md, steps 7 and 8)
- [x] In the kernel driver: buffers the card can use, its page table, commands taken from
      programs and checked, interrupts and "done" signals
      (2026-12-26, off unless `hw.xdrm_radeon.programs=1`; docs/radeon.md, steps 9 to 11)
- [x] Mesa's own driver for this card on top of it, unchanged, as with xdrm_intel
      (2026-12-26: OpenGL ES 3.1 from the installed Mesa, its pictures right to the pixel
      on the iMac, with the card's copy engine too; docs/radeon.md, steps 12 and 13. On the
      text console so far, not with the desktop)
- [x] The desktop on it, with Vulkan (decided 2026-12-26: no OpenGL path in the
      compositor). Mesa itself has no Vulkan driver for this card; Terakan, a Vulkan
      driver for this generation kept in a fork of Mesa (ours: external/mesa-terakan),
      uses the same kernel calls ours answers. It was built beside the installed Mesa and
      tried on our driver, on the made-up card and then on the iMac (`hwtest/radeon-vk`).
      (2026-12-29: the iMac's desktop and its apps draw on the Radeon, looked at on the
      screen. The start script takes the driver from
      `~/.config/freebsdx/vulkan-driver`, and starts the desktop in software if it
      doesn't come up with it.)
- [x] The card at its full speed (2026-12-28): the engine at 725 MHz and the memory at
      900 MHz, from the video BIOS's own tables, off unless `hw.xdrm_radeon.speed` and
      `hw.xdrm_radeon.mem` are set. The display is kept from reading the memory while it
      is retrained (2026-12-29: without that the picture sat 640 pixels to the right
      until the next boot).
- [ ] Still to do: the desktop on the Radeon measured against drawing by the processor;
      a card that stops shown to leave the desktop running (the way back to software is
      written, not yet seen with a real failure); hours of daily use; Terakan installed
      with the system, not run from a build folder; sleep, which the driver refuses on
      this card until waking it has been tried.

*Done when:* the iMac's desktop draws on the Radeon, moving a window and scrolling use less
of the processor than they do drawn by it, and a card that stops leaves the desktop running.

### 18. A 3D engine for apps and games (x3d)
Added 2026-12-25, at the user's request; built by the "Building a web browser" session. A
library of the SDK on Vulkan, our own MIT code: meshes, cameras, lights, textures and
materials, glTF 2.0 models, and a widget that shows a scene in an app's window. It runs on
the laptop's graphics card today and, slowly, drawn by the processor.

- [x] A device of its own, meshes, a camera, a light; pixel tests drawn by the processor
- [x] The scene widget and a demo app (Scene3D)
- [x] Materials and textures (2026-12-26): pictures for base colour, metal and rough,
      normals and glow, with smaller copies made here; PNG and JPEG files
- [x] glTF 2.0 models, .gltf and .glb (2026-12-26): shapes, materials, nodes, cameras;
      what a file has that isn't shown yet is listed, not guessed
- [x] Shadows from one sun, and cut-out alpha for leaves and fences (2026-12-26)
- [x] glTF lamps (2026-12-26)
- [x] A glTF model opened in the demo app, through the file chooser (2026-12-27)
- [x] Animations of nodes: keyframes for place, turn and size, read from glTF (2026-12-26)
- [x] A guide page, `sdk/x3d/docs/GUIDE.md` (and `sdk/x2d/docs/GUIDE.md` for the canvas) (2026-12-26)
- [x] (2026-12-28) Shapes bent by bones, and shapes with other looks (a smile, a closed eye:
      glTF's morph targets), by hand or from a model with their animations; tried with seven of
      Khronos's sample models
- [x] (2026-12-28) An app template: `xpkg new NAME --3d`, a toy robot that jumps when it's
      clicked. The package had only the guide: the engine's headers, libraries and pkg-config
      file (`fbx-3d`) are installed with it now
- [ ] The bending done by the graphics card: the processor does it now, fine for a few figures of
      ten thousand corners, not for a crowd

*Done when:* the demo app shows a glTF model turning, in a window among the others, on the
laptop's graphics card and drawn by the processor, and only its own part of the window is
redrawn while it plays.

### 19. A 2D canvas for apps (x2d)
Added 2026-12-25, at the user's request; a library of its own, `sdk/x2d`, since 2026-12-26
(xkit → x2d → xrender; x3d stands beside it, on Vulkan), so that games, tools and the
browser can draw with it without the toolkit. The toolkit draws rectangles, pictures and text;
an app that wants anything else (a chart, a drawing, a game's board) fills a picture by
itself and hands it over. A canvas of the SDK, our own MIT code, draws for it.

- [x] Paths: lines, curves and arcs, filled and stroked, with joins, caps and dashes
- [x] Fills: one colour, gradients along a line and round a point, a picture as a pattern
- [x] Transforms (move, turn, scale), clipping to a path, layers with opacity
- [x] Text and pictures on the canvas, placed by the same transforms
- [x] A canvas widget that redraws only what the app says changed; pixel tests
- [x] The charts in Task Manager moved onto it (2026-12-26)
- [x] The drawing in Image Viewer (pen, arrow, box) moved onto it (2026-12-26)
- [x] Out of the toolkit into `sdk/x2d`; `xkit/painter.h` keeps the old names (2026-12-26)
- [ ] Drawn by the graphics card, on Vulkan (added 2026-12-26, at the user's request). Today
      the processor fills a picture and the card only shows it, which is enough for charts
      and pen strokes but not for a large canvas redrawn every frame (a 2D game). The same
      Painter API on a second back end, as Flutter's Impeller does it:
  - [x] Paths cut into triangles, filled and stroked by shaders built with the system; one
        colour, gradients and patterns (2026-12-27: `x2d/drawing.h` keeps what a Painter
        drew, `x2d/gpu.h` draws it. The same day on the laptop's card, an Intel UHD 620:
        the picture is the processor's but for 0.01% of its values. A card is tried with a
        square before it is trusted: the iMac's Radeon under Terakan, which doesn't yet
        smooth edges at the end of a pass, is refused, and the processor draws there)
  - [x] Clips and layers on the card (stencil, pictures drawn off screen); text as lines
        kept as pictures, which with the app's own pictures stay on the card between
        frames (2026-12-27; not from the toolkit's glyph atlas)
  - [x] The canvas widget draws straight into the window's frame, with no picture between
        (2026-12-27: the widget asks the window for a picture shared with the desktop and
        draws into it, and reads its frame back where there is none. On the laptop's card
        the library's own tool, `x2d_bench`, draws into such a picture, the same to the
        value as what is read back, in a third less time. Seen in an app's window on the
        laptop's card, 2026-12-28: its picture is right to the pixel. Still a picture of its
        own beside the window's; without one only if it's ever too slow)
  - [x] The processor's drawing stays, as the reference and as the fallback: pixel tests
        compare the two, and a machine without a card draws as today (2026-12-27:
        `CanvasWidget::setOnCard`; an app asks for the card, nothing uses it yet)
  - [x] Measured: a full-window canvas at 60 frames a second on the laptop's card
        (2026-12-27, `x2d_bench`'s scene of 300 circles, 100 curves and a see-through
        panel with text, into a shared picture: at 1280x800, 118 a second; at 1920x1080,
        40 a second in the morning and 49 by the evening (20.2 ms a frame: the card 11.9,
        recording 4.7, getting it ready 3.7; the processor alone takes 173 ms). What
        helped: a layer drawn only where its clip lets it show, plain shapes coloured in
        one pass, and their points no longer copied. 2026-12-28: the next frame is made
        while the card draws this one, 10 ms a frame at 1920x1080; the same scene in an
        app's window, full screen, went from 43 a second to 59, as many as a window asks for)
  - [x] A template for an app that draws for itself: `sdk/xkit/template-canvas`
        (2026-12-27; not yet built outside the tree)

*Done when:* an app draws a chart and a freehand drawing with it and no pixel code of its
own, the same on a graphics card and drawn by the processor.

### 20. A smaller desktop server (a proposal)
Added 2026-12-26, after the user asked whether xserver is too big. Decided by the user the
same day: it starts with bookmarks, after the next package, done by the session that works
in core/xserver, a group at a time.

The server isn't too much code (about 47,000 lines of its own in 184 files, none over 2,500),
but too many unrelated jobs run in the one process that draws the screen and reads the
keyboard and mouse: 138 of the 184 files are services (calendar, contacts, bookmarks, ad
blocking, Bluetooth audio, battery health, clipboard history, ...). A fault in any of them
takes the desktop with it, as on 2026-12-26 at 13:50, when a thread that couldn't be started
ended the session; and each of them runs with the rights of the most trusted program.

Kept in the server: drawing, windows, input, the message bus, who is asking (peer identity,
permissions, sandbox grants), the settings read at each frame, lock and idle, the portals
that hand over file descriptors or need the person's click, screenshots and recording, and
clipboard history for now (it hangs on the live clipboard and the lock screen's rules). Moved out, to helper programs that answer on the same bus under the
same names, so that apps notice nothing (fetching and sign-in already work so):

- [x] A list of the services: which need the server, which only keep data, which talk to hardware.
      45 that nothing called are removed (2026-12-27). Of the 145 names left, 84 stay, 14 only
      keep data, 36 work on files or wait for other programs, 8 talk to hardware; passwords,
      codes and terminals never go into an ordinary helper
- [x] First, with notes alone: they're kept by a helper, `xdata` (2026-12-27; e2e `notes-helper`
      ends it while Notes is open: the desktop stays, it's started again and the notes are there).
      The server checks who asks before anything goes to it. It uses 3 MB; the server 64 to 86 MB
- [x] One helper for the services that only keep data (calendar, contacts, bookmarks, crash reports); started by the server, started again if it ends; apps told when it's away for a moment
- [x] The data services moved a few at a time, the full tests after each move. Moved:
      notes; the Browser's bookmarks and history, crash reports, computers to wake
      SSH keys, variables and text shortcuts (2026-12-27; a helper's notices are shown by the
      server); contacts, calendar and reminders (2026-12-28)
- Ad blocking stays in the server (read through 2026-12-28): it doesn't only keep data. It
  downloads through the server, asks the root service to change `/etc/hosts`, and works on a thread
  of its own; the helper does one thing at a time, and is started again after 30 seconds without an
  answer, where a download may take 90. The one part that reads what comes from outside, the list,
  has fixed limits and is tested with 20,000 damaged ones
- The clock (timers and alarms) stays in the server (2026-12-27): it's small, its rules are tested
  by themselves, and an alarm mustn't hang on a second program
- [x] Then the same question for the hardware services (Bluetooth, battery, backlight, camera).
      Answered 2026-12-28 by reading them: they stay, but one. The brightness, the keyboard's light,
      the battery and the volume are small, and a key press or the idle screen needs them at once.
      The camera's pictures are taken by ffmpeg, a program of its own, already. The network and
      Bluetooth's settings run other programs or ask `xblued`, off the loop
- [ ] The one to move: a headset's sound, volume and microphone (some 1,700 lines), the only place
      where the server takes apart what comes from outside the computer over the radio. In a helper
      in a sandbox, that is given its sockets and hands the sound over by a pipe, as it does inside the
      server now. Not in `xblued`: that one is root. No fault that reaches further was found in
      it (2026-12-28), so no hurry; until then a test feeds it random bytes
- [x] Measured before and after: the server's memory, and what a fault in a helper costs the person
      (2026-12-30). **Memory: no gain.** Headless, at rest, 40 s after start, side by side on the
      ZenBook: the 202612261945 server (all inside) 93 MB, the 202612291926 one (data services in
      `xdata`) 100 MB; the 7 MB more is what came in between (the second taskbar, Remote Desktop,
      screens' modes). `xdata` itself starts only when it's first asked, and is about 3 MB.
      The live desktop after 2 h 15 min: 75.7 MB, `xdata` 2.8 MB, `xfetch` 15.7 MB.
      **A fault: what was asked, not the session.** Killed with SIGKILL in `notes-helper`, the
      helper is started again at the next question; Notes keeps its list all the while, a
      question open then gets an empty answer and the apps are told to read again; three ends
      in a minute and it rests, said in a notice. Before, the same fault ended the desktop and
      everything open in it. The restart itself, timed by `notes-helper` (2026-12-30): 163 ms from
      the kill to the helper running again (to a fifth of a second: the test looks five times a
      second), and the next question answered in 1 ms.
      So the reason for helpers is a fault kept small, not memory: the next group (bookmarks,
      crash reports, wake) goes on for that.

### 21. Starting afresh: my settings, or the whole computer
Added 2026-12-26 at the user's request. After the next package, and before section 20's
bookmarks: first "Reset my settings", then the factory reset.

**Reset my settings** (one person, in Settings, on any computer)

- [x] The desktop's and the apps' settings go back to how they were at first (taskbar, wallpaper,
      shortcuts, window places); documents, pictures and other files stay
- [x] A list first of what counts as a setting and what as the person's own (notes, calendar,
      contacts, mail, bookmarks and saved passwords are their own: they stay)
- [x] It asks for the person's password, and says what goes and what stays
- [x] The old settings are set aside for 30 days, and can be put back
- [x] A desktop test: settings changed, reset, files still there, put back

**Reset this computer** (in Recovery, for an administrator; a button in Settings restarts into it)

- [x] The installer keeps a snapshot of the freshly installed system. Before the first public
      release: a computer installed without it can't be reset this way
- [x] *Keep my files:* the system as it was after installing; people's files and their accounts
      stay (accounts are in the system's /etc, so they're carried over); programs added later go
- [x] *Remove everything:* people and files erased, and the first start asks who you are, as on a
      new computer. The free space is overwritten afterwards, on an encrypted disk too: its key
      can't be destroyed, as the system that starts next is on the same disk. The page says that
      an SSD keeps a few spare blocks no program can reach
- [x] It looks for updates right afterwards: the system is as old as its installation
      (xserver, 2026-12-27: unit tests; not yet in the virtual machine)
- [ ] Both in `packaging/test-installer.sh`, with and without encryption
- [x] The system's own files as installed after *Keep my files* (decided 2026-12-29): `rc.conf`,
      `loader.conf`, `sysctl.conf` and `fstab` were copied whole from the old system, so a line that
      kept the computer from starting came along. Only its name and networks are carried over now,
      line by line; the old files are put in `/var/backups/before-reset`. (Reinstall keeps them,
      as its page says.) In the virtual machine 2026-12-30, on a system whose files were broken
      first: as installed again, name and network kept, and it starts
- Only on computers installed from the stick (ZFS, the Recovery partition).

### 22. No GPL library in FreeBSD-X

Our own code is MIT, but two libraries it's linked with are GPL as FreeBSD builds them, and bring
most of the other GPL and LGPL packages with them.

- [x] (2026-12-27) poppler (GPLv2; the PDF Viewer only) → pdfium (BSD and Apache, in FreeBSD's packages). Pages
      compared picture by picture before it changes; text, contents and passwords by the tests.
- [x] (2026-12-28) ffmpeg (GPLv3 as packaged; video, music, saving pictures, screen recording) → our own
      build without its GPL parts (LGPL), and recording through OpenH264 (BSD) instead of x264.
      `packaging/mkffmpeg.sh` makes it, in a folder of its own beside FreeBSD's; 25 files of the
      usual kinds decode to the same frames, as fast.
- [x] The port makes the same ffmpeg: built whole 2026-12-28, its package has the files of the
      desktop's own and passes `test-sdk.sh`. Left: installed for real, and built on a computer
      without the packages it needs
- [ ] The source of our ffmpeg kept with ours: `external/ffmpeg` (2026-12-29), FFmpeg 9.0.2 as
      released without its 165 GPL-only files, FreeBSD-X's changes as commits on top. Found
      while making it: 9.0.2 builds the filters `codecview` and `perlin` without `--enable-gpl`,
      each with a file under the GPL alone, so the "LGPL" build had two GPL files in its
      libavfilter; both are off there, and in `packaging/mkffmpeg.sh` once its fix is pushed.
      Left: a whole build from that repo (this iMac has no gmake or nasm), and whether
      `mkffmpeg.sh` and the port take the source from it instead of ffmpeg.org.
- [ ] In the future, ffmpeg (LGPL) → a media layer of our own (MIT). Asked for 2026-12-29: "in
      the future replace ffmpeg with our own". The pieces written here are in the tree
      (2026-12-30, `sdk/xkit/include/xkit/media`, with their tests); nothing uses them yet:
      the players, the Browser and the recorder still run on ffmpeg. What can be ours and
      what can't, so it's planned as it is:
  - [ ] Ours, written here: the readers of the file kinds (MP4/MOV, WebM/Matroska, MP3, WAV,
        FLAC, Ogg, and the streams the Browser plays), the plain sound decoders (MP3, FLAC,
        WAV, Opus's and Vorbis's to be weighed), picture scaling and colour conversion, sound
        resampling, and the writer for screen recordings. Each compared with ffmpeg's result
        on the same files before it takes over (frames and samples alike, as the 25 files
        were when our ffmpeg build was made).
    - [x] (2026-12-30) Written, compared with ffmpeg and in the tree: the readers (MP4/MOV
          with fragments, Matroska/WebM, Ogg, FLAC, MP3, WAV), the FLAC and MP3 decoders, colour
          conversion both ways, picture scaling, sound resampling, and the MP4 writer (a
          recording survives being cut short; sound as Opus, decided 2026-12-30). The MP3
          decoder's fixed tables are the standard's, taken from minimp3 (CC0):
          `sdk/xkit/tools/media/README.md`.
    - [ ] Not yet: the streams the Browser plays; MP3 files in "free format"; MPEG layers
          I and II; samples deeper than 8 bits in scaling; mixed blocks in MPEG-2 MP3 (three
          decoders give three answers; no encoder at hand makes them).
    - [ ] Put to use, one at a time, each held against ffmpeg in the running program first:
          the recorder, then `xkit/video_decoder` and the players.
      - [x] (2026-12-30) The screen recorder (`xrecord`) has no ffmpeg in it: our colour
            conversion and scaling, OpenH264, the sound as Opus by libopus (brought to 48000
            a second by our resampler when the desktop's isn't), our MP4 writer. Recordings
            are H.264 with Opus now, not AAC: ffmpeg, Chromium and Firefox play them; an
            older player that knows only AAC in MP4 won't have the sound.
            Its Opus says how far back a player must start to be right at a place (the
            "roll" group, 80 ms), and a recording was tried in Chromium: it loads, jumps to
            three places and plays, pictures and sound. (Firefox: not tried.)
      - [ ] `xkit::decodeSound` (`xkit/media_file.h`, 2026-12-31, xkit e1bfd75): a whole sound
            file to samples, for Web Audio. Reading and decoding are ffmpeg's there too.
      - [ ] `xkit/video_decoder` (the Browser's video), a part at a time. Reading and decoding
            stay ffmpeg's until there are decoders to put in their place.
        - [x] (2026-12-30) Its pictures by our colour conversion, when a frame keeps its size
              and is of a usual kind (2.4 ms a 1080p frame against swscale's 1.5; 10-bit
              video 4.0 against 9.7; the colours exact to a step, where swscale's are one
              or two dark). Its sound by our mixer and resampler: swresample is out of it.
              A mono sound now plays at full strength on both sides (it was 3 dB quieter).
        - [x] (2026-12-30) Frames that change size too, by our scaler, once its step along
              a row did four outputs at a time: 4K to 1080p in 13 ms with the colours (it
              was 72; swscale 8.5), 720p to 1080p in 7.6 (swscale 8.8).
        - [ ] Still swscale's: frames deeper than 8 bits that change size, and the unusual
              kinds (with transparency, colours side by side in one plane, RGB).
      - [ ] The players (`xkit/video_surface`, the Video Player's), a part at a time.
        - [x] (2026-12-30) Its pictures, brought to the view's size by our scaler and to
              pixels by our colour conversion; swscale for the same leftovers as above.
        - [x] (2026-12-30) Its sound by our mixer and resampler, as the Browser's: nothing
              in xkit uses swresample now (the Music Player app still does). Held against
              swresample on 21 files' sound: the same but for mono, now at full strength.
        - [ ] Reading and decoding are ffmpeg's.
      - [x] (2026-12-30) The Music Player's sound by the same mixer and resampler (at its
            best setting; `xkit/sound_shape.h`, now for apps too), so nothing of ours calls
            swresample and the build doesn't link it (libavcodec still loads it for itself).
            Tones held against swresample's: level to 20 kHz, and nothing folded back.
      - [x] (2026-12-30) Still pictures (`xkit/media_file`: a JPEG, a lossy WebP, a video's
            frame, for every app that opens one) by our scaler and colour conversion, the
            colour planes at the new size's whole. Held against a reckoning of our own from
            the samples: nearer than swscale at every size, whose small pictures came out
            darker (12 steps at 64 across) and whose 34-wide one lost two columns.
        - [ ] Still swscale's: PNG, GIF, transparency, and deeper than 8 bits when resized.
        - [x] (2026-12-30) A JPEG's and a WebP's colour samples lie between the columns, as
              those say, not on the left one as a video's do: a JPEG at its own size is now
              within a step of the reckoning everywhere.
  - [ ] Video decoding by the BSD-licensed libraries themselves, no ffmpeg between: dav1d
        (AV1) and OpenH264 (H.264; also the recording's encoder), both linked already, and
        libvpx (VP8, VP9). Not written here: a video decoder is tens of thousands of lines
        that meet untrusted files, and years of hardening.
  - [ ] What has no good permissively licensed decoder: HEVC (H.265) and AAC. To decide when
        it's reached: keep ffmpeg for those two alone (a small build of it), or do without
        them. AAC is most music and most video's sound, so "without" isn't likely for it.
  - Done when `xkit/video_decoder`, the Music and Video players, the Camera, the Browser's
    video and the screen recording run without ffmpeg's libraries for everything but what
    the last point leaves.
- [ ] CUPS → printing of our own (MIT). Decided by the user 2026-12-30 ("replace cups with our own
      MIT printing"), in place of the 2026-12-27 plan of a CUPS without avahi and dbus. CUPS itself
      is Apache, but it brings avahi, dbus, dbus-glib, gdbm, libdaemon and libpaper (GPL and LGPL);
      with it gone, none of them is installed. What there is (written 2026-12-30, not pushed yet):
  - `xprint`, a helper started for each job as the person printing (a fault takes one job with
    it, not the desktop): IPP to printers that need no driver (IPP Everywhere, AirPrint), the PDF
    as it is where the printer takes PDF, else its pages drawn by pdfium and sent as PWG Raster or
    Apple's URF, a page at a time. A busy or sleeping printer is waited for, up to ten minutes.
    IPP's messages are read by our own `ipp.h`, every length checked (20,000 random ones in its
    test, under ASan).
  - The printers are one file, `/usr/local/etc/freebsdx/printers`, that everyone reads and only the
    root service writes, when an administrator adds or removes one. One job at a time to each
    printer: the queue. No print server runs between jobs.
  - Settings > Printers: found on the network (our own mDNS look), or added by the printer's
    address; each can be removed. A printer's problems in plain words (out of paper, a jam, a
    cover open, out of ink, low ink, needs attention), there and in the print window; a job held
    up by one says so once, in a notification.
  - Tested against a made-up printer (`scripts/e2e/fake_printer.py`: PDF, PWG or URF, busy at
    first). Left: the tests whole, a package, and a real printer.
  - Not done, as CUPS did: a job kept over a restart of the desktop while it waits; printers that
    need a driver; USB printers (only those that speak IPP over USB could be, later); a printer
    shared with other computers.
- [ ] The libraries that are MIT or BSD themselves but bring GPL and LGPL ones with them, built
      without them (looked at 2026-12-30, asked for by the user the same day: "replace gpl lgpls").
      Of the 104 packages the desktop's brings, 21 are GPL or LGPL in part; 6 of those offer a
      permissive licence too (freetype, graphite2, hwdata, perl, zstd, lz4) and stay; printing's 6
      go with CUPS (above). The rest come in through six libraries, each built with an option off:
      harfbuzz without glib (`-Dglib=disabled`; glib, gettext and libiconv go); fontconfig without
      NLS (gettext); libinput without libwacom and its python tools (glib, libgudev, pyudev,
      python, readline; a Wacom tablet works, without its exact data); tiff without JBIG (jbigkit:
      fax pictures inside TIFF files); curl without IDN (libidn2, libunistring: a domain in Korean
      is turned into its xn-- form by us before curl sees it: include/shared/idn.h, done
      2026-12-30, used by xfetch, Mail and the Assistant; xprint leaves names alone, as a
      printer's .local name is plain UTF-8);
      libxml2 without readline (only `xmllint` used it). To decide: how they reach a computer. In
      the desktop's own package, in a folder of its own as our ffmpeg is, risks two copies of one
      library in a program (lcms2, which pdfium uses, links FreeBSD's tiff); in our own package
      repository, with the first release (item 2 of the order), they replace FreeBSD's for
      everything. Decided by the user 2026-12-30: the second; it waits for our own package
      repository at the first release.
- [ ] webcamd (GPLv2: Linux's camera drivers run as a program; what makes a USB camera
      `/dev/video0` on FreeBSD) → a USB camera reader of our own (MIT), to decide later (asked
      for 2026-12-27). Not linked with anything of ours, a package beside FreeBSD-X as the
      Radeon's firmware is; but without it no camera. Ours, as the phone and camera storage
      (MTP/PTP) was written and not taken: USB cameras follow an open standard (UVC), and
      FreeBSD's USB library is BSD. In the compositor's Camera service, which today has
      ffmpeg read `/dev/video0`: find the camera, choose a size and rate, take its stream
      (MJPEG, or YUY2 as it comes), hand pictures to the apps as now. Standard webcams only
      (webcamd's TV tuners and tablets not). To be tried on real cameras: the iMac's FaceTime
      camera first, with webcamd installed once to see that the camera works at all.

- [ ] Samba's client library (GPLv3; other computers' shared folders in Files) → an SMB client
      of our own (MIT). Asked for 2026-12-29. Today the helper `xsmb` is ours and MIT, but it's
      linked with `libsmbclient`, so the built program is GPLv3 and lives in a package of its
      own, `freebsd-x-shares`, beside the desktop's. Ours, as the phone and camera storage
      (MTP/PTP) was written and not taken: the protocol is published whole by Microsoft
      (MS-SMB2 and what it refers to, under its Open Specifications Promise), and Samba's code
      isn't read. Only the inside of `xsmb` changes: Files and the desktop talk to it as now.
  - [x] Connecting and agreeing: SMB 2.1 to 3.1.1, with 3.1.1's hash of what was said before
        signing in. Written 2026-12-30 (`smb2.h`: the header, NEGOTIATE with 3.1.1's three
        contexts, the SHA-512 hash, each dialect's keys, signing by HMAC-SHA256 or AES-CMAC,
        AES-128-GCM sealing, TCP framing); checked against RFC 4493 and OpenSSL's own KBKDF.
        AES-128-CCM too (2026-12-30, for 3.0 and 3.0.2, offered after GCM in 3.1.1): tried
        against Samba with sealing required and only CCM allowed. Our own server and Samba's
        smbclient agree with it in all four versions.
  - [x] Signing in with a name and password: NTLMv2 inside SPNEGO (its MD4 written here:
        OpenSSL keeps it only among its legacy ones). Written 2026-12-30 (`ntlm.h`: MD4, RC4,
        NTOWFv2, the three messages with the MIC and the session key sent under RC4, SPNEGO's
        two wrappings); checked against RFC 1320's samples and MS-NLMP 4.2.4's own example, and
        as the server checks it. A real server's answer: Samba 4.23 signs us in (the
        `real_share.py` tests), and refuses a wrong password.
  - [x] Signed messages (HMAC-SHA256, AES-CMAC, AES-GMAC) and encrypted ones (AES-CCM,
        AES-GCM), with OpenSSL, which is linked already.
        (HMAC-SHA256, AES-CMAC and AES-GCM done with the step above.) AES-GMAC (2026-12-30),
        offered first by both our client and our server, as Windows 11 and Samba do: Samba's
        smbclient reads through our server with it, and refuses a copy of ours with one bit of
        its nonce wrong; our client passes the Samba tests with it. AES-256-GCM and -CCM too
        (2026-12-30), for a Windows set to require them: smbclient made to use each of the four
        reads through our server, and our client passes the Samba tests against a Samba that
        allows AES-256 alone (the client without it can't: so it was AES-256). Our server takes
        the first cipher of the client's list that it has, as MS-SMB2 says.
  - [ ] The work itself: a share connected to, a folder listed, files opened, read, written,
        made, renamed and deleted, sizes and dates, the room left.
        Messages written 2026-12-30 (`smb2_ops.h`: SESSION_SETUP, TREE_CONNECT, CREATE,
        CLOSE, READ, WRITE, QUERY_DIRECTORY, QUERY_INFO for the room, SET_INFO to rename and
        delete; statuses as errno), tested apart. The client too (`smb_client.h`, 2026-12-30):
        signs in, connects to a share, signs and seals as above, refuses an answer that isn't
        signed or sealed right, and does what xsmb's Folder does; tried against a made-up
        server in its test (the NTLMv2 proof checked, keys made on both sides, 3.1.1 sealed,
        3.0.2 and 2.1 signed, a changed answer, a wrong password, an unknown share). `xsmb` on it written
        too (2026-12-30): the same Folder for the desktop, links only the system's libcrypto.
        Against a real Samba 4.23 (installed by the user 2026-12-30, as a test server only):
        `tests/smb/real_share.py` passes whole with our xsmb (18 tests and the server-gone one:
        signing in 3.1.1 sealed with AES-128-GCM, shares listed, files both ways, replace,
        stop, move, folders); Samba wanted SPNEGO's mechListMIC, now sent. Left: into the
        tree, then a real Windows computer and a network disk; then freebsd-x-shares can go
        and xsmb join the desktop's package.
  - [x] A computer's shares listed (a small call over a named pipe). Written 2026-12-30
        (`srvsvc.h`: DCE/RPC bind and NetShareEnumAll at level 1 over IPC$'s srvsvc pipe, by
        IOCTL with the rest by READ; hidden, special and printer shares left out); tried
        against the made-up server, a list of 301 in several fragments included; and against
        Samba (`real_share.py`'s ItsFoldersAreListed) and our own server.
  - For Windows (2026-12-30): the sign-in also says the service it's for (`cifs/` and the
    computer's name) and that there's no channel to bind to, as Windows' own clients do, since
    some Windows servers refuse a sign-in without them (MS-NLMP 3.1.5.1.2). Samba still passes.
  - Large MTU done 2026-12-30: reads and writes of up to 1 MB a message, paid for with the
    credits the server grants (a 3 MB file: 4 writes and 5 reads, not some 50 each way).
  - Not at first: Kerberos (a company's domain), SMB 1 (old and unsafe), several connections
    or requests at once and the other speed features.
  - Tried against Samba as a server (a program apart: no licence matter), then a real Windows
    computer and a real network disk. Until ours has passed those, `freebsd-x-shares` stays as
    the optional package it is.
- [ ] FreeBSD-X as the server: a folder of this computer shared with others (asked for
      2026-12-29: "freebsd x also can be server"). Our own (MIT), after the client and from the
      same code for the messages, signing in and signing: a small server program per
      connection, in a sandbox that has only the shared folders.
  - [x] (2026-12-30) The server, `xsmbd` (`smb_server.h`): SMB 2.1 to 3.1.1, NTLMv2 checked
        against a kept hash, signing required, sealing (AES-GCM or -CCM) wherever the client can,
        every path opened beneath its folder (a link out leads nowhere). One connection each, in
        Capsicum, as the folders' owner; a read-only folder without the right to write. Tried with
        Samba's own client (`smbclient`): all four versions, sealed, 25 MB both ways, the share
        list, the refusals.
  - [x] (2026-12-30) The listener on port 445, in xsessiond (`share_listener.h`): open only while
        a folder is shared (the sharing file, `/usr/local/etc/freebsdx/sharing`, read again on
        SIGHUP); 16 connections at once, 4 from one address. Tried with xsessiond itself on a
        test port; never yet as root on 445.
  - [x] (2026-12-30) Settings > Accounts > Sharing Password: each person their own, set with their
        sign-in password; root keeps its hash alone (`/var/db/freebsdx/sharing-passwords`), and
        gives each xsmbd what it needs on a pipe.
  - [x] Files: "Share this folder" (read only, or read and write), and Settings > Sharing: what's
        shared, with whom, on or off. Off as it comes; nothing is shared until a folder is.
        (Done as the two steps below say.)
  - [x] (2026-12-30) Share… in Files, on a folder of one's own in one's home: the name others see,
        read only or not, Stop Sharing; and Settings > Sharing, a page with every shared folder
        (read only or not, Stop Sharing) and what to type on Windows and on a Mac. The
        compositor's Sharing service, for Files and Settings only, asks root (`sharing.set`, an
        administrator), which checks again that each folder is the caller's own. One person's
        folders at a time. Tried headless (`sharing`): Share…, smbclient with the password, a
        wrong one refused, nothing written to a read-only folder, Stop, the port closed.
  - [x] (2026-12-30) A folder for its owner alone: "Only I can open it" in Files' Share card
        (the sharing file's line ends `mine`; Settings > Sharing says "Only you"). xsmbd takes
        `--only USER` for any list of people: refused when they connect to it, and left out of
        the shares listed to anyone else. Tried with smbclient as a second person.
  - [x] (2026-12-30) A security review (the lead session's, from the code), its three faults
        fixed: wrong passwords (a growing wait, 1, 2, 4 s; the third ends the connection; an
        address whose connections end so five times in 10 minutes is refused until the 10
        minutes are up); time limits, so idle connections can't fill the 16 places (signing in
        within 30 s, 15 minutes idle once signed in, a message whole within 60 s); and FLUSH,
        which read past a short request (the others were checked: they check their length).
        Each tested (unit tests; the refusal with a made-up server that ends like that).
        `xannounce` also ends with whoever started it (procctl): a listener that died left it
        saying the computer shares. Open, for the user: SMB 2.x (Windows 7) is signed but not
        encrypted; refuse it?
  - [x] (2026-12-31) Who may, beyond that: a folder for some chosen people (Settings > Sharing,
        Choose People…: none ticked, you alone); guests for a read-only folder that's everyone's,
        if switched on (Windows refuses guest sign-ins by default since 2017: for Macs mostly).
        Tested in the `sharing` scenario: a chosen person gets in, one not chosen is refused, a
        guest reads only once let in.
  - [x] (2026-12-30) Found by the others: `xannounce`, started by the listener while folders are
        shared, never root ("nobody" before it reads anything), each network told only its own
        address of ours (a VPN's is never said on the Wi-Fi). By mDNS (`mdns_answer.h`): announces
        `_smb._tcp` and answers for the computer's `.local` name, for macOS's Finder and our
        Files. By WS-Discovery (`wsd_answer.h`, UDP 3702, its name over HTTP on 5357), for
        Windows' Network list; our own asker (`ws_discovery.h`) checks it in the tests. Goodbye
        when it stops. Tried on the Wi-Fi on test ports, and on 127.0.0.1 in the tests and the
        `sharing` scenario. Its mDNS names are probed first (RFC 6762 §8.1): taken, it becomes
        "OSX (2)" at osx-2.local (tried on the Wi-Fi with two of it); and asked again if another
        claims them later (§9), renamed only if that one answers too; two probing at the same
        moment settle it as §8.2 says (tried: two started at once, one renamed, each time).
        And by its bare name (LLMNR, UDP 5355, 2026-12-30): what Windows asks when "\\OSX\" is
        typed and no DNS server knows it (tried on the Wi-Fi on a test port).
        2026-12-31: WS-Discovery and LLMNR over IPv6 (tested on lo0; the Wi-Fi here has no
        IPv6); NetBIOS names (UDP 137, root's port: xsessiond opens it and hands it over), for
        Windows with LLMNR switched off. And our own `xsmb` finds a bare name ("NAS") the same
        way: LLMNR, then NetBIOS.
  - To be tried from Windows, macOS, a phone and another FreeBSD-X.

espeak (GPLv3) is optional and a program of its own, so it can stay.

### 23. A library for games
Added 2026-12-27, at the user's request; on GitHub since 2026-12-28 (freebsd-x/xgame). x2d and
x3d draw; a game needs more around them. A small library over both (perhaps `xgame`), for small
and middling games made for FreeBSD-X, not an editor like Unity's or Godot's. Who builds it is
agreed with the sessions that made the two engines.

- [x] (2026-12-28) The loop: steady steps of time, movement that doesn't depend on the frame rate, and no more
      frames than the screen shows (first the toolkit's frame pacing, found 2026-12-27)
- [x] (2026-12-28) 2D: sprites and their animations, tile maps, a camera
- [x] (2026-12-28) Input in one place: keys held down, the mouse, gamepads (the server reads them already)
- [x] (2026-12-28) Sound: short effects without delay, several at once, and music
- [ ] The whole screen, with the pointer kept inside the game
- [x] (2026-12-28) Collisions and simple physics in 2D, by our own engine or by Box2D 3.2 (MIT): the
      game chooses. `boxes` shows both, `tumble` is a car with them
- [ ] The same in 3D, later (Jolt, MIT)
- [ ] One real 2D game made with it, a platformer say, to find what's really needed (Hop is written,
      and a test plays its level to the end; not played on the laptop with a gamepad yet)
- [ ] Then 3D with the same loop, input and sound, once x3d has bones (section 18)
- [x] (2026-12-28) A starter game (Starfall) and a guide
- [x] (2026-12-28) In the package, and `xpkg new NAME --game`

*Done when:* that game plays at the screen's own rate on the laptop, with a gamepad and sound,
and has no drawing, timing or input code of its own beside the library's.

### 24. An SDK for app developers
Added 2026-12-27, at the user's request; released as a preview with the first release on
GitHub. Most of it ships in the `freebsd-x` package already: the toolkit's headers, its
library and pkg-config file, `xpkg` (install, list, remove an app), and a desktop with no
screen to test in. It stays in the main package: it's small.

- [x] (2026-12-28, `test-sdk.sh`, passed on package 202612280846) Proven from outside: a test that builds both starter apps (`sdk/xkit/template`,
      `template-canvas`) against an installed package, outside the source tree, and starts
      them. (2026-12-27: the canvas one needed a pkg-config file written by hand, and ended
      with a crash when it couldn't find the toolkit's shaders; that's fixed, 2026-12-28.)
- [x] (2026-12-28) The guides (apps, the canvas, 3D) and the starter apps installed with the package, and
      `xpkg new NAME`: a new app from a starter
- [x] (2026-12-28) A reference of every public class and function, made from the headers
- [x] (2026-12-28) A promise: which headers are public, and that an app built today runs after updates
      (the library's version number is there for it: `sdk/xkit/docs/ABI.md`; a test compares each
      build with the last release's record, which is made with the first release)
- [ ] Later, when someone outside writes an app: signing, and a place to get apps from

*Done when:* someone with only the released package and the guide builds the starter app,
changes it, and sees it in the launcher, without our source tree.

### 25. A code editor
Added 2026-12-27, at the user's request; the app is on GitHub since 2026-12-28 (freebsd-x/Code,
e2e `code`), in no package yet. With the SDK (section 24), which
it's for: an app written, built, run and installed on FreeBSD-X itself, without VS Code. An
app of its own ("Code"), as Windows has Notepad and VS Code: Text Editor stays the simple one,
and both use the toolkit's editing field, which has tabs, line numbers, word wrap, find and
replace, and colours for eight languages today.

- [x] (2026-12-28, enforced by the desktop) What Code may do, decided by the user 2026-12-27. It gets two rights no other app but
      the Terminal has, with four limits:
  - one project folder, read and written inside it only; and commands run through the
    Terminal's service (Build, Run, the terminal below)
  - only our own Code, known to the server by who it is, not an app that says it is
  - the folder is picked in the desktop's own chooser, and can be taken back in Settings
  - before the first Build or Run in a folder new to it, it asks whether the folder's authors
    are trusted (a build runs the project's own scripts); reading and editing don't ask
  - what it runs is seen in the panel below, never out of sight
- [x] (2026-12-27) The parts that need no window, with tests: a project's files, a file found
      by part of its name, text found in every file, a build's output read for its mistakes,
      and the editing helpers
- [x] (2026-12-28) A folder opened as a project: its tree at the side, files opened in tabs from it, new,
      renamed and deleted there
- [x] (2026-12-28) Find in every file of the folder, and open a file by typing part of its name
- [x] (2026-12-28) Editing for code: indenting kept and by the language, matching brackets shown and
      closed, a line or block commented, moved and copied, several cursors (a word changed in
      all its places at once)
- [x] (2026-12-28) Build and Run from the window: the output below, a mistake's line opened by a click
      (meson and ninja first, as the SDK's starter apps use)
- [x] (2026-12-29) A terminal below, the Terminal's own part
- [x] (2026-12-28: a counter, a to-do list, a note that saves, moving pixels and the two starters,
      from the first page; 2026-12-29: the 2D game and the 3D scene, and New Game and New 3D App) Example apps, opened from Code's first page and its New menu: small, whole apps to read,
      run and change (a counter, a to-do list, a notes app that saves, a drawing canvas, a
      2D game and a 3D scene once their libraries are ready). Opening one copies it to a folder
      of the person's own; each is built by the tests, so that none goes stale. (Asked for by
      the user, 2026-12-27)
- [x] (2026-12-28) For an app of ours: New app from a starter, Run in the desktop, Install with `xpkg`
- [x] **Libraries** (decided by the user, 2026-12-28): a page where a project gets a library when it
      needs one, from Meson's public list (the WrapDB: 367 libraries, 2026-12-28), as Xcode, CLion,
      Qt Creator and Arduino have it. After the installation on a USB drive
  - [x] (2026-12-28) Search and Add: the library's `.wrap` goes in `subprojects/` (its version and checksum in it),
        and the line in `meson.build` is written once the change has been shown
  - [x] (2026-12-28) It's the project's, not the computer's: no password. It goes inside the app, so whoever
        installs the app needs nothing more
  - [x] (2026-12-28) Its licence shown before it's added, read from the library itself (the list doesn't say it),
        with a word of warning for the GPL. Said too: its build runs with the person's rights
  - [x] (2026-12-28) Taken out again
  - [x] (2026-12-28) A newer version said and fetched; if that fails, all stays as it was
  - [x] (2026-12-28) A build that fails for want of a library's header, or of a dependency, offers to find it
  - Box2D: the list has 2.4.1 and `xgame` 3.2.0. Neither goes into the desktop's package; whoever
    wants 2.4.1 adds it here. A game gets physics with `xgame`, from the SDK
- [ ] What the code means, from a language server (clangd first): mistakes underlined while
      typing, names completed, go to where a name is defined, rename
- [x] (2026-12-28) Git: what changed marked beside the lines, a list of changed files, commit
- [x] More languages coloured (2026-12-28: Rust, Go, Meson, TOML, YAML and Makefiles;
      2026-12-29: C++ in full, and blocks folded)

*Done when:* the starter app is made, changed, built, run and installed from the code editor
alone, and a mistake typed in it is underlined and its line opened from the build's output.

### 26. A local AI set up with a button
Added 2026-12-28, at the user's request. The Assistant hears with whisper.cpp, which our
package brings, but its speech model and the AI that answers are set up by hand: whoever
installs FreeBSD-X has an Assistant that needs an online service. On the user's laptop it was
set to llama.cpp, with none there. FreeBSD has llama.cpp as a package (`llama-cpp` 10975, 18 MB,
MIT), the version `tools/setup-local-model` builds, on the same `ggml` as whisper.cpp, which has
Vulkan in it. Who does it: the Assistant session, asked 2026-12-28.

- [ ] "Set up a local AI" in the Assistant's Settings: the sizes said first, `llama-cpp`
      installed as the system's packages are (the desktop asks for the password), the model
      fetched and checked against its SHA-256, started, and at each sign-in; removed there too
- [ ] The speech model fetched the same way (base, 142 MB; small hears Korean better)
- [ ] The models aren't in our package: over 1 GB, for everyone
- [x] (2026-12-28) The graphics card measured against the processor on the laptop (i7-8550U, UHD 620; tokens a
      second read / written, the 1.5B model): FreeBSD's package 5.3 / 4.1 on the processor, 30 / 6.6 on the
      graphics chip, and there only with its memory asked for in small pieces; a build of our own with the
      processor's newer instructions 65 / 21. So the processor, with our own build: `packaging/mkllama.sh`,
      in our package (18 MB). It takes 1.8 GB of memory while it runs. (The iMac: the processor too. Its cards
      are too old for Mesa's Vulkan)
- [x] (2026-12-29) The port makes the same llama.cpp, and the package has every licence notice of
      its parts (two were missing); Settings > Licences lists our own ffmpeg and llama.cpp
- [ ] Chosen but not there: the Assistant says so, and offers to set it up

*Done when:* on a fresh installation, someone presses the button, waits for the download, and
asks a question with the network cable out.

---

### 27. The system apart from what's changed: for phones and tablets, and simpler resets
Added 2026-12-29 at the user's request. On phones and tablets nothing repairs a system: it's
read-only, only updates replace it, and a reset throws away what was changed. FreeBSD-X goes there
in steps, of which the first two help computers as well.

- [ ] **Defaults apart from changes.** What every FreeBSD-X has goes with the package, where FreeBSD
      looks for a maker's defaults (`/etc/defaults/vendor.conf`), and an update can
      change it. `/etc/rc.conf` has only what's this device's own: its name, networks and driver
- [ ] **What's this device's own in one place,** with a list of it: accounts, networks, the time
      zone, SSH's keys, settings. A reset that keeps files keeps those; everything else in the
      system is the package's
- [ ] **People's data under a key of its own.** Erasing is then destroying that key: seconds, not the
      whole disk overwritten. (Now the new system is on the same encrypted disk, so its key can't go.)
      New installations only
- [ ] **A read-only system.** Updates make the next one beside it, as they do now (boot
      environments), and the device starts it; if it doesn't come up, the one before. Nothing
      else writes to it. Programs from FreeBSD's packages need a place of their own then: to be
      designed before this step
- [ ] **A system that's checked as it starts,** from a signature, on devices whose firmware can
- [ ] A reset then: *settings* (the device's own forgotten), or *everything* (the key destroyed);
      the system stays at its newest version, and nothing has to be installed again

*Done when:* a tablet that was reset is ready for a new person in under a minute, with its updates.

### 28. Apps that run elsewhere too
Added 2026-12-30, at the user's request ("like Flutter, and easy programming"); a plan, not
started. (It had a first half, apps written in JavaScript with our own controls: taken out
2026-12-31 by the user's decision. Easy to write is section 9's work, in C++: the screen said
from the app's state, the short way to write trees, values that redraw by themselves.)

**Elsewhere too: the toolkit as WebAssembly, in any browser.** Our apps run only here: the
toolkit speaks to our compositor and our desktop's services. Rather than a port to each system,
one port to the browser, as Flutter has for the web: the toolkit and an app compiled to
WebAssembly, drawing into a page, with nothing to install on Windows, macOS, Linux or a phone.
- [ ] Not known yet, to find out first: how the toolkit's drawing (Vulkan) is to reach a
      browser (WebGPU, or the CPU renderer into a canvas). (Our own Browser does run
      WebAssembly: an interpreter of the 1.0 core and what compilers add, without SIMD,
      threads or exceptions. Whether something the toolkit's size runs in it, and how fast,
      isn't tried.)
- [ ] A host for the browser in place of the compositor: a window is the page, input comes
      from its events
- [ ] The desktop's services as a browser has them, or said to be missing: file windows, the
      clipboard, notifications, settings kept; no sandbox of ours (the browser's instead)
- [ ] The starter app in Chromium and Firefox, from one build command
- [ ] Only if that is worth it: a host for Linux (Wayland) as the first system of its own;
      Windows, macOS and Android after that, each a large piece

A feature: it comes after "What comes next" at the top, unless the user says otherwise.
The toolkit is the lead's.

### 29. An app's life: started, in front, behind, ended, and back again

Asked for 2026-12-31. What there is grew a piece at a time: apps start from the launcher, by a
file's kind, or at sign-in (login items); a window is told when the person is at it
(`XApplication::inFront()`, 2026-12-30); an app can answer its window being asked to close
(`XApplication::setOnCloseRequest`), and that is the only such moment the toolkit gives; a stuck
app can be made to quit, and crashes are kept. What's missing, in the order it's worth doing:

- [x] **1a. Asked before the end** (there already, found on reading 2026-12-31; this section
      first said it wasn't): before signing out, restarting or switching off, the shell asks every
      window whose app wants to be asked (`DesktopSessionOpcode::AskToClose`, `kAsksToClose`), as
      its close button would, names the first that's still open, and goes on once none is left
      (nor a program running in a Terminal, nor a copy under way). Twelve of the 33 apps ask:
      Archive, Calendar, Code, Contacts, Files, Image Viewer, Mail, Music Player, Notes, PDF
      Viewer, Text Editor, Video Player.
- [ ] **1b. What's left of ending politely.**
  - [x] (2026-12-31) A "you're ending" every app can hear: `XApplication::setOnEnding`, called
        once just before `Run()` returns, whether the window closed, the desktop went, or the
        system asked (SIGTERM, SIGHUP, which ended the process on the spot before). Not a question.
  - [x] (2026-12-31) Chat: what's half written is kept for its room, over another room and over
        an end and a start (in its private folder; gone with signing out). e2e in `chat`.
  - [x] (2026-12-31) Mail already kept a draft a little after the last key and on closing;
        ended from outside sooner than that, the last words went. Saved as it ends now. e2e
        `mail-ended`.
  - [x] (2026-12-31) The Browser: what was typed into a page's form is kept with the tab's
        state and put back when the tab is reopened or come back to (never passwords, hidden
        fields, files, card numbers, or what a site marks as not to be remembered; only into
        the same page). e2e `web-form-kept`. (After a sudden end: the same state, not tried.)
  - [x] (2026-12-31) A page's own "leave this page?" (`beforeunload`), once something was done in
        it: on going elsewhere (e2e `web-leave-asked`) and on closing its tab or window, every
        tab of that that asks (`tab-close-asked`). A page that doesn't answer in two seconds is
        closed. Not on signing out: the tabs come back then.
  - [x] Settings: looked at 2026-12-31, nothing to do. Its switches take effect as they're
        pressed; the few fields with a Save (proxy, name servers, an account's name) lose only
        what's in the field, as anywhere.
  - [x] Calculator, Clock, Maps, Weather, Camera: looked at 2026-12-31, nothing to change. The
        first four keep each choice as it's made (only an app killed within 0.4 s of one loses
        that one), alarms and timers are the desktop's, and a recording the Camera is making is
        a whole video whether its window is closed, it's killed or the desktop ends. e2e
        `apps-ended`. What's only typed (a sum, a search) goes, as anywhere.
  - [x] (2026-12-31) Notes: ended from outside, the words since the last pause went, and typing
        on without a pause was never saved. Saved now as it ends, and every four seconds of
        typing on. e2e `notes-ended`. Music, Video Player and PDF Viewer keep the place as they
        end (it was up to ten seconds old).
  - [x] The others: looked at 2026-12-31, nothing to change. Terminal's shells are the desktop's
        and outlive its window; Files, Archive, Calendar, Contacts and Image Viewer ask before
        they're closed; Disk Manager's formatting is the desktop's; Font Manager, Color Picker,
        Welcome keep each choice as it's made.
  - [ ] Assistant: a chat is kept after each answer, so ended in the middle of one, that
        question and what was answered so far go.
  - [x] (2026-12-31) Text Editor and Code: what isn't saved is kept aside as it's written
        (`xkit/kept_aside.h`: a second after the last key, every four while typing on; 32 MB at
        most) and is back, not saved still, the next time the app opens, after a crash, a forced
        end or the desktop's. In the editor as "name (recovered)", to be saved with Save As: the
        file isn't opened by a name read from the app's own folder. In Code in the file's own tab,
        once its folder is open. A power cut may lose the last half minute. e2e `editor-kept`,
        `code-kept`.
  - [x] (2026-12-31) Image Viewer: a picture's edits that aren't saved are kept the same way (the
        steps, not the picture) and are back when the same picture is opened again; opened with
        none, it says which one has some. e2e `viewer-kept`.
  - [x] (2026-12-31) End Process in the Task Manager asks first: an app that asks before its
        window is closed comes in front and asks, with no time limit (one would take the work
        of who's still reading). Again within a minute, it offers to force it. Others are told
        to end, as before. e2e `end-asks`.
- [ ] **2. Back where it was.** At the next sign-in, or after a crash, what was open is open again.
      Looked at 2026-12-31: "Open the apps from last time" (Settings, off unless it's turned on)
      opens the apps, without their documents or places; the Browser keeps its own tabs and asks
      about them after a sudden end; windows' places aren't kept at all.
  - [x] (2026-12-31) A crashed app's notice has "Open Again", on the file it was opened with (not
        a Terminal's script, which would run again); so has one ended for want of memory. By a
        press only, so one that crashes as it starts can't go round. e2e `open-again`.
  - [x] (2027-01-01) Documents: Text Editor (every tab, the one in front too), PDF Viewer, Image
        Viewer (the picture gone on to), Video Player (paused) and Files open what they had open,
        each copy that ran. The desktop keeps which files the person opened in an app, or gave it:
        never a path the app names, which would be a way out of its sandbox. Kept only while the
        setting is on. A file that's gone is passed over, and said in one line. e2e
        `back-where-it-was`.
  - [ ] Code its files' tabs (it opens its folder again already, and may read all that's in it).
  - [ ] Windows: size, place, workspace and screen; on the main one if that's gone.
  - [ ] The Browser's tabs by the same setting, asked about once.
- [ ] **3. Running with no window, by permission.** An app asks to keep a small part of itself
      going after its window is closed (Chat and Mail for their notifications, Music to go on
      playing); the person is asked once, and Settings lists which apps run so and stops any of
      them. Until then an app that's closed does nothing: "messages while Chat isn't running"
      waits for this.
- [ ] **4. Behind costs less.** An app that's hidden or minimized is drawn nothing and can be
      slowed or held, as phones and macOS do; measured on the laptop's battery first, and never
      for one that plays sound, records, shares the screen or has asked (3).
- [ ] Also: one running copy or several is each app's own choice today (a second start: a second
      window, or a second process); and nothing asks apps to give memory back before the system
      ends one for want of it.

The toolkit, compositor and shell are the lead's; xsessiond (signing out, shutting down) is the
laptop session's.

### 30. Starting up: the screen first, and nothing waits for the disk or the network

*Asked for by the user, 2027-01-01.* Measured on the iMac (hard disk, Wi-Fi) that day: the
kernel and file systems take 19 s; setting up Wi-Fi another 15 s, during which everything else
waits; webcam, Tailscale and the clock 8 s more; only then, 43 s in, may the session service
start. FreeBSD starts its services one after another, and ours comes after the network. Then,
with nothing of the desktop in memory yet, the sign-in screen takes 7 to 13 s to draw (0.5 s
when the files are in memory), and the desktop stood still for 2 to 4 s while it waited for
the disk.

- [ ] **The screen first** (laptop session: xsessiond's rc script, the installer). The sign-in
  screen needs the file systems and the graphics driver, nothing more: xsessiond asks for
  those instead of `DAEMON`, and so comes before the network.
- [ ] **Nothing waits for the network** (laptop session). Wi-Fi and its address, the clock,
  Tailscale, the webcam and Bluetooth start behind the sign-in screen; an installed FreeBSD-X
  is set up that way. Which part of the Wi-Fi set-up takes the 15 s isn't known yet: the
  boot report below is to say.
- [ ] **A shorter boot menu** (laptop session, the installer): the loader's countdown before
  the kernel starts.
- [x] **Read ahead while the password is typed** (lead session, 2027-01-01; not yet measured
  after a real restart). The desktop keeps a list of the programs, libraries and fonts it and
  its apps used while starting (`xserver/start_up.h`; nothing of the person's own); at the
  next start a helper thread reads them through from the first moment, so the sign-in screen
  and signing in find them in memory. To come: xsessiond doing it before the desktop begins.
- [ ] **The desktop server never reads the disk where it draws** (lead session): file types,
  the apps' folders and the like are read by a helper thread, and the screen and pointer go
  on. Done 2027-01-01: the window titles' fonts (the 2 s stop with the first window). What
  else there is, the report below is to show. (Section 5, "Nothing blocks the desktop", for what happens at the start.)
- [ ] **Late starters** (AI session): the Assistant's model and voices, 1.2 GB, are loaded
  once the desktop is idle, not when signing in, where they take the disk from the taskbar
  and the first app.
- [x] **A boot report** (lead session, 2027-01-01): every start writes `Start-up:` lines to
  the session's log: how long each stage took up to the taskbar, and once after each boot
  what the system started before the desktop and when (a gap is where the boot waited).

### 31. The locked profile for phones and tablets; the desktop limits nobody
Decided by the user 2027-01-01, and settled that night: on the desktop an ordinary account is
kept from the system and from other people by FreeBSD itself, each app is in its own sandbox
whoever started it, and the desktop adds no limits of its own. Limits tried that day for
accounts that don't administer the computer (no Terminal, no consoles, Files kept to the
account's own places) were taken out again (xserver 085afe1, scripts 2d0abca). The full
sandbox, where a person runs nothing that wasn't installed for them, is for phones and tablets.

**The desktop (done)**
- [x] Every account: Terminal with its own shell, the consoles behind Ctrl+Alt+F1…F12,
      Ctrl+Alt+Esc, and all of the computer in Files, read-only outside its own places; what
      it can read there is what FreeBSD's permissions let it (xserver 71086b1, 085afe1, Files
      299e58f; e2e `files-above-home`, `ordinary-account`)
- [x] No app of the home may take a system app's name (`com.freebsdx.*`) in the shell's list,
      as the compositor already refuses (xshell 2b7f71e)

**Kept for the locked profile, doing nothing on the desktop**
- [x] One rule for who administers: root, or the wheel group (`xserver/administers.h`)
- [x] Terminal's words for an account that gets no shell, and the field that carries why
      (protocol 31d6884, Terminal c3d85b0, xkit 7950583)
- [ ] No Terminal but a jailed one, no consoles and no Ctrl+Alt+Esc for an account that
      doesn't administer; Files kept to its own places (as xserver fb90434 had them, behind
      the profile)

**A shell in a jail (built, not connected)**
- [x] The jail: only the system read-only, the account's home, a small /tmp and a handful of
      devices; no network, no root rights, its own group alone. Made by xsessiond, one per
      account per session (`jail_plan.h`, `jail_shell.cc`; xserver c0fce5e…43b58ee). Checked as
      root on a real computer: 51 of 51 (`jail_shell_check`, not installed)
- [ ] Terminal asking for it for an ordinary account (written, kept aside on the local branch
      `jailed-terminal` of xserver), and xsessiond's side of the request (`JailShell`)
- [ ] Network for it, account by account, switched on by an administrator in Settings
      (`/var/db/freebsd-x/shell-network`)

On the desktop this jail would be a limit, not a wall: the home is shared with the desktop
outside it, so what the shell writes there the desktop may run. That is why it isn't connected
yet. It becomes the wall once these are closed, for the locked profile only:

**The locked profile (phones and tablets): the ways out through the home, found by reading 2027-01-01**
- [ ] Autostart entries in the home start installed apps only, never a command
      (`xshell/src/main.cc` runAutostart)
- [ ] `~/.login_conf` gives the session no environment and no path (xsessiond's
      `setusercontext` with everything)
- [ ] `~/.config/freebsdx/environment` may not set LD_*, PATH or the variables that name a
      program (FBX_BROWSER_ENGINE, FREEBSDX_LLAMA_SERVER, XMTP, XSMB, the helpers')
- [ ] No app is started from the home's own apps folder; apps are installed for everyone by
      an administrator. Nor from `~/out`
- [ ] The local AI's server only from the system's place, not `~/.local/opt`
- [ ] To be tried: Vulkan layers and drivers named in the home; Chromium's profile (native
      messaging hosts, PKCS#11 modules); `~/bin` at the end of PATH; `~/.ssh/authorized_keys`
      where remote login is on

*Done when:* on a tablet, an ordinary account with a terminal can run nothing outside its jail,
tried by someone who means to.

## Completed

- [x] DRM/KMS direct display server (no X11)
- [x] Vulkan compositor with per-output render targets
- [x] Wayland compatibility bridge
- [x] xkit UI toolkit (Widget → Element → RenderNode)
- [ ] **Chat** — a Matrix client of our own (`apps/Chat.xapp`, MIT; written from the Matrix
      specification): accounts on any homeserver, rooms and talks with one person.
  - [x] (2026-12-30) The protocol's layer, with no network in it: JSON, the requests
        (sign-in, sync, sending, older messages, read marks), what the answers say, and
        the rooms kept from one sync to the next (names, people, messages in order, edits,
        removals, ours shown while on their way). `chat matrix`: 14 tests by now.
  - [x] (2026-12-30) The way out: the connections the desktop agrees to, a server at a time
        (the manifest's `"servers": "user"`, as the Assistant's): no new rule was needed.
        https only, but for a server on this computer. Not yet tried against a real
        homeserver: the tests' is on this machine, over plain http.
  - [x] (2026-12-30) The app: sign-in (with why it failed), the list of rooms, a room's
        messages, writing, invitations, earlier messages, read marks; the account kept for
        its owner alone; Korean; the design system's roles throughout. e2e `chat`.
  - [x] (2026-12-30) Pictures shown among the messages (also from servers that have them
        at the old place), Save… for any file, Attach… (25 MB at most).
  - [x] (2026-12-30) Notifications of others' messages while Chat runs, many at once as
        one; none for the room that's open while Chat is in front (the compositor tells a
        window when it is: `RenderMessageStatus::InFront`, `XApplication::inFront()`).
  - [ ] Left of these: the unread count on its icon; a picture seen large; a file opened in
        its app; messages while Chat isn't running (that needs a service).
  - [x] (2026-12-31) End-to-end encrypted rooms, our own on libcrypto: Megolm for the room,
        Olm for the keys' way to each device, this device's signed keys and one-time keys.
        What's written in an encrypted room goes out encrypted or not at all; pictures and
        files with a key of their own, checked against the message's hash before they're
        opened; a message the server puts in a second time isn't shown as said again; the
        keys kept in Chat's private folder, saved before anything made with them is sent.
        Megolm reads the reference's published message, Olm talks to libolm both ways (as a
        test beside the tree: none of it in ours). e2e `chat-encrypted`, with another person
        (`tests/chat_peer`) and a made-up homeserver.
  - [x] (2026-12-31) Starting a chat with a person, going into a room by its address,
        invitations, several files attached at once. e2e `chat-start`.
  - [ ] Encrypted rooms, what's left: tried against a real homeserver; devices verified (now
        every device the server lists for a room's people gets the room's key, and a new
        one isn't pointed out); keys asked for again when one didn't come; the keys kept
        under the Keychain instead of as a file; a backup of them on the server.
- [x] xrender GPU 2D engine (SDF text, squircles, vector paths, images)
- [x] XBus service bus (audio, notifications, hardware, portals, display)
- [x] Multi-workspace window management (2026-12-29: Super+1 to 9, with Shift the window too)
- [x] Window snap (left/right half, maximize, restore)
- [x] Alt+Tab window switcher
- [x] Multi-monitor support (move windows across outputs)
- [x] Taskbar with window list + workspace indicator
- [x] Layer shell (shell surfaces, overlays)
- [x] Wayland title propagation (bridge → xserver)
- [x] Clipboard (XBus portal)
- [x] Notification service with auto-dismiss
- [x] Screen capture service (Screencopy)
- [x] Hardware cursor (DRM CRTC plane)
- [x] DRM hot-plug monitor (udev)
- [x] Apps: Terminal, Text Editor, Files

---

## Recently Completed

- [x] **HDR Output** — DRM `HDR_OUTPUT_METADATA` connector property with HDR10 static metadata (SMPTE ST 2084 / PQ, BT.2020 primaries); `isHdrCapable`/`setHdrEnabled` on DrmDevice; `VK_FORMAT_A2R10G10B10_UNORM_PACK32` + `DRM_FORMAT_XRGB2101010` 10-bit scanout when HDR active; `getDrmFormat()` per-output format selector in VulkanCompositor; `SetHdrEnabled`/`QueryHdrCapable` XBus opcodes; Settings HDR toggle (1000-nit HDR10 default)
- [x] **HiDPI / Fractional Scaling** — per-output scale (1×/1.5×/2×), logical vs physical pixel split across OutputInfo, WindowStack, Vulkan compositor, cursor, and SurfaceReady dims
- [x] **Settings App** — Appearance (dark mode, accent), Display (brightness, night shift, HiDPI scale), Sound (volume, mute), Network (Wi-Fi, VPN), System (updates, diagnostics)
- [x] **Direct GPU Rendering (DMA-buf / EGL)** — `XGpuSurface` API: DRM render node → GBM BO → EGL surfaceless context → GL FBO → PRIME DMA-buf export via SCM_RIGHTS; `GpuDemo.xapp` as reference app
- [x] **Variable Refresh Rate (VRR)** — DRM `VRR_ENABLED` CRTC property via atomic commit; auto-enabled at startup on capable outputs; Settings toggle; capability preserved across hot-plug; `QueryVrrCapable` XBus opcode for apps to query state
- [x] **File Associations + MIME types** — `com.freebsdx.MIME` XBus service; extension→MIME table (50 types); manifest `mime_types` array; `QueryHandler/SetDefaultHandler/ListHandlers` opcodes; Files app opens files via MIME lookup + `LaunchWithFile` shell broadcast; TextEditor handles `--open <path>`
- [x] **App Package Manager** — `.xpkg` format (gzip-compressed tar of one `.xapp`); `com.freebsdx.AppManager` XBus service (`ListApps/Install/Uninstall/GetAppInfo/InstallProgress`); `xpkg` CLI (`list/install/uninstall/pack/info/search`); `AppManager.xapp` GUI with install-from-path, paginated app list, live progress bar, and Remove per app
- [x] **Capsicum per-app sandboxing** — `cap_enter()` in `XApplication::Run` after Vulkan+font init (shell excluded); `cap_rights_limit` on socket + stdio fds; `com.freebsdx.Sandbox / EnterSandbox` XBus notification; server marks client as sandboxed and denies system-wide writes (Theme, Display scale/VRR)
- [x] **Drag and Drop** — `com.freebsdx.DnD` XBus service (`StartDrag/DragEnter/DragLeave/Drop/DragEnd`); `DragSourceWidget` detects drag gesture (8px threshold) and calls `XApplication::startDrag()`; compositor hit-tests surfaces, routes DragEnter/Leave/Drop to target clients; `XApplication::setOnDrop()` for drop registration; Files app wraps file rows in `DragSourceWidget` (`text/uri-list`); TextEditor accepts drops to open files
- [x] **ZFS Integration** — `PortalOpcode::ZfsSnapshot/ZfsRollback`; portal service resolves dataset via `zfs list`, creates timestamped snapshots (`zfs snapshot`), rolls back with `zfs rollback -r`; Files app gains "Snapshots" header button that navigates to `.zfs/snapshot/` virtual directory; snapshot view shows per-entry "Restore" button and "+ Snapshot" button to create new snapshots instantly
- [x] **Theme Engine** — `ThemeOpcode::GetTheme/SetTheme` + `ThemeSetRequest`/`ThemeState` protocol structs; `ThemeManager::setAccentIndex()` with 3 presets (Blue/Purple/Orange); accent piggybacked in `ThemeChanged.value_b_`; server persists `dark_mode + accent_idx` in `~/.freebsdx-theme`; `XApplication::Run` queries `GetTheme` after mount and fires `onThemeChanged()` to all elements; `RenderDivider` reads `ThemeManager` live instead of hardcoded grey; Settings dark mode toggle and accent radio directly call `com.freebsdx.Theme / SetTheme` (previously broken — went to Config service); Settings initialises controls from `GetTheme` response on connect
- [x] **Font Rendering Stack** — Dynamic Unicode glyph cache (`GlyphCache`, 2048×2048 pages, on-demand rasterization of any Unicode codepoint); font variant registry (`FontFace`, `FontWeight`, `FontStyle` enums) with Fontconfig discovery and FT face caching; variable font `wght` axis wired via `FT_Set_Var_Design_Coordinates` + `hb_ft_font_changed`; HarfBuzz kern/liga/calt/clig/rlig features enabled globally; RTL and complex-script auto-detection via `hb_buffer_guess_segment_properties`; emoji fallback face (Noto Color Emoji / system emoji) with zero-glyph re-shaping; `TypographyBackend` owns the SDF Vulkan pipeline (per-vertex RGBA, proper vertex input state, alpha blending, dynamic viewport); per-frame `beginFrame`/`addText`/`flushAndRecord` API replaces stub `vkCmdDraw(3,1,0,0)`; `RenderText` exposes `setFontWeight`/`setFontStyle`/`setFontFamily`; `TextData` protocol struct extended with `font_weight_`/`font_style_`/`font_family_[32]`; meson.build gains harfbuzz + fontconfig deps and missing source files
- [x] **Touchscreen / Stylus Input** — 10 new `InputEventType` values (`TouchDown/Move/Up`, `StylusDown/Move/Up/Proximity`, `GesturePinchBegin/Update/End`); `InputManager::setScreenSize()` feeds libinput absolute-coordinate transform; slot-0 touch dual-emits `TouchXxx` + backward-compat `MouseButton/MouseMove` so all existing widgets work untouched; `touch0_prev_x_/y_` tracks previous position for relative delta synthesis; stylus pressure encoded in `modifiers_` `[0..65535]`, tilt packed as two int16s in `char_value_`; pinch scale encoded as `modifiers_ = scale * 1000`; `main.cc` routes `TouchDown` through window focus/raise before forwarding; `GestureDetectorWidget` (tap + pan + pinch) and `DrawingSurfaceWidget` (stylus + finger drawing) added to xkit; `DrawingSurfaceWidget` falls back to finger input when no stylus is present
- [x] **Accessibility Tree** — `SemanticNode` tree with `role/label/value/focused` fields; `getSemanticTree()` overrides on TextElement ("Label"), ButtonElement ("Button", extracts child label), TextInputElement ("TextInput", exposes current text + focus), CheckboxElement ("Checkbox", checked/unchecked), SwitchElement ("Switch", on/off), SliderElement ("Slider", percentage value), RadioButtonElement ("Radio", selected/unselected); MultiChildElement and SingleChildElement recurse into children; `Widget::setAccessibilityLabel/Role()` + `RenderNode` propagation via `apply_widget_props`; `AccessibilityService` XBus hub (`com.freebsdx.Accessibility`): Subscribe/Unsubscribe for screen readers, Announce broadcast (UTF-8 text, fits in XBusMessage.payload_), UpdateTree (paged `AccessibilityTreePage` — 3 × 64-byte `AccessibilityTreeNode` per message), QueryTree replays stored tree; `XApplication::announce(text)` for live-region updates; `requestFocus()` auto-announces focused element's role+label+value; `XApplication::updateAccessibilityTree(root)` serialises full element tree and sends to compositor in pages; `AccessibilityService::BroadcastAnnounce()` for compositor-generated events (e.g. new surface focused)
- [x] **Input Method Editor (IME)** — `ImeService` compositor-side XBus service (`com.freebsdx.IME`); romaji→hiragana engine with 85+ entry table (digraphs before monographs for longest-match), double-consonant っ rule, n+consonant→ん rule, Backspace/Escape/Enter handling; `FilterKeyPress()` called in main.cc before every KeyPress forward — returns true=consumed; `ImePreedit`/`ImeCommit` InputEventType values with UTF-8 packed into value_a_/value_b_ (up to 8 bytes), length in modifiers_; `IMEOpcode::Activate/Deactivate` + `IMEActivateRequest` (locale_ field: 0=passthrough, 1=Japanese); `TextInputWidget::setLocale()`; `TextInputElement` sends Activate on focus click and Deactivate on unmount, handles Preedit (accent-colored inline preedit_node_) and Commit (append to text_, clear preedit)
- [x] **Printing (CUPS)** — Print (Ctrl+P) in Text Editor, Notes, PDF Viewer and Image Viewer; `Print::document` for other apps (sdk/xkit docs/GUIDE.md). The desktop shows the one print window (printer, copies, pages, paper, colour, sides, or Save as PDF) and an app can hand over a document only after Print was pressed there: `com.freebsdx.Print` Ask → Answer (the shell only) → Submit, with the PDF in shared memory. Left: web pages, adding printers in Settings
- [x] **Wayland Security Context Protocol** — `wp_security_context_manager_v1` + `wp_security_context_v1` implemented in the Wayland bridge; `com.freebsdx.SecurityContext` XBus service (`SetContext`/`GetContext` opcodes) routes identity to xserver; `SecurityContextInfo` struct (256 bytes) carries `surface_id_`, `app_id_[64]`, `sandbox_engine_[32]`, `instance_id_[32]`; `IpcSocket` extended with per-socket `app_id_`/`sandbox_engine_`/`instance_id_` fields; `SecurityContextService` maintains per-surface override map for bridge clients; bridge tracks `client_security_contexts_` map keyed by `wl_client*` with `wl_client_add_destroy_late_listener` cleanup; security context relayed to xserver on `createSurface` for pre-tagged clients and from `xdgToplevelSetAppId` as best-effort fallback; xkit `XApplication::Run` sends `SetContext` (with `XAPP_ID` env var + PID as instance_id) before Capsicum `cap_enter()`; nested security context bind forbidden via map check
- [x] **Constraint-Based Layout Engine** — `MainAxisAlignment` (Start/Center/End/SpaceBetween/SpaceAround/SpaceEvenly) and `CrossAxisAlignment` (Start/Center/End/Stretch) enums in `layout.h`; shared `flexLayout()` static method on `RenderNode` implements full CSS flexbox algorithm (two-pass measure + free-space distribution + justify-content offsets + align-items cross placement); `RenderFlexColumn`/`RenderFlexRow` delegate entirely to `flexLayout()` with `axis=1`/`axis=0`; `gap_`, `main_axis_alignment_`, `cross_axis_alignment_` on every `RenderNode` base (set by `apply_widget_props`); `flex_grow_`, `flex_shrink_`, `flex_basis_` per-child properties on `RenderNode`; four-side `margin_top_/right_/bottom_/left_` with `setMarginAll`/`setMarginSymmetric` helpers; `RenderFlexible` transparent wrapper node carries flex child properties; `FlexibleWidget` + `FlexibleElement` in xkit widget layer with `Flexible`/`Expanded` aliases; all flex/margin/gap Widget properties propagated via `apply_widget_props` on every `syncState()` call; `RenderSpacer` simplified to set `flex_grow_=1` instead of overriding `isFlexible()`

---

## Planned

### Protected media (our own, asked for 2026-12-29)
Our own content protection for video and sound, for content whose owner chooses it (a FreeBSD-X
store, a school's lectures, an app's own films). It does not play Netflix or any service that
uses Widevine, PlayReady or FairPlay: those give keys only to the modules they have approved.
Not a copy or a reimplementation of any of those. Named apart from `kernel/xdrm`, which is the
graphics driver.
- [ ] **1. The open base** — encrypted media as the standards have it: ISO Common Encryption
  (`cenc`, AES-CTR) read by our player, and in the Browser the W3C's Encrypted Media Extensions
  with its Clear Key system (the page supplies the key). Useful by itself; everything below
  plugs in behind it. (The engine's part is the Browser session's.)
- [ ] **2. Licences** — our own key system: a licence server (our MIT code) that gives a content
  key to a device's public key, with rules (until when, how many devices); a packer that
  encrypts a film and lists it with the server.
- [ ] **3. Keeping the key from the user's other programs** — the decoder for protected media in
  a sandboxed process of its own that only the compositor gives pictures to the screen for, and
  no screenshots, recording or Remote Desktop of a protected window.
- [ ] **4. Hardware** — where a computer has a TPM 2.0, the device's key is kept in it. Without
  one (the 2011 iMac has none) the protection is only as strong as the operating system's own
  walls, and an owner with root can get past it: said plainly to whoever publishes with it.

### Mobile internet: modem dongles now, phones and tablets later (asked for 2026-12-31)
"we added GPS can you add modem for modem dongle or mobile and tablet in the future". Mobile
data from a USB dongle (or a laptop's built-in modem), shown and set like Wi-Fi; the same
service then serves the built-in modem of a phone or tablet. FreeBSD 15 has the drivers; the
desktop has nothing for them yet. There are three kinds, which reach the internet in three ways:
- A dongle that is a network card to the computer (most sold today, Huawei's "HiLink" and the
  like, and a phone sharing its connection over USB): `cdce`, `urndis` or `ipheth` give an
  Ethernet interface (`ue0`) and the dongle hands out an address. Only shown for what it is.
- MBIM, the standard of newer dongles and of the modems built into laptops and tablets: `umb`
  gives `umb0`; the SIM's PIN, the APN and roaming are set by `umbctl` (root: xsessiond).
- Older ones speaking AT commands over a serial port (`u3g`, `uhso`: `/dev/cuaU*`): signal,
  network and SIM by AT. Their data needs PPP, which FreeBSD 15 no longer has: later, and only
  if a dongle like that is in use.
Steps:
- [x] **1. The modem service** (`com.freebsdx.Modem`, in xserver beside the GPS's): finds the
  modems of all three kinds, says for each the SIM's state (ready, PIN needed, PUK needed, none),
  the network's name, the signal in bars, LTE/3G, roaming, connected or not, its address. Parsers
  apart and unit-tested (umbctl's status, AT replies); the root parts as privileged verbs
  (`modem.pin`, `modem.connect` with the APN, `modem.disconnect`), the PIN never in a log.
  A made-up modem for the tests (a pty that answers AT, a fake umbctl).
  Done 2026-12-31 (xserver 0496d05, protocol dc75a6d): the three kinds found; the SIM, signal,
  network and address told to every app; the PIN to umbctl on its input only. Its tests use a
  made-up status file and stand-in tools, not a pty: unit `xserver modem_info`, e2e `modem`.
  umbctl's PUK sends no new PIN, so a blocked SIM is unblocked in a phone.
- [ ] **2. On the desktop:** a "Mobile network" page in Settings (on/off, the SIM's PIN asked
  for when needed, the APN from a short list of providers or typed, roaming off by default,
  data used), a Quick Settings button, signal bars in the taskbar beside Wi-Fi, and a notice
  when the SIM asks for its PIN. Wi-Fi first when both are there.
  Done 2026-12-31: Settings' Mobile Network (Settings a4af4c9), with the APN typed (no list:
  a wrong APN guessed doesn't connect); Quick Settings' Mobile Data tile and the taskbar's
  signal (xshell 948e3a0). Since then: a notice when the SIM is locked, the data used this
  month and since connecting (Settings), and Wi-Fi with an address is the way out while the
  modem is online (xsessiond's modem.route; the modem's DNS servers step aside meanwhile).
- [ ] **3. More from the modem:** its GPS (many have one, with NMEA on a port of their own)
  given to the GPS service; text messages (SMS) read and sent, by AT or MBIM.
- [ ] **4. Phones and tablets:** the built-in modem (MBIM, or QMI on Qualcomm's: a driver to be
  weighed then), calls and the lock screen's "emergency calls only" when that hardware is there.
Tried on a real dongle when the user has one; which kind it is decides what comes first.

### Signing in with a PIN (asked for 2026-12-29)
A short code of digits that unlocks this one computer in place of the account's password, as on
Windows and on phones. It is for this computer alone: never sent anywhere, no use over the
network, and not the password under another name. The sign-in itself is xsessiond's (the laptop
session's); the Settings page and the lock screen's look go with the rest of those.
- [x] **1. The convenience version** (first) — for any computer, with no special hardware.
  Done 2026-12-31 (xserver 65f2b9a, Settings fd2d05e, lockscreen 834ffd9, xlogin 586e009,
  protocol 8cc5473, scripts 38deaa0): 4 to 12 digits, crypt(3) SHA-512 at 100000 rounds in
  /var/db/freebsdx/pins (root 0600), the gate in xsessiond (1, 2, 4, 8 s waits, then the
  password). Tested headless (e2e `pin`, `own-desktop`); not yet tried on the laptop, and
  in no package yet.
  - Set in Settings, by someone who has just given the account's password; 4 digits at least,
    6 suggested; changed or removed the same way.
  - Kept as a slow salted hash in a file only root reads, apart from the password.
  - The lock screen and the sign-in screen take either: the PIN's digits are enough by
    themselves (no Enter needed once they're all in), and the password field is one press away.
  - What it can't replace: the password is asked for after a restart, after 5 wrong PINs
    (with a growing wait before each further try), after 7 days without it, and for
    administrator actions. Remote Desktop and network sign-ins never take the PIN.
    (5 tries and 7 days: the user's choice, 2026-12-29.)
  - Said plainly in Settings: someone who can read the disk can guess a short PIN, so this is
    a convenience on a computer that is already at home, not a protection of its own.
- [ ] **2. With a TPM 2.0** — where a computer has one, the secret is kept in the chip, which
  gives it up only for the right PIN and counts the wrong tries itself, so that copying the
  disk doesn't help. Shares its TPM groundwork with Protected media step 4. (The 2011 iMac has
  none.)

### The Browser's script engine: speed (measured 2026-12-29, started 2026-12-31)
Pages built by their own scripts take long to be ready in our Browser. Measured on a YouTube
watch page, on the iMac with nothing else running: the static page is shown at 1.3 s and the
page's scripts have run by 3.8 s, but the page's own start-up then keeps the Browser at 2–4
frames a second until about 28 s (45–55 after that). The buttons' icons, which YouTube loads as
its lowest-priority work, arrive at the end of that. The video itself plays in time throughout.
The engine is `sdk/xweb/src/js`, the Browser session's.

Where those 26 seconds go (hardware counters, 33,900 samples, the whole Browser process):
running script 41%; the C library's malloc, free and copying 13%; styling 6%; decoding the
video 6%; the kernel 5%; containers 4.5%; memory collection 4.5%; compiling script 3.5%;
parsing it 3.3%; layout 1.5%. (8% more was the test desktop's software drawing.) Inside
"running script" the interpreter's loop is 9% and nothing else is above 2%: no one function,
call or site is the cause. The engine is evenly slower than Chromium's because of how it is
built.

Single operations, timed (ns): a call that stays in machine code 23, one run by the interpreter
200–250; `{}` 200–330; a closure made 330; `new` and a method 385; a callback from `forEach`
475; `f.call` 250; reading a property that isn't there 260; a second shape at one place 170;
a global name 40–60; `Promise.resolve().then` 1,300; `createElement` 800;
`classList.contains` 2,250; `dispatchEvent` to one listener 13,000; `throw` and `catch`
72,000, and 333,000 through one call.

Tried, and no help (so not to be tried again without a new reason):
- YouTube sends our name its older ES5 code with four polyfills, and a Chrome-compatible name
  its 2021 code. Our engine runs the 2021 code without errors, in the same 28 s.
- Exceptions are slow, but the whole load throws about 350.
- Property lookups that leave the first cache: 5.4 million in the load, 4.5 million of them
  answered by the second; under a second in all.
- Every function compiled to machine code at its first call (`XWEB_JIT_EAGER`): slower.
- `-O3`, thin LTO and no assertions: no difference that three runs of each could show.
- A pooled allocator for script objects, and small objects' properties kept in them: objects
  and scopes made and freed are 0.7% of the load, property storage growing 0.25%. About 1%.
- The interpreted call, line by line: its 200–250 ns is spread over dispatch, set-up, the call
  and the return; trims of 1–2% each.

What would change it (each one large; none decided):
- [ ] Calls inside the interpreter without a C++ call each (one loop, its own frames).
- [ ] A compiler past the baseline one: types learned while running, calls built in.
- [ ] Objects that move, so young ones are collected cheaply (a generational collector).
- [ ] Script parsed only as far as it is called (most of a 9.8 MB bundle never runs).
- [ ] The slow page calls above (`dispatchEvent`, `classList`, listeners), which are separate
  and smaller.

Compared with Chromium 159 on the laptop (2027-01-01, same YouTube page, fresh profile):
Chromium's video moves at 2.5 s and its title and list are there at about 6 s, for 5.5 s of
main-thread work; ours needs about 10 s of it. Our compiled code is a tenth of that time; the
rest is the engine's helpers around it, spread thin.
- [x] **A response read as it arrives** (2027-01-01) — `fetch()` gives a page the answer's
  head and then its body piece by piece (`kFetchStream`, `shared/fetch_stream.h`, xfetch,
  `scriptWebStreamBlocking`, `Host::fetch_pieces`). YouTube's server sends a video's first
  290 KB at once and the rest of that answer over two seconds: the first video data reaches
  the page at 3.5 s, not 5.5 s. Not yet: a GET (asked for whole, it may come from the kept
  files), and an aborted request's transfer stopping.
- [x] The Browser's toolbar (2027-01-01) — its buttons are only icons till the pointer is on
  them; Back and Forward are grey with nowhere to go.
- Tried on 2027-01-01, no help: drawing the page between promise jobs, holding back idle
  work, one lookup table for the whole runtime, the allocator keeping memory mapped.

How it was measured, for whoever goes on: `sudo kldload hwpmc`, then
`pmcstat -P cpu_clk_unhalted.thread -t <pid> -O out.pmc sleep 26` on a Browser of a test
desktop and `pmcstat -R out.pmc -G out.graph`; `pmcstat -p inst_retired.any` on
`out-opt/sdk/xweb/xjs <file>` for a count that the machine's load doesn't move. The engine's
own switches: `XWEB_DEBUG_PERF`, `XWEB_JS_PROFILE`, `XWEB_LOOKUP_STATS`, `XWEB_JIT_STATS`
(printed at exit), `XWEB_DEBUG_GC`, and `XWEB_PROBE` for a look inside a live page. Timings
taken while another build runs swing by a fifth.

### Foundation
- [x] Font rendering stack (HarfBuzz + FreeType) — kerning, ligatures, RTL, emoji, variable fonts
- [x] xkit constraint-based layout engine — flexbox-style, replaces manual coordinate positioning
- [x] Theme engine — dark/light mode switching, accent colors, per-widget overrides

### Platform Services
- [x] File associations + MIME types — "Open with" routing between apps
- [x] App package manager — install, update, uninstall .xapp bundles
- [x] Input Method Editor (IME) — CJK and other complex script input

### Security
- [x] Capsicum per-app sandboxing — capability-mode isolation for each running app
- [x] Wayland security context protocol — restrict bridge clients by app identity

### Hardware
- [x] Fractional scaling per-output (DRM property + xkit logical px)
- [x] Variable refresh rate (VRR / FreeSync / G-Sync via DRM adaptive sync)
- [x] HDR output (DRM HDR metadata, wide-gamut color pipeline)
- [x] Touchscreen / stylus input (libinput touch events → xkit gesture recognizer)

### Ecosystem
- [x] ZFS integration in Files app — snapshot browser, instant undo
- [x] xkit accessibility tree — screen reader support
- [x] Drag and drop (cross-app, XBus portal)
- [x] Printing portal (CUPS backend)

---

## Next

### Power & Hardware
- [x] **Power management** — suspend/resume/hibernate via ACPI (`acpiconf -s`); lid-close policy (`hw.acpi.lid_switch_state`); `com.freebsdx.Power` XBus service (`GetPowerState/Suspend/Hibernate/Reboot/SetLidPolicy/GetLidPolicy/SetSleepTimeout/GetSleepTimeout/PowerChanged`); AC↔battery broadcast every 30 s; `PowerState`/`PowerLidPolicyRequest`/`PowerSleepTimeoutRequest` protocol structs; Settings POWER section (battery status, sleep-after radio, lid-close radio, Sleep/Hibernate/Restart/Shut Down buttons)
- [x] **Backlight control** — `hw.acpi.video.lcd0.brightness` sysctl read/write; `com.freebsdx.Backlight` XBus service (`GetBrightness/SetBrightness/StepUp/StepDown`); `KEY_BRIGHTNESSUP` (225) / `KEY_BRIGHTNESSDOWN` (224) intercepted in `input_manager.cc` → `BrightnessUp`/`BrightnessDown` InputEventType → `BacklightService::step(±10)` in compositor; Settings brightness slider migrated to `BacklightOpcode::SetBrightness` and initialised from `GetBrightness` on connect
- [x] **Bluetooth** — `hccontrol`/`bthidcontrol`/`hcsecd` CLI integration via `popen`; `com.freebsdx.Bluetooth` XBus service (`GetState/SetEnabled/Scan/StopScan/ListDevices/Connect/Disconnect/Pair/Forget`); background inquiry thread broadcasts `DeviceFound`; `DeviceChanged` broadcast on connect/disconnect/pair; `BluetoothDevice`/`BluetoothDevicePage`/`BluetoothState` protocol structs; Settings BLUETOOTH section (enable toggle, device list with ●/○ connection indicator, Scan button)
- [x] **Gamepad / controller input** — evdev `/dev/input/event*` scanning via `EVIOCGBIT` (detect `EV_ABS`+`BTN_GAMEPAD`); `GamepadManager` normalises axes to `[-1000,+1000]` using `EVIOCGABS` min/max; `InputEventType::GamepadButton` (BTN_* code, 1/0) + `GamepadAxis` (logical ID 0–7, normalised value); per-device fds added to compositor event loop; forwarded to focused client; `XApplication::onGamepadEvent(GamepadEvent)` callback for apps; `GamepadEvent{is_axis,code,value,controller_idx}`

### Networking
- [x] **Wi-Fi management** — `wpa_cli`/`ifconfig` integration; `com.freebsdx.Network` extended with `NetworkOpcode` enum (`GetStatus/Scan/Connect/Disconnect/NetworkChanged`); background scan thread via `wpa_cli scan_results` (fallback: `ifconfig scan`); paged `WifiScanPage` (1 network/page); `WifiConnectRequest` (SSID + passphrase → `wpa_cli add/set/enable/select_network` + `dhclient`); `NetworkChanged` broadcast after scan/connect/disconnect; `NetworkStatus` extended with `signal_strength_`; Settings NETWORK panel: status label, SSID list with signal bars + lock icon, passphrase field + Connect button, Disconnect toggle
- [x] **VPN (WireGuard)** — `wg(4)` kernel module + `kldload if_wg`; `com.freebsdx.VPN` XBus service (`GetStatus/Connect/Disconnect/ImportConfig/VpnChanged`); `VpnStatus` (interface, endpoint, tunnel IP, rx/tx bytes from `wg show`); `VpnConnectRequest` (interface name; empty = auto-select first `.conf`); `VpnImportRequest` (path → `/etc/wireguard/` copy, `chmod 600`); `wg-quick up/down` in background thread; `VpnChanged` broadcast after connect/disconnect; Settings VPN section: toggle switch (auto-selects first `.conf`), status label with interface + IP, Import Config tile with `TextInputWidget` path field + Import button; drag-and-drop `.conf` from Files app auto-fills import path via `XApplication::setOnDrop("text/uri-list")`
- [x] **Network status bar indicator** — `signalBars(dBm)` → `▁▃▅▇/▁▃▅░/▁▃░░/▁░░░`; Ethernet detected as `⇄ ETH` when SSID empty; `✕` when offline; `net_btn` (ButtonWidget) replaces plain `wifi_w` text in taskbar; click toggles `quick_panel` overlay (300×380, `setFixedSize`); quick-connect panel: connection name + IP + signal + `↓ xx KB/s ↑ xx KB/s` bandwidth; Scan button (paged `WifiScanRequest`, up to 16 networks via weak-ptr self-recursive loader); Disconnect button; `NetworkChanged` broadcast updates taskbar icon + panel header instantly; `NetworkStatus` extended with `rx_bytes_`/`tx_bytes_` (from `netstat -ibn` link-layer counters); poll thread computes per-second delta for bandwidth label

### Media
- [x] **Audio routing / mixer** — PipeWire or OSS `/dev/dsp` mixer; `com.freebsdx.Audio` XBus service (`ListSinks/ListSources/SetDefaultSink/SetVolume/GetVolume`); per-app volume sliders in Settings; media key (`XF86Audio*`) routing from libinput
- [x] **Screenshot & screen recording** — `ScreenshotOpcode::Capture/CaptureRegion/StartRecording/StopRecording`; DRM/KMS direct readback or Screencopy portal; PNG save via `lodepng`; region selector overlay surface; keyboard shortcut (Print Screen / Shift+Print)
- [x] **Video playback** — `XVideoSurface` xkit widget backed by FFmpeg (`libavcodec`/`libavformat`) software decode → DMA-buf upload; `VideoPlayer.xapp` with transport controls; MIME handler for `video/*`

### Platform
- [x] **Lock screen** — `LockScreen.xapp` layer-shell overlay (exclusive input); PAM authentication (`pam_authenticate`); screensaver timeout configurable in Settings; lock on suspend/lid-close
- [x] **Login manager** — `xlogin` greeter (layer-shell, runs before user session); PAM login; multi-user account selector; launches user session compositor instance
- [x] **Remote desktop** — built-in RFB 3.8 VNC server on TCP port 5900; `com.freebsdx.RemoteDesktop` XBus service (`GetStatus/Enable/Disable/SetPassword/StatusChanged`); screen capture via `captureToShm()` + Raw encoding; X11 keysym → Linux keycode mapping; pointer/button/scroll injection via 16 ms render-timer drain; Settings REMOTE DESKTOP section (enable toggle, password field, live status label); `RemoteDesktopStatus`/`RemoteDesktopPasswordRequest` protocol structs

### Apps
- [x] **Web browser** — `Browser.xapp` with multi-tab UI (open/close/switch); navigation bar (back/forward/refresh, URL input with auto-scheme, Go); collapsible bookmarks sidebar via `com.freebsdx.Bookmarks` XBus service (Add/Remove/List paginated); bookmark star toggle; drag-and-drop URL acceptance; MIME handler for `text/html` + `x-scheme-handler/https`; `LaunchWithFile` broadcast for `.html` files; WPE WebKit child-surface placeholder for actual page rendering
- [x] **Image viewer** — `ImageViewer.xapp`; MIME handler for `image/*` + `image/jpeg/png/gif/webp`; pinch-to-zoom + pan via `GestureDetectorWidget`; +/−/1:1 zoom buttons; slideshow mode (4s auto-advance, background thread); collapsible EXIF/metadata sidebar (Make, Model, DateTime, Exposure, f/, ISO, dims, file size); inline JPEG APP1/SOF0 and PNG IHDR/tEXt parsers (no extra deps); directory scanner for prev/next navigation; drag-and-drop from Files; `LaunchWithFile` broadcast handler
- [x] **Calendar** — `Calendar.xapp` with month/week/day views; `com.freebsdx.Calendar` XBus service (`AddEvent/UpdateEvent/DeleteEvent/ListEvents/ImportIcs/EventReminder`); `CalendarEvent`/`CalendarEventPage`/`CalendarListRequest`/`CalendarImportRequest` protocol structs (all 256 bytes); persistence to `~/.freebsdx/calendar` (text records since 2026-12-16; `~/.freebsdx-calendar` is converted once and left) (pipe-separated, escape-safe); full RFC 5545 `.ics` importer (line unfolding, DTSTART/DTEND/SUMMARY/DESCRIPTION/LOCATION/VALARM TRIGGER parsing); 1 Hz reminder poller via timer id=5 with 2-second fire window → `BroadcastXBusMessage` → `NotificationOpcode::Post`; drag-and-drop `.ics` from Files app; `+Event` form with date/time/location/notes/reminder fields
- [x] **Calculator** — `Calculator.xapp`; recursive-descent expression parser with correct operator precedence (+,-,*,/,^,%) and unary minus; scientific functions (sin/cos/tan/asin/acos/atan/sqrt/ln/log/exp/abs/ceil/floor) with DEG/RAD toggle; constants π, e; Basic ↔ Scientific mode toggle; scrollable history sidebar (newest-first, click to recall, clear button); keyboard-driven via `TextInputWidget` (Enter=evaluate, type freely); button grid appends to expression field — both inputs work seamlessly

---

## Platform Extensions

- [x] **Power profiles** — `com.freebsdx.PowerProfile` XBus service (`GetProfile/SetProfile/ProfileChanged/ListProfiles`); 4 levels: Performance (max CPU freq, C1), Balanced (mid freq, C2), Power-Saver (min freq, C3), Emergency (min freq + dim); `dev.cpu.N.freq` + `hw.acpi.cpu.cx_lowest` sysctl per-CPU; auto-switch on AC↔battery via `PowerService::onAcChanged`; `PowerProfileState`/`PowerProfileRequest`/`PowerProfilePage` protocol structs; Settings POWER PROFILES radio group
- [x] **Multi-seat support** — `com.freebsdx.Seat` XBus service (`ListSeats/GetSeatInfo/AssignOutput/SeatChanged`); `SeatService` with `Seat` struct (id, name, has_keyboard/pointer/touch, output_id, active_surface, user); `init()` scans `/dev/input/event*` via `EVIOCGBIT` ioctl for device capability detection; seat0 initialized from current user; `SeatPage`/`SeatIdRequest`/`SeatAssignRequest` protocol structs; Settings SEATS display panel; `setActiveSurface()` hook for compositor focus tracking
- [x] **ext-idle-notify-v1** — Wayland `ext_idle_notifier_v1` global in the bridge; `get_idle_notification(timeout_msec, seat)` creates per-client `ext_idle_notification_v1` objects; `notifyActivity()` fires `resumed` events on all idled notifications; `pollIdleNotifications(now_ms)` fires `idled` when elapsed ≥ timeout; wired into bridge input dispatch and poll loop; allows screen savers, DPMS clients, and idle-aware apps to track user activity without polling
- [x] **Quick Settings panel** — Taskbar flyout (340×560) toggled by Wi-Fi/Bluetooth/Volume status buttons on right side of taskbar; three toggle pills (Wi-Fi `SwitchWidget` → `NetworkOpcode::Disconnect`, Bluetooth `SwitchWidget` → `BluetoothOpcode::SetEnabled`, DND local flag suppresses `NotificationOpcode::Post`); brightness `SliderWidget` → `BacklightOpcode::SetBrightness`; volume `SliderWidget` → `AudioOpcode::SetVolume`; network section absorbed from old quick-connect panel (status, IP, signal, bandwidth, Disconnect, Scan, scrollable SSID list); `bt_btn` text updates to 🔵/BT on `BluetoothOpcode::DeviceChanged`; `vol_btn` text updates to 🔇/🔊 from poll; all sliders initialised from live XBus state each poll cycle
- [x] **Package Repository** — Remote catalog at `https://pkg.freebsd-x.org/catalog.json`; `~/.freebsdx-catalog.json` local cache; `AppManagerCatalogOpcode` enum (`UpdateCatalog/CatalogUpdated/ListRemote/SearchRemote/InstallRemote`); five new 256-byte protocol structs (`AppManagerPageRequest`, `AppManagerRemotePage`, `AppManagerSearchRequest`, `AppManagerCatalogState`, `AppManagerRemoteInstallRequest`); `AppManagerService` extended with `jsonObjectArray` parser, `loadCatalogFromDisk`, `buildRemotePage`, `updateCatalog` (FreeBSD `fetch`/`curl` fallback + broadcast `CatalogUpdated`), `listRemote`, `searchRemote`, `installRemote` (async thread: download → broadcast progress → reuse install path); `xpkg` CLI gains `update` (fetch catalog), `remote-list` (tabular output), `remote-search <query>` (filter by name/description/id), `install-remote <id>` (download to `/tmp` + install); `AppManager.xapp` gains DISCOVER card with search input, paginated catalog list, per-package Install button, "Refresh Catalog" button, and `CatalogUpdated` broadcast handler
- [x] **Spotlight-style search** — Replaced simple app-filter with full multi-category overlay (660×520, `SearchToggle` shortcut); five collapsible sections: **APPS** (instant substring filter, top 5 matches), **FILES** (detached background thread, `std::filesystem::recursive_directory_iterator` of `$HOME` depth≤5, 300ms deadline, up to 6 results, flushed to UI each poll cycle), **SETTINGS** (50-entry `kSettingsKeywords[]` table matching query → panel label → launches Settings.xapp), **CALCULATOR** (`quickMathEval()` parses `a op b` via `strtod`, shows inline `= result`, opens Calculator.xapp), **WEB** (DuckDuckGo URL-encoded link, opens Browser.xapp); `make_result_row` factory builds icon+label+subtitle rows; file results open via `MimeOpcode::QueryHandler` → `launchApp(exec, path)`; section headers auto-show/hide based on match count; `current_query` shared_ptr read at web-button click time
- [x] **Webcam / Camera** — `com.freebsdx.Camera` XBus service (`ListDevices/Open/Close/CaptureStill/StartRecording/StopRecording`); `CameraService` scans `/dev/video0–7` via `VIDIOC_QUERYCAP` ioctl; still capture via `ffmpeg -f v4l2 -vframes 1 ~/Pictures/camera_TIMESTAMP.jpg`; recording via forked `ffmpeg -f v4l2 -c:v libx264` with SIGTERM stop → `~/Videos/camera_TIMESTAMP.mp4`; `Camera.xapp` with live preview via `XVideoSurface::open("/dev/video0")` (FFmpeg V4L2 input on FreeBSD/webcamd), device selector (◀/▶ with device name + resolution), 📷 capture button, ⏺/⏹ record toggle, 5-thumbnail recent-captures gallery; sandboxed apps denied camera access; `CameraDevice/DevicePage/OpenRequest/State/StillRequest/StillResult/RecordRequest/RecordResult` protocol structs (all 256 bytes)
- [x] **Virtual Keyboard** — On-screen QWERTY keyboard panel in xshell; `⌨` taskbar toggle; bottom-anchored `vkb_anchor` FlexColumn wrapper; `rebuild_vkb` shared_ptr<function> rebuilds 5 key rows on Shift/Caps/Sym state change: numbers row (with shifted symbols), QWERTY row, ASDF row + Caps Lock + Enter, ZXCV row + Shift, bottom row (Sym toggle + Space bar + hide); each key dispatches `VirtualKeyboardOpcode::InjectKey` → `VirtualKeyboardService::queueKey()` in dispatcher → `drainInjectedKeys()` drain in main event loop → `KeyPress` `InputMessage` forwarded to `g_surface_clients[focused_surface]`; `VirtualKeyInput` struct (keycode_ + modifiers_ bitmask) in protocol.h; Caps=green highlight, Shift=blue highlight, Sym=amber highlight
- [x] **Notification Center** — Persistent notification history in action_center panel (320×1080, `DashboardToggle` to show/hide); `NotifEntry` struct (id, title, message, time_str, card, dismissed); dynamic `notif_list_col` FlexColumn + `ScrollViewWidget` replacing old 5-slot pre-allocated cards; `make_notif_card` lambda stamps HH:MM arrival time, builds card with header row (title + timestamp + ✕ dismiss button) + message body + divider; dismiss button marks entry dismissed, hides card, updates empty-state label, sends `NotificationOpcode::Dismiss` to XBus; "Clear All" button calls `clearChildren()` + resets history vector; history capped at 50 entries (oldest evicted); DND (`g_dnd`) gate on `NotificationOpcode::Post` suppresses new cards when enabled
- [x] **File Chooser Portal** — `com.freebsdx.FileChooser` XBus service (`OpenFile/OpenFiles/SaveFile/Show/Respond/Response`); `FileChooserService` queues pending requests with `weak_ptr<IpcSocket>` owner tracking, assigns monotonic `request_id_`, broadcasts `Show` to xshell with full `FileChooserRequest` payload; xshell `fc_overlay` panel (600×520): back-navigation, `std::filesystem::directory_iterator` listing (dirs first, hidden skipped, MIME-category filter for `image/*` / `video/*` / `audio/*` / `text/*`), `ScrollViewWidget` + `FlexColumn` file rows, selected-path label, `TextInputWidget` filename field (save mode only), OK/Cancel buttons; OK sends `Respond` → service broadcasts `Response` to all clients; `XFileDialog` header-only SDK class (`openFile/openFiles/saveFile` + `handleBroadcast`) with callback map keyed on `request_id_` re-registered from ack; sandboxed apps call `XFileDialog::openFile()` without filesystem access
- [x] **Task Manager** — `TaskManager.xapp` (860×600) reads process list via `sysctl(CTL_KERN, KERN_PROC, KERN_PROC_ALL)` → `kinfo_proc` structs; per-process: PID, name, user (`getpwuid`), CPU% (`ki_pctcpu / FSCALE * 100`), RSS MB (`ki_rssize * pagesize`), state (`SRUN/SSLEEP/SSTOP/SWAIT/SLOCK`); system overview from `com.freebsdx.System / GetStats` (CPU%, used/total MB, uptime); three stat cards with proportional fill bars; sortable by CPU% or RSS; name substring filter; click-to-select row highlighting; Kill button sends `SIGTERM` to selected PID (guards against PID ≤ 1 and own PID); auto-refresh every 2 seconds via background thread; zombies filtered from list
- [x] **Archive Manager** — `com.freebsdx.Archive` XBus service using `libarchive` (FreeBSD base); auto-detects format+compression on read; write format inferred from extension (`.zip`→ZIP, `.tar.bz2`→bzip2, `.tar.xz`→xz, default→tar+gzip); `List` opcode caches in-memory entry vector and serves paged `ArchiveListPage` (one `ArchiveEntry` per page, 220B path + sizes + is_dir flag); `Extract` runs on background thread via `archive_write_disk` with `ARCHIVE_EXTRACT_SECURE_NODOTDOT|SECURE_SYMLINKS`; `Create` walks source tree via `archive_read_disk_open`+`archive_read_disk_descend`+`archive_write_data` read-loop; both broadcast `OperationDone` on completion; `ArchiveEntry`(240B)+`ArchiveListPage/ListRequest/ExtractRequest/CreateRequest/StatusResponse` (all 256B) added to protocol.h; `Archive.xapp` (750×520): top info bar (🗜 icon, archive name, file count + total size), toolbar (Extract Here, Extract To…, New Archive…, Open…), scrollable entry list (📁/📄 icons, path, human-readable size, column header), status bar; drag-and-drop `.zip`/`.tar.gz`/etc. auto-opens; Extract To… and New Archive… use FileChooser portal; `libarchive` added to meson.build freebsdx deps; MIME handler: `application/zip application/x-tar application/x-gzip application/x-bzip2 application/x-xz`
- [x] **PDF Viewer** — `PDFViewer.xapp` (860×640) uses `poppler-cpp` for rendering; PDF loaded via `poppler::document::load_from_file` before `cap_enter()` so Capsicum-sandboxed rendering works without file I/O; page rendered via `poppler::page_renderer::render_page(dpi, dpi)` → `poppler::image` (ARGB32); BGRA→RGBA channel-swap for xrender upload; displayed via the new `ImageWidget(pixels, w, h)` pixel-data constructor; top toolbar: file name, ◀/▶ page navigation + "X / N" label, zoom strip (−/50/75/100/125/150/200%/+), search bar + ▲/▼ prev/next match + "X / N matches" label; zoom drives DPI: `96 * zoom`; text search uses `poppler::page::search(query, rect, search_from_top, case_insensitive)` scanning all pages and collecting matching page indices; `ImageWidget` extended with pixel-data constructor (`vector<uint8_t>`, w, h) and `ImageElement` updated to take the pixel-data path over `ImageDecoder::decode`; `poppler-cpp` added to meson.build deps; MIME handler: `application/pdf`; opens via `--open <path>` CLI arg or bare positional argument
- [x] **Notes** — `com.freebsdx.Notes` XBus service (`Add/Update/Delete/Get/List/Search/Pin/Unpin/NoteChanged` opcodes); pipe-escaped persistence to `~/.freebsdx/notes/` (text records since 2026-12-16; `~/.freebsdx-notes` is converted once and left) (7-field format: id, created, modified, pinned, color, title, body); sorted view (pinned first, then modified descending); case-insensitive substring search across title+body; `NoteEntry` (240B) + `NotesListPage/NotesIdRequest/NotesPageRequest/NotesSearchRequest/NotesStatusResponse` protocol structs (all 256B); `NoteChanged` broadcast after every write; `Notes.xapp` (780×560) split-view: left panel = search bar + note list (color indicator dot, title, body preview, 📌 badge) + "+ New Note" button; right panel = editor with color-picker header (5 labels: Default/Yellow/Green/Blue/Pink), pin toggle, title field, accent bar, scrollable body field (164-char limit), Save/Delete buttons; editor state persisted via `ed_*` shared_ptrs; `NoteChanged` broadcast reloads list live across instances
- [x] **Clipboard History** — `com.freebsdx.ClipboardHistory` XBus service (`GetPage/Clear/Pin/Unpin/HistoryChanged` opcodes); 30-entry ring buffer with pinned-item eviction exemption; persists to `~/.freebsdx-clipboard-history` (pipe-escaped, `# FreeBSD-X Clipboard History v1` header); `ClipboardHistoryService::record()` hooked into `ClipboardService::ProcessMessage` on every Set; deduplication (same text at front skipped); `ClipHistoryEntry` (208 bytes) + `ClipHistoryPage/ClipHistoryPageRequest/ClipHistoryIdRequest/ClipHistoryStatusResponse` protocol structs (all 256 bytes); `ClipboardHistoryToggle` `InputEventType` (value 37) intercepted by compositor on Super+V → broadcast to xshell; xshell `ch_overlay` panel (400×520): scrollable list of text previews (60-char truncation, ↵ for newlines), click-to-repaste (SetClipboard + dismiss), "Clear" header button, live sync on `HistoryChanged` broadcast
- [x] **Contacts / Address Book** — `com.freebsdx.Contacts` XBus service (`Add/Update/Delete/Get/List/Search/ImportVCard/ContactChanged` opcodes); persistence to `~/.freebsdx/contacts` (text records since 2026-12-16; `~/.freebsdx-contacts` is converted once and left) (pipe-separated, escape-safe, `# FreeBSD-X Contacts v1` header); RFC 6350 vCard importer (`FN/N/EMAIL/TEL/ORG/NOTE` fields, CRLF+LF, BEGIN/END VCARD blocks); case-insensitive substring search across name/email/org/phone; `ContactEntry` (240 bytes) + `ContactsListPage/ContactsIdRequest/ContactsPageRequest/ContactsSearchRequest/ContactsImportRequest/ContactsStatusResponse` protocol structs (all 256 bytes); `ContactChanged` broadcast on every write; `Contacts.xapp` (820×600) split-view: left panel = search bar + alphabetical scrollable list + "+ Add Contact"; right panel = detail view (full name, email, phone, org, notes + Edit/Delete) or add/edit form (labeled `TextInputWidget` fields + Save/Cancel); drag-and-drop `.vcf` from Files app triggers `ImportVCard`; `--open <path>` CLI handler for MIME association
- [x] **Keychain / Secret Service** — `com.freebsdx.Keychain` XBus service (`Unlock/Lock/Store/Retrieve/Delete/List/Changed` opcodes); AES-256-CBC encrypted credential store backed by `~/.freebsdx-keychain`; PBKDF2-HMAC-SHA256 (100k iterations) derives 256-bit session key from master password; per-entry random IV via `RAND_bytes`; file format: `SALT:<hex>` header + tab-delimited `service/account/iv/ciphertext` rows; session key zeroed on Lock; `KeychainUnlockRequest/KeychainStoreRequest/KeychainLookupRequest/KeychainItemResponse/KeychainStatusResponse/KeychainListPage/KeychainEntry/KeychainPageRequest` protocol structs (all 256 bytes); `Changed` broadcast after every Store/Delete; sandboxed apps retrieve credentials via portal without filesystem access; `XKeychain` header-only SDK class (`unlock/lock/store/retrieve/remove/list/handleBroadcast`) with async callbacks; `libcrypto` (OpenSSL, FreeBSD base) added to meson.build deps
- [x] **System Tray** — `com.freebsdx.Tray` XBus service (`Register/Unregister/Update/ListEntries/QueryEntry/Click/TrayChanged/TrayEntryChanged`); `TrayService` with `Entry { TrayEntry data; weak_ptr<IpcSocket> owner; }` entries, `registerIcon()` assigns monotonic ids + broadcasts `TrayChanged`, `dispatchClick(id)` routes directly to owner socket; `TrayEntry` (240B) embedded in `TrayEntryPage` (256B = 16B header + 240B); dynamic `tray_row` FlexRow in xshell taskbar rebuilt via paged `shared_ptr<function<void(uint32_t)>>` loader on `TrayChanged` broadcast; `XTrayIcon` header-only RAII class in xkit SDK (`sdk/xkit/include/xkit/tray_icon.h`) — constructor registers, destructor unregisters, `handleBroadcast()` routes Click events; sandboxed apps denied `Register` and `Click` opcodes
- [x] **Color Picker** — `ColorPickerToggle` `InputEventType` (value 38) intercepted by compositor on Super+P → broadcast to xshell; xshell `cp_overlay` panel (320×400): HSV sliders (H 0–360°, S 0–100%, V 0–100%), live color swatch with hex label + RGB label, "Copy Hex" and "Copy RGB" buttons write to `com.freebsdx.Clipboard`, 8-color recent swatches (deduped, newest-first, click to restore); `hsv_to_rgb` conversion inline; `SliderWidget` callbacks use `shared_ptr<function<void()>>` forward-declare pattern for safe initialization order; `ColorPicker.xapp` (320×420) standalone version with same HSV UI, recent row click converts RGB→HSV and updates slider values
- [x] **Weather** — `com.freebsdx.Weather` XBus service fetches from `wttr.in/?format=j1` (free, no API key) via `fetch`/`curl` every 30 minutes; `sanitizeCity()` strips shell-injection characters; `conditionIcon()` maps description keywords to emoji (☀/⛅/☁/🌦/🌧/⛈/❄/🌨/🌫); `jsonStr`/`jsonInt`/`jsonStrN` minimal field extractors for flat+nested JSON; persists city to `~/.freebsdx-weather`; `SetLocation` triggers immediate re-fetch in detached thread; `WeatherOpcode::GetCurrent/GetForecast/SetLocation/WeatherChanged`; `WeatherCondition`(256B: city[48]/condition[48]/icon[8]/wind_dir[8]/temp_c/temp_f/feels_c/humidity/wind_kph/uv_index), `WeatherForecastDay`(240B: date[16]/condition[48]/icon[8]/max_c/min_c/max_f/min_f), `WeatherForecastPage`(256B), `WeatherSetLocationRequest`(256B), `WeatherStatusResponse`(256B) structs; xshell taskbar `weather_btn` shows "⛅ 22°" updated on `WeatherChanged` broadcast, initial `GetCurrent` fetch on startup, click launches `Weather.xapp`; `Weather.xapp` (400×520): location search bar, large temperature + condition icon card with temperature-mapped background (hot=orange-brown/warm=blue/cool=teal/cold=deep-blue), 4-cell details grid (Humidity/Wind/Feels Like/UV Index), 3-day forecast row (weekday/icon/max/min per cell); `WeatherChanged` broadcast refreshes all widgets live
- [x] **Music Player** — `com.freebsdx.MediaPlayer` XBus service (compositor-side relay+store): `ReportState` from active player stored + rebroadcast as `StateChanged`; Play/Pause/Stop/Next/Prev/Seek/SetVolume opcodes relayed to all clients; `MediaPlay/Stop/Next/Prev` `InputEventType` values (39–42) for XF86AudioPlay(164)/Stop(166)/Next(163)/Prev(165) keys in `input_manager.cc`; `broadcastMediaKey(key)` called from main event loop on those key types; `MediaPlayerState`(256B)/`MediaPlayerSeekRequest`/`MediaPlayerVolumeRequest`/`MediaPlayerKeyRequest` protocol structs; `/dev/dsp` opened before `cap_enter()` (pre-Capsicum); FFmpeg decode loop (AVFormatContext → audio stream → AVCodecContext → SwrContext→stereo S16LE 44100 Hz) in background thread writing PCM via OSS ioctls (`SNDCTL_DSP_SETFMT/CHANNELS/SPEED`); per-second `ReportState` ticks from playback thread; separate 500ms timer thread drives UI position updates + auto-advance; seek via `av_seek_frame` + `avcodec_flush_buffers`; `extractMeta()` reads ID3v2/Vorbis `title/artist/album` via `AVDictionary`; `MusicPlayer.xapp` (800×520): left sidebar (220px, playlist with track number + title + artist + duration, queue summary), right panel (160×160 art placeholder, title/artist/album, seek slider, time label, |◀ ◀◀ ⏸/▶ ▶▶ ▶| transport, volume slider); drag-and-drop `text/uri-list` enqueues files; `--open`/positional CLI args load playlist; `MediaKey` broadcast handler for media keys; MIME handler: `audio/mpeg audio/flac audio/ogg audio/mp4 audio/wav`
- [x] **Music and Video Player for every day** (2026-12-16) — `com.freebsdx.MediaFolder`: the user chooses one folder for each of these two apps, which then read it, and only read it, through a descriptor limited by Capsicum; taken back in Settings. Music Player: library by song, album and artist from the files' tags (index, playlists and queue in `~/.freebsdx-music`), gapless `Player` thread, shuffle, repeat, covers. Video Player on xkit's `VideoDecoder`: full screen (`XApplication::setFullscreen`), SRT/WebVTT/ASS/SMI subtitles, sound tracks, speed at its own pitch, next video, resume. Tests: `media folder`, `music`, `video subtitles`, e2e `players`
- [x] **Font Manager** — `com.freebsdx.FontManager` XBus service: `ListFonts` enumerates all installed fonts via `fc-list --format '%{family[0]}|%{style[0]}|%{file}\n'` (sorted, deduplicated); `InstallFont` copies `.ttf`/`.otf` to `~/.fonts/` + runs `fc-cache -f ~/.fonts`; `RemoveFont` unlinks user font + `fc-cache` (system fonts in `/usr/local/share/fonts` are read-only); all three operations validate paths (alphanumeric+`/._-`, `isValidFontPath()`); install/remove run async in detached threads, re-enumerate cache, and broadcast `FontsChanged`; sandboxed apps denied install/remove; `FontInfo`(240B: family[48]/style[32]/path[128]/format[8]/is_user_installed) + `FontListPage/FontPageRequest/FontInstallRequest/FontRemoveRequest/FontStatusResponse` structs; `init()` pre-warms the font cache on a background thread; `FontManager.xapp` (860×580): title bar with search input + "Install Font" button (FileChooser portal); left panel (280px) = scrollable font list (family name + style row, user-installed fonts highlighted in green, click-to-select with blue selection highlight); right panel = sample text `TextInputWidget` (editable, default "The quick brown fox…"), size selector (12/16/24/32/48/64pt buttons), weight strip (Light/Regular/SemiBold/Bold/Black), live preview `TextWidget` with `setFontFamily()`/`setFontSize()`/`setFontWeight()`, font-info block (family/style/path/format/user or system badge); footer: status label + Remove button (enabled only for user-installed fonts); `FontsChanged` broadcast triggers full list reload and selection reset; `xkit/widget.h` extended: `TextWidget::setFontFamily/setFontWeight/setFontStyle/setFontSize/setColor(4-arg)/getText()`; `ButtonWidget` string convenience constructor + `setText/setFontSize/setColor/getContent/onClick`; `FlexRow`/`FlexColumn` gain `addChild/clearChildren/childCount/childAt`; `TextInputWidget::getText()`
- [x] **Disk Manager** — `com.freebsdx.Disk` XBus service: `ListDisks` enumerates block devices via `geom disk list` (name/model/serial/size/removable flag); `ListPartitions(disk)` parses `gpart show -p` full provider names cross-referenced with `mount` output for mount-point/usage; `ListZpools` parses `zpool list -H`; `Mount`/`Unmount`/`Format`/`Eject` run in detached background threads and broadcast `DiskChanged` on completion; shell-injection prevention via `isValidDevice()` (alphanumeric+dot, letter-start, ≤32 chars) and `isValidPath()` (`/`-rooted, alphanumeric+`/._-`, ≤128 chars); Format supports UFS (`newfs [-L label]`) and FAT32 (`newfs_msdos -F 32 [-L label]`); Eject uses `camcontrol eject`; sandboxed apps denied Format and Eject; `DiskInfo`/`PartitionInfo`/`ZpoolInfo` structs (240B each) + `DiskListPage`/`PartitionListPage`/`ZpoolListPage` paged responses; `DiskMountRequest`/`DiskFormatRequest`/`DiskNameRequest`/`DiskStatusResponse` operation structs; `DiskManager.xapp` (880×560): left panel (250px) — scrollable disk list (name/size/model, ⏏ badge for removable, selection highlight) + ZFS pools section (name/size/ONLINE=green/degraded=amber); right panel — partition table (DEVICE/FS/SIZE/USED%/MOUNT POINT/LABEL columns, paged load, click-to-select); footer with normal mode (status label + Mount/Unmount/Format/Eject buttons) and inline mount/format modes (footer children replaced — mount-point TextInput or UFS/FAT32 toggle + label input + Confirm/Cancel); `DiskChanged` broadcast triggers full refresh

---

## Ongoing

### Polish & Hardening
- [x] **Service edge-case audit** — wrapped all 10 detached thread bodies across disk_service, font_manager_service, weather_service, archive_service, network_service, vpn_service, bluetooth_service, app_manager_service, remote_desktop_service, and xbus_dispatcher in `try-catch`; added error response in `FontManagerService` default opcode case; all protocol structs already had `static_assert(sizeof(T)==256)` coverage
- [x] **xkit widget robustness** — `FlexRow`/`FlexColumn::clearChildren` now swaps to a temp first so `children_` is empty before any child destructor runs (re-entrancy guard); `SliderWidget` constructor clamps initial value into `[min, max]` and guards against inverted range in `setValue()`; `RenderScrollView::performLayout` clamps `scroll_y_` to `max(0, content_height - viewport_height)` after each layout so short content cannot scroll into empty space; `ButtonWidget` `dynamic_cast` guards were already in place
- [x] **Input sanitisation sweep** — audited all 20 `popen()`/`system()` call sites; added `xserver/shell_util.h` with `shellQuote()` (POSIX single-quote escaping), `isValidMacAddress()`, `isValidInterfaceName()`, `isValidZfsName()`, `isValidPrinterName()`; fixed 6 unsafe sites: NetworkService SSID+passphrase now use `shellQuote()`; BluetoothService Connect/Disconnect/Pair/Forget validate MAC before building command; VpnService `wg-quick` paths validate interface names (both IPC-supplied and filesystem-derived); PortalService ZFS rollback/snapshot validate dataset+snapname; PrintService `lpstat` validates printer name
- [x] **Compositor stability** — audited `g_surface_clients` (single-threaded kqueue loop — no races possible); added `XASSERT` macro to `logger.h` (logs ERROR + aborts for programmer-invariant violations); added VK_SUCCESS checks on all 10 Vulkan calls in `createTarget()` loop (was silent) with `destroyOutputTarget` cleanup on failure; fixed unchecked `vkAllocateMemory` for staging buffer in `createSolidColorImage()`; added `kMaxSurfaces=64` cap in `main.cc` — SubsurfaceCreated/LayerSurfaceCreated silently drop, SurfaceCreated sends zero-dims SurfaceReady to unblock client; added orphan guards in FrameReady and SolidColor handlers to discard frames for unregistered surfaces

### New Features
- [x] **Screen Saver** — `com.freebsdx.ScreenSaver` XBus service (`GetState/SetConfig/GetConfig/Inhibit/Uninhibit/Register/StateChanged`); `ScreenSaverState`/`ScreenSaverConfig` protocol structs (256B each) in protocol.h; `ScreenSaverService` compositor-side: 5-min default idle timeout, forks `ScreenSaver.xapp` with mode as `argv[1]`; `resetIdleTimer()` called alongside `LockService::resetIdleTimer()` in main.cc on all input paths (RDP injected + kqueue events); `pollIdle()` added to 10s timer (fires before LockService so saver activates first); on deactivation hands off to `LockService::lock()` if lock timeout also expired; `Inhibit`/`Uninhibit` opcode pair with atomic counter — sandboxed apps OK; `ScreenSaver.xapp` runs `is_shell=true` (fullscreen overlay): blank=solid black, clock=80pt green clock+date updated by 1Hz background thread, matrix=40×22 TextWidget grid animated by 12fps background thread with decay-brightness trails; VideoPlayer calls `ssInhibit()` on play/open and `ssUninhibit()` on pause/stop/end-of-stream; Settings SCREEN SAVER section: enable switch (sets timeout 0/5min), five-option timeout radio (1m/2m/5m/10m/30m), three-option mode radio (Blank/Clock/Matrix Rain); `GetConfig` on connect initialises all three controls from live service state
- [x] **Email Client** — `Mail.xapp`, rewritten 2026-12-16: its own IMAP client (`imap.cc`: folders, literals, search, MOVE, APPEND) over curl's encrypted connection, which the compositor opens; messages read by `mime.cc` (formatted mail as text with links, older encodings; nothing remote is loaded); attachments saved or opened; reply all, read/unread, move, Trash; older messages on scrolling; drafts kept while typing; a copy in Sent; address suggestions; new mail every 5 minutes while open
- [x] **Maps** — `Maps.xapp`: OpenStreetMap tiles, pan, zoom by the wheel, a pinch or the keys, search, places kept, measuring, My Location (GPS, or by the internet address)
- [x] **Terminal Multiplexer** — in `Terminal.xapp`: tabs with names, panes side by side or one above the other; sessions belong to the desktop, so they outlive the window and are there when it's opened again (not a restart of the desktop)
- [x] **Package Signing** — minisign or GPG signatures on `.xpkg`: `xpkg sign`, `verify`, `trust`; App Manager shows the trusted keys and the rule, and the install refuses what isn't signed when the rule asks for that

### Build System & CI
- [ ] **Meson subproject cleanup** — convert each `path=` repo into a proper `meson.build`-declared subproject with `dependency()` wrappers; eliminate duplicate include paths; add `meson test` target stubs for each subproject
- [x] **CI pipeline** (`ci/build-test.sh`: debugoptimized build and tests, and a nightly sanitizer run; the GitHub Actions workflows are turned off since 2026-12-19, and the script runs the same on a developer machine) — GitHub Actions workflow: FreeBSD 15 runner via cross-compile or `vmactions/freebsd-vm`; build matrix (debug/release); `meson compile` + `meson test`; artifact upload of `.xpkg` bundles per app
- [x] **Release packaging** (packs each app with the program just built; signing is optional, tagging isn't automatic) — `packaging/release.sh` that runs `xpkg pack` for every app, signs bundles, generates `catalog.json` for the package repository, and tags the manifest repo

### Performance
- [x] **Compositor profiling** — GPU time of each frame by timestamp queries (`gpu_profiler.h`); in the session's log with `FBX_LOG_FRAMES=1`
- [x] **XBus latency reduction** — measured 2026-12-26, nothing to gain: a call and its answer take 16 µs (99%: 27 µs) where a bare socket takes 9, and a message is of a fixed size, never allocated
- [x] **Vulkan pipeline optimisations** — the pipeline cache is kept on disk, descriptor sets come from a pool filled at the start and are written once for each surface, samplers are part of the layout
