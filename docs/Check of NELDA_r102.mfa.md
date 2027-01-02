# Check of NELDA\_r102.mfa

Dec 26, 2026

The events in r102 match the recovered 1997 project in all 50 frames, apart from two changes. One button event moved in frame 1, and the frame 46 spelling is fixed. The music is not complete: two of the three tracks named “correct” are missing from the file, and 18 cues point at them.

The .mfa was only read, never changed, and nothing was run in Fusion.

## Fix first: the right-answer music

The original has three different tracks that are all named “correct”. r102 holds only the first, correct\_a. The data for correct\_b and correct\_c is not in the file, but the events still ask for them.

| Track | In r102 | Cues that use it |
| --- | --- | --- |
| correct\_a | Yes | Frame 17 line 25 |
| correct\_b | No | Frame 17 line 22 |
| correct\_c | No | Frame 8 lines 21, 42. Frame 11 lines 17, 33. Frame 14 lines 15, 25. Frame 20 lines 15, 22. Frame 23 lines 17, 28. Frame 26 lines 15, 25. Frame 29 lines 15, 18. Frame 35 lines 16, 26. Frame 49 line 21 |

The likely cause is that Fusion kept one track per name. That is a guess, and so is the effect: those cues may be silent, or may play correct\_a instead.

**Test it:** close Fusion, open r102 again, use Run Application, enter the password BrainQ and press C. Then try KidneyQ and press A.

**If it is wrong:** `correct_b.mid` and `correct_c.mid` are in the project folder `mfa-check`, renamed so the names no longer clash. On each line above, edit the music action and choose the file from disk. The planned move to recordings would also fix it, because each recording has its own name.

correct\_a and correct\_c are the same tune on different instruments: Tinkle Bell and Kalimba. correct\_b is a different, shorter tune.

title3 and tube2 are also missing from r102. No event uses them, so nothing in the game changes. Both are still in `Nelda_recovered.zip`.

## The fixes in the brief

| Fix | In r102? | How sure |
| --- | --- | --- |
| Frame 46 line 3 spells NeldNock.ini | Yes | Read from the file |
| Start Fugnatz font | Yes. MS Serif, the same size as the other buttons on that screen | Read from the file |
| Help file is Neldnock.html | Yes. It is stored with its full path, in the same folder as the .mfa | Read from the file |
| INI objects save in AppData | Probably. All 44 INI objects carry the same single option | Inferred. I could not confirm which option that value stands for |
| Optimize image size in RAM is off | Unknown | Could not be read. Look at it in the application’s properties |

## Other differences from the recovered project

- **Frame 1, Start Fugnatz:** its event moved from line 8 to line 33, the last line. It still opens frame 3. Old lines 9 to 33 are now 8 to 32.
- **Frame 1, Start Fugnatz button:** it also holds a second text, “Start”, which the other buttons lack. It may show as a tooltip.
- **Frame 1, Open URLs object:** this was added off screen, and no event uses it. It is [listed as Windows only](https://encyclofusion.github.io/extensions/internet), so delete it before building for other systems.
- **Frame 15, INI object:** it moved by 3 pixels, off screen. This is harmless.
- **Install settings:** the installer’s file list still names Neldnock.hlp as well as Neldnock.html. This matters only if you build an installer.

## Line numbers and music cues

All 139 cues are still there, with the same tracks and loops. 137 are on the line that Music cues.csv gives. The other two are in frame 1:

| Cue | Music cues.csv | r102 |
| --- | --- | --- |
| 1int1 | Line 12 | Line 11 |
| 1wrong (Hooligab) | Line 13 | Line 12 |

To keep every document right without edits, drag the frame 1 event from line 33 back up to line 8 in the Event Editor. Otherwise, use the corrections below.

## Corrections to the other documents

None of these have been made.

| Document | Where | Correction for r102 |
| --- | --- | --- |
| Music cues.csv | Frame 1 | 12 becomes 11, 13 becomes 12 |
| Music steps | Per-frame list, frame 1 | 12 becomes 11, 13† becomes 12† |
| Playtest, Checks | Row 6 | Line 12 becomes 11 |
| Playtest, Checks | Row 7 | Line 13 becomes 12 |
| Playtest, Checks | Row 14 | Lines 24, 25, 30 to 33 become 23, 24, 29 to 32 |
| Playtest, Checks | Row 15 | Lines 26 to 29 become 25 to 28 |
| Playtest, Checks | Row 17 | Line 12 becomes 11 |
| Playtest, Odd things | Row 19 | Line 12 becomes 11 |
| Playtest, Odd things | Row 20 | Lines 27 to 29 become 26 to 28 |
| Help frame plan | Warning about “max” then “q” in frame 50 | Remove it. Frame 50 has five events and none of them is a paging key |
| Help frame plan | Guess that frame 3 has nothing to lose | Now supported. It has no INI object, and its 29 events save nothing |

The frame 1 corrections are not needed if you move the event back. The oddities in the playtest list all still apply, because those events are unchanged. The trial lines for frames 7 and 8 are correct.

## What was and was not checked

**Read and compared with the 1997 project:** every condition and action in all 50 frames, frame names, sizes and passwords, the objects used in events and where they sit, all 32 sounds, the music tracks and the menu wording.

**Not compared:** each object’s own settings, such as movement, animation and starting values, the pictures one by one, and the backdrops.

**Could not be read reliably:** Multi-samples, Play sound over frames, Optimize image size in RAM and each frame’s Include global events option. The music steps already ask you to check three of these.

r102 appears to have no global events, global values or global strings, so the music and help plans start from an empty list.
