# Nelda Nockbladder restoration: project brief

Last updated 26 December 2026. This collects everything worked out in the original chat. Items marked **(open)** are not settled.

## What this is

*Nelda Nockbladder's Anatomy Lesson* is a 1997 Windows shareware game by Scott Miller, made in Corel Click & Create (16-bit). It no longer runs on modern Windows without an emulator or virtual machine. The aim is to rebuild it in Clickteam Fusion 2.5 Developer (with the 2.5+ add-on), keep the original as it was, and add optional extras.


## Goals

1. Finish testing the whole game and every function.
2. Keep the original interactive help working. The local HTML version works on Windows. An in-game help frame would be needed for phones.
3. Record the soundtrack through the Microsoft GS synth, and perhaps Sound Canvas and MT-32, with a soundtrack switcher and the two unused tracks.
4. Build the game as is, then test on Windows 11, Mac, Linux, Android and iOS.
5. Add extras without changing the original vision: 2x/3x window size with the shape locked, controller support, possibly a CRT filter.

Because it should run on several systems, avoid Windows-only file paths and launching .exe files.

## Where things stand

**Working**
- The project was recovered from the 1997 files and builds and plays in Fusion.
- Save and restore, after setting every INI object to save in AppData.
- "Start Fugnatz" button. Its font had imported at a huge size.
- Help: the Help file property is set to `Neldnock.html`, a single local file kept beside both the .mfa and the .exe.
- Frame 46, line 3 now spells the save file `NeldNock.ini`, like everywhere else. The old spelling would have failed on case-sensitive systems such as Linux and Android.
- Built-game colors, after turning off "Optimize image size in RAM".

**Next or unanswered (open)**
- Play the full game, including quizzes, high scores and edit boxes, at normal and enlarged sizes.
- Capture a full playthrough of the rebuilt game to compare with the original.
- Swap the newest `Neldnock.html` (26 December) in for the older copy.
- Listen to the clips in `files/hid2_test.zip` and choose the hid2 sound.
- Convert the 139 music cues and record the tracks.
- Move the game and HTML help to another folder and check that help still opens.
- Button labels do not grow when the window is enlarged, because they are Windows controls. Blank button pictures are in `files/Nelda_blank_buttons.zip` as a replacement. Not tested yet; try "Hooligab" first.

## The game's structure

50 frames, 633 x 435, 256 colors, 2,405 objects, 30 MIDI tracks and 32 sounds. 13 blank comment rows were lost in recovery, so line numbers here match the recovered project, not necessarily the 1997 original. Nearly all game state passes through `NeldNock.ini` (44 of 50 frames have an INI object).

### Frames and their music

"wrong" cues are left out. The digit in front of each cue is the number of plays; 0 means loop forever.

| Frame | Name | Music cues |
|---|---|---|
| 1 | The Very First Boodge | 1int1 |
| 2 | Nelda Nockbladder Setup | 0samb |
| 3 | Nelda Nockbladder | 0snack2 |
| 4 | A Wrinkle... | 0so |
| 5 | Introductions Garnossity | 0nelda6 |
| 6 | Fleeboo 97 | 1hid2 |
| 7 | Behold the Brain! | 0multi |
| 8 | Brain Quiz | 0ticky3, 0correct_c |
| 9 | Face of Dog Undefined | 1int1 |
| 10 | Lubbo-Dubbo | 0tango |
| 11 | Heart Quiz | 0ticky3, 0correct_c |
| 12 | A Skull Unit is Next | 1hideos |
| 13 | Our Friend, the Skull | 0m33 |
| 14 | Skull Quiz | 0ticky3, 0correct_c |
| 15 | Igwallader Squeebank | 1wrinkle |
| 16 | Kidney Stew is Fine | 0ribs1 |
| 17 | Kidney Quiz | 0correct_b, 0correct_a, 0ticky3 |
| 18 | Meely Spudworg | 1int1 |
| 19 | Wall of Pelvis | 0pelvis |
| 20 | Pelvis Quiznossity | 0ticky3, 0correct_c |
| 21 | Spudwallader Geezlebork Jr. | 1samb |
| 22 | Everybody's Tube | 0tube1 |
| 23 | Tube Understanding | 0ticky3, 0correct_c |
| 24 | Living Weeboo | 1wrinkle |
| 25 | Ribs and their Parasites | 0droom |
| 26 | Ribs greezork comparison | 0ticky3, 0correct_c |
| 27 | 14 or 15 Spuggs | 1m34 |
| 28 | Living in a Liver | 0liver |
| 29 | Query:  Liver Plus? | 0ticky3, 0correct_c |
| 30 | Acres of Cardboard | 5hid2 |
| 31 | Epidermagumbo | 0skin |
| 32 | Spider falls/Pumpkin goop | 0ticky3 |
| 33 | Look Twice and Kick it | 1dweeb |
| 34 | Eyeball Squeeze-it | 0eyeball |
| 35 | Eyeball Quiz-it | 0ticky3, 0correct_c |
| 36 | Almost there... | 1wrinkle |
| 37 | Snack Bar | 0snack2 |
| 38 | Mystery Gland | 0honk |
| 39 | High Scores Flooble | 0samb |
| 40 | Skipper | 1droom |
| 41 | Game Over | 1kidneys |
| 42 | 50% Polka | 0polka1 |
| 43 | 7th Lesson Stretch | 1dweeb |
| 44 | Credits | 0snack2 |
| 45 | Cast of Characters | 0polka1 |
| 46 | Advice for Medics | 0kidneys |
| 47 | Save | 0m34 |
| 48 | Restore | 1wrinkle |
| 49 | Cloud of Weeboos | 0correct_c |
| 50 | Exploding Cow Head | none |

### Controls found in the events

- Walk, climb and jump use Fusion's built-in Player 1 controls (inferred from the data).
- The help file lists arrow keys to walk, Shift to jump and Ctrl to spit.
- Ctrl (spit): 29 key events in 14 frames.
- Enter: 44 events in 43 frames.
- Quiz answer keys (A, B, C and others) in the quiz frames.
- 88 mouse click zones in 45 frames, 64 buttons in 7 frames, 68 edit boxes in 29 frames.

For controller support, the movement needs only Player 1 controls. Ctrl, Enter, the quiz keys and mouse clicks each need their own handling.

### Frame transitions

Transition names could not be recovered from the file. Eight scene changes checked frame by frame in the original video were all instant cuts, so there are probably none to restore.

## Music plan

Replace each music action with one that sets a global string, and play recordings from a single global event.

```
MusicCue   first character = plays (0 = forever), the rest = file name
           examples: 0tango  1wrong  5hid2
MusicSet   folder name of the chosen soundtrack

File:   Apppath$ + "Music\" + MusicSet + "\" + Right$(MusicCue, Len(MusicCue) - 1) + ".ogg"
Loops:  Val(Left$(MusicCue, 1))
Action: Play and loop sample file on a specific channel (channel 32)
```

- The path above uses backslashes, so recheck it before building for anything but Windows.
- Global events are ignored in any frame that lacks an object they use.
- There are 139 cues: 51 loop, 87 play once, 1 plays five times. 72 of them are "wrong". Every one is in `Music cues.csv`.
- The original has no stop-music actions and no events that check whether music is playing.

### Tracks

| MIDI file | Save audio as | Seconds | Cues | Frames |
|---|---|---|---|---|
| 00_skin.mid | skin | 76.6 | 1 | 31 |
| 01_snack2.mid | snack2 | 146.1 | 3 | 3, 37, 44 |
| 02_tango.mid | tango | 150.7 | 1 | 10 |
| 03_hid2.mid | hid2 | 6.8 | 2 | 6, 30 |
| 04_correct.mid | correct_a | 39 | 1 | 17 |
| 05_multi.mid | multi | 140.8 | 1 | 7 |
| 06_int1.mid | int1 | 10.7 | 3 | 1, 9, 18 |
| 07_liver.mid | liver | 109.2 | 1 | 28 |
| 08_honk.mid | honk | 286 | 1 | 38 |
| 09_so.mid | so | 65.9 | 1 | 4 |
| 10_ribs1.mid | ribs1 | 78.4 | 1 | 16 |
| 11_title3.mid | title3 | 211.7 | 0 | Not used in the game |
| 12_eyeball.mid | eyeball | 160.2 | 1 | 34 |
| 13_ticky3.mid | ticky3 | 117.1 | 10 | 8, 11, 14, 17, 20, 23, 26, 29, 32, 35 |
| 14_droom.mid | droom | 90 | 2 | 25, 40 |
| 15_wrong.mid | wrong | 2.3 | 72 | 1, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26, 28, 31, 32, 34, 35, 38, 47, 50 |
| 16_33.mid | m33 | 125.4 | 1 | 13 |
| 17_correct.mid | correct_b | 11.2 | 1 | 17 |
| 18_wrinkle.mid | wrinkle | 27.9 | 4 | 15, 24, 36, 48 |
| 19_correct.mid | correct_c | 39 | 17 | 8, 11, 14, 20, 23, 26, 29, 35, 49 |
| 20_34.mid | m34 | 89.1 | 2 | 27, 47 |
| 21_dweeb.mid | dweeb | 19.7 | 2 | 33, 43 |
| 22_tube2.mid | tube2 | 146.5 | 0 | Not used in the game |
| 23_tube1.mid | tube1 | 55.9 | 1 | 22 |
| 24_hideos.mid | hideos | 16.8 | 1 | 12 |
| 25_samb.mid | samb | 33.5 | 3 | 2, 21, 39 |
| 26_nelda6.mid | nelda6 | 94.9 | 1 | 5 |
| 27_polka1.mid | polka1 | 31.8 | 2 | 42, 45 |
| 28_kidneys.mid | kidneys | 240 | 2 | 41, 46 |
| 29_pelvis.mid | pelvis | 128.1 | 1 | 19 |

### Lost and odd tracks

- **title3** (3:31) and **tube2** (2:26) are in the game's music bank but no event plays them.
- **tube2** was near silent because all 2,158 notes had zero length. A repaired copy is `files/22_tube2_repaired.mid`. It sounds very different from tube1.
- **hid2** has no instrument set, so its sound depends on what played before it. It appears to sound different in frames 6 and 30 of the original video, but the evidence is weak **(open)**. Listen to the clips in `files/hid2_test.zip` and pick one.
- The original video does not use the GM synth. Best guess is Sound Blaster-style FM through an emulator; this is not proven.
- The Credits list "Music and other woodge: Argoogle Farleybork". Who that is is unknown.

## Fusion lessons learned

| Problem | Cause or fix |
|---|---|
| "Cannot read a protected TGF or C&C application" | The locked .cca was opened. Use `NELDA.cca` inside `Nelda_recovered.zip`. |
| Save/restore did nothing | The INI had no folder. Set INI objects to save in AppData. |
| Wrong colors only in the built game | Turn off "Optimize image size in RAM". |
| "Sharing violation", or help missing from the build | The game was still open and blocked the rebuild. |
| Pause did not resume | The original used the built-in "Application paused" box. Ctrl+P ("Paws") shows it. |
| Uneven pixels when enlarged | Use whole-number sizes, exactly 2x or 3x. |

Platform notes, to recheck before relying on them: Fusion 2.5 has no Linux exporter (use Wine or HTML5), iOS builds need a Mac, and frame and layer effects such as a CRT shader were not supported on Android, iOS or Mac as of build 295.

## Permission

The game is marked copyright Scott Miller. Get written permission before releasing a rebuilt version, the help file, the music or new recordings of it.

## What is in the kit

- `reference/`: this brief, the music cues, the game's full help text, and suggested project instructions.
- `files/`: the recovered project and assets, HTML help, original game and help file, icons, blank buttons, repaired tube2, hid2 clips.
- `tools/`: scripts used to unpack and analyze the game. Some contain fixed folder paths from the original workspace, and several need KlikBack.
