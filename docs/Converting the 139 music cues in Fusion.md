# Converting the 139 music cues in Fusion

Dec 26, 2026

**The plan works on paper, with five changes.** Nothing here has been run in Fusion yet, so do the two-frame trial (frames 7 and 8) before converting the rest.

All 139 rows in Music cues.csv match the recovered project `NELDA.cca`: line number, track and number of plays.

## What has to change in the plan

| Question | Answer | What to do |
| --- | --- | --- |
| The same cue twice in a row | Without a reset, a second wrong answer would not restart the `wrong` jingle | The global event empties MusicCue as its last action |
| Music carrying over between frames | Safe. Every one of the 50 frames has exactly one start-of-frame cue, so each frame replaces the last frame’s music | Leave “Play sound over frames” as it is now |
| Sound effects against music | 77 of the 139 lines also play a sound effect. Recordings count as samples, so both need to sound at once | Turn on “Multi-samples” and lock channel 32 |
| Ctrl+M | The built-in item should only control MIDI music, so it would stop working. Ctrl+S would probably silence recorded music too | Add one more global event for Ctrl+M. See the Ctrl+M section |
| Global events skipped in some frames | This event uses only the Special and Sound objects, which every frame has | Check that “Include global events” is on |
| Backslashes in the path | Not safe outside Windows | Test `/` during the trial |

The game’s own events never stop a sample, and never check whether a sample or music is playing. Nothing in them can cut off or misread the new music.

## Before you start

Names marked **(unsure)** come from memory, not from a page I could open. The last section lists them.

1. Save a copy of the .mfa under a new name, such as `Nelda before music.mfa`. Work in the other one.
2. Click the application’s name in the Workspace toolbar, so the Properties window shows the application.
3. Turn on **Multi-samples**. Write down whether it was off. If it was, sound effects will now overlap where they used to cut each other off.
4. Find **Play sound over frames**. Write down its setting and leave it alone.
5. Find **Sound filters**. Make sure **Ogg Vorbis** (unsure of the exact label) is ticked, or that **Automatic** is on.
6. For frames 7 and 8, open the frame’s properties, **Runtime options** tab, and check that **Include global events** is ticked. It is on by default. Check the other 48 when you convert them.

## Set up the music system

You do this once for the whole game.

### 1. Put the files in place

Unzip `Nelda music trial files.zip` beside the .mfa, and again beside the built .exe. You should get this folder:

```
Music/Trial/multi.ogg
Music/Trial/ticky3.ogg
Music/Trial/wrong.ogg
Music/Trial/correct_c.ogg
```

These are rough beepy placeholders made from the game’s MIDI files, for testing only. Real recordings later go in their own folder beside `Trial`, with the same file names. Keep every name lowercase, because Linux and Android treat `Wrong.ogg` and `wrong.ogg` as different files.

### 2. Create the global strings and value

1. In the application’s properties, open the **Values** tab.
2. Under **Global strings**, click **New**. Double-click the new name and call it `MusicCue`. Leave its value empty.
3. Click **New** again. Call this one `MusicSet` and set its value to `Trial`.
4. Under **Global values**, click **New**. Call it `MusicOff` and leave it at 0.

Add new entries at the end of each list and don’t delete any that are already there.

### 3. Create the global event

1. In the application’s properties, open the **Events** tab and click **Edit** beside **Global events**.
2. Click **New condition**. Right-click the **Special** object and choose **Compare to a global string** (unsure).
3. Pick `MusicCue`, choose **Different**, and enter `""` (two quote marks with nothing between them).
4. Add these four actions **in this order**. Order matters, because Fusion runs them from first to last.

| Order | Object | Action | Values |
| --- | --- | --- | --- |
| 1 | Sound | **Lock channel** | Channel `32` |
| 2 | Sound | **Play and loop sample file on a specific channel** | See below |
| 3 | Sound | **Set channel volume** | Channel `32`, volume `100 - MusicOff * 100` |
| 4 | Special | **Set global string** (unsure) | `MusicCue` to `""` |

Action 2 asks for three values:

- **File:** choose to enter an expression instead of picking a file, then use:

```
Apppath$ + "Music\" + MusicSet + "\" + Right$(MusicCue, Len(MusicCue) - 1) + ".ogg"
```

- **Channel:** `32`
- **Number of loops:** `Val(Left$(MusicCue, 1))`, where 0 means forever

Where an expression says `MusicCue`, `MusicSet` or `MusicOff`, insert it by picking it from the Special object in the expression editor. Fusion may show it in its own notation. That is fine.

Clearing MusicCue must be last. If it runs before the play action, the file name is empty and nothing plays.

## Trial: frames 7 and 8

These two frames cover a looping lesson, a failed lesson, a quiz with right and wrong answers, and a change between two converted frames. They have 11 cues and need only the four placeholder tracks.

### How to convert one line

1. Open the frame’s Event Editor and go to the line number.
2. Check that the line has a music action in the **Sound** column. If it doesn’t, stop. The lines have shifted.
3. Right-click the check mark in the Sound column and delete only **Play music** or **Play and loop music**. On lines marked † the same check mark also holds a sound effect. Keep that.
4. Right-click the empty box in the **Special** column on the same line. Choose **Set global string** (unsure), pick `MusicCue`, and enter the value with quotes, such as `"1wrong"`.
5. Don’t add or delete whole lines, so the numbers in the list stay right.

Most frames repeat `"1wrong"`. Once one line has it, try dragging that Special check mark onto the empty Special box of the next line to copy it.

### Lines for the trial

| Frame | Line | Set MusicCue to |
| --- | --- | --- |
| 7 | 92 | `"0multi"` |
| 7 | 70†, 106, 108 | `"1wrong"` |
| 8 | 16 | `"0ticky3"` |
| 8 | 19†, 20†, 40†, 41† | `"1wrong"` |
| 8 | 21†, 42† | `"0correct_c"` |

### What to check

Use **Run Application**, not **Run Frame**. Choose Argoogle > Passwhurd and enter `BrainX` for frame 7 or `BrainQ` for frame 8. Typing `max` in a frame then lets you press Q for the next screen, W for the previous one and E to restart.

1. **Start:** frame 7 opens with `multi`, and it keeps going.
2. **Effects:** sound effects play without cutting the music.
3. **Failed lesson:** `wrong` replaces `multi` and plays once.
4. **Same cue twice:** in frame 8, press A, wait for the jingle to end, then press A again. It should play again. If A does nothing the second time, check whether the original also ignores it.
5. **Right answer:** press C. `correct_c` starts.
6. **Changing frames:** use Q and W between 7 and 8. Only one track should ever play.
7. **Restarting:** press E. The frame’s music starts again from the beginning.
8. **Built game:** build the .exe, put the `Music` folder beside it, and repeat step 1.
9. **Path:** in the global event, change both `"\"` parts to `/`, so the text pieces read `"Music/"` and `"/"`. Repeat steps 1 and 8. If the music still plays, keep `/`.

If you page from frame 8 into frame 9, or back from 7 into 6, you may hear two tracks at once. Those frames still use MIDI. It goes away when they are converted.

If there is silence, suspect the path first. Fusion gives no error when a file is missing.

## Per-frame list

All 139 cues, by frame. Go on to this once the trial passes. Values go in with quotes, so `0tango` is typed `"0tango"`.

A † means the line also plays a sound effect in the same Sound box. Delete only the music action there.

| Frame | Name | Start of frame: line | Start of frame: value | Lines to set to `1wrong` | Correct-answer lines | Cues |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | The Very First Boodge | 12 | `1int1` | 13† |  | 2 |
| 2 | Nelda Nockbladder Setup | 3 | `0samb` |  |  | 1 |
| 3 | Nelda Nockbladder | 2 | `0snack2` |  |  | 1 |
| 4 | A Wrinkle... | 17 | `0so` |  |  | 1 |
| 5 | Introductions Garnossity | 14 | `0nelda6` |  |  | 1 |
| 6 | Fleeboo 97 | 11 | `1hid2` |  |  | 1 |
| 7 | Behold the Brain! | 92 | `0multi` | 70†, 106, 108 |  | 4 |
| 8 | Brain Quiz | 16 | `0ticky3` | 19†, 20†, 40†, 41† | `0correct_c`: 21†, 42† | 7 |
| 9 | Face of Dog Undefined | 18 | `1int1` |  |  | 1 |
| 10 | Lubbo-Dubbo | 1 | `0tango` | 70†, 80, 82 |  | 4 |
| 11 | Heart Quiz | 14 | `0ticky3` | 16†, 18†, 32†, 34† | `0correct_c`: 17†, 33† | 7 |
| 12 | A Skull Unit is Next | 15 | `1hideos` |  |  | 1 |
| 13 | Our Friend, the Skull | 36 | `0m33` | 1†, 123, 126 |  | 4 |
| 14 | Skull Quiz | 11 | `0ticky3` | 13†, 14†, 23†, 24† | `0correct_c`: 15†, 25† | 7 |
| 15 | Igwallader Squeebank | 2 | `1wrinkle` |  |  | 1 |
| 16 | Kidney Stew is Fine | 4 | `0ribs1` | 86, 88, 92† |  | 4 |
| 17 | Kidney Quiz | 33† | `0ticky3` | 15†, 16†, 23†, 24† | `0correct_b`: 22†; `0correct_a`: 25† | 7 |
| 18 | Meely Spudworg | 12 | `1int1` |  |  | 1 |
| 19 | Wall of Pelvis | 2 | `0pelvis` | 82, 84, 88† |  | 4 |
| 20 | Pelvis Quiznossity | 12 | `0ticky3` | 14†, 21† | `0correct_c`: 15†, 22† | 5 |
| 21 | Spudwallader Geezlebork Jr. | 12† | `1samb` |  |  | 1 |
| 22 | Everybody’s Tube | 32 | `0tube1` | 127†, 136, 139 |  | 4 |
| 23 | Tube Understanding | 13 | `0ticky3` | 15†, 16†, 26†, 27† | `0correct_c`: 17†, 28† | 7 |
| 24 | Living Weeboo | 18 | `1wrinkle` |  |  | 1 |
| 25 | Ribs and their Parasites | 45 | `0droom` | 108†, 117, 120 |  | 4 |
| 26 | Ribs greezork comparison | 11 | `0ticky3` | 13†, 14†, 23†, 24† | `0correct_c`: 15†, 25† | 7 |
| 27 | 14 or 15 Spuggs | 13† | `1m34` |  |  | 1 |
| 28 | Living in a Liver | 1 | `0liver` | 119, 121, 125† |  | 4 |
| 29 | Query: Liver Plus? | 14 | `0ticky3` |  | `0correct_c`: 15†, 18† | 3 |
| 30 | Acres of Cardboard | 1 | `5hid2` |  |  | 1 |
| 31 | Epidermagumbo | 39 | `0skin` | 131†, 140, 143 |  | 4 |
| 32 | Spider falls/Pumpkin goop | 3 | `0ticky3` | 13†, 14†, 15†, 24†, 25†, 26† |  | 7 |
| 33 | Look Twice and Kick it | 2† | `1dweeb` |  |  | 1 |
| 34 | Eyeball Squeeze-it | 116† | `0eyeball` | 137†, 146, 149 |  | 4 |
| 35 | Eyeball Quiz-it | 3 | `0ticky3` | 14†, 15†, 24†, 25† | `0correct_c`: 16†, 26† | 7 |
| 36 | Almost there... | 4 | `1wrinkle` |  |  | 1 |
| 37 | Snack Bar | 15 | `0snack2` |  |  | 1 |
| 38 | Mystery Gland | 26 | `0honk` | 137†, 146, 148 |  | 4 |
| 39 | High Scores Flooble | 4 | `0samb` |  |  | 1 |
| 40 | Skipper | 1 | `1droom` |  |  | 1 |
| 41 | Game Over | 1 | `1kidneys` |  |  | 1 |
| 42 | 50% Polka | 11† | `0polka1` |  |  | 1 |
| 43 | 7th Lesson Stretch | 4 | `1dweeb` |  |  | 1 |
| 44 | Credits | 1 | `0snack2` |  |  | 1 |
| 45 | Cast of Characters | 1† | `0polka1` |  |  | 1 |
| 46 | Advice for Medics | 3 | `0kidneys` |  |  | 1 |
| 47 | Save | 3† | `0m34` | 56† |  | 2 |
| 48 | Restore | 3† | `1wrinkle` |  |  | 1 |
| 49 | Cloud of Weeboos | 21† | `0correct_c` |  |  | 1 |
| 50 | Exploding Cow Head | 2 | `1wrong` |  |  | 1 |

- Frame 5, line 14 already has something in its Special box. Add the MusicCue action to it and keep what is there.
- Frame 17 uses `correct_b` for the A key and `correct_a` for the mouse click. The other quizzes use `correct_c`. That is how the original is.
- Five loops (frames 16, 25, 46, 47 and 49) originally stopped after 100 plays. They now loop forever. The shortest would have run for 65 minutes.

When you finish, look down the Sound column of every frame. No **Play music** or **Play and loop music** action should be left. You need all 28 recordings by then, because a missing one is silent. When they are ready, change the value of `MusicSet` from `Trial` to the name of their folder.

## Keep Ctrl+M and Ctrl+S working

Find out first how the menu behaves. After the trial passes, stay in frame 7 and try each one:

- **Ctrl+M:** I expect nothing to happen, because the built-in item controls MIDI music.
- **Ctrl+S:** I expect the music to stop along with the sound effects, because recordings count as samples.

### Fix Ctrl+M

Add a second global event:

1. **Condition:** Special object, **Menu option selected**, then pick **Play &moozeek fud bloog**. (The help file spells it “flud boog”, but the game’s menu says “fud bloog”. Keep the menu’s spelling.)
2. **Action 1:** Special, set the global value `MusicOff` to `1 - MusicOff`.
3. **Action 2:** Sound, **Set channel volume**, channel `32`, volume `100 - MusicOff * 100`.

This turns the music silent and back up, so it carries on from wherever it has got to. I don’t know whether the original restarted the track.

Test Ctrl+M twice, then a click on the menu item, then a frame change with the music off. Also press F2 (New Lesson) with the music off, and check that the tick beside the menu item still matches what you hear.

**If the event never fires,** the built-in item is probably keeping the click to itself. Open the Menu editor with **Edit** beside **Menu bar**. Replace the item with a new one that has the same text and the same Ctrl+M shortcut, but no built-in function. Then pick the new item in the event. You will also need actions to tick and untick it (unsure of their names).

### Fix Ctrl+S, if it silences the music

Replace **Play &sounds and hooblick** with a plain menu item in the same way. Add a global value `SoundOff`, and a global event for that item with these actions in order:

1. Set `SoundOff` to `1 - SoundOff`.
2. Sound, **Set main volume** to `100 - SoundOff * 100`.
3. Sound, **Set channel volume**, channel `32`, to `100 - MusicOff * 100`.

Step 3 brings the music back after step 2 turns everything down. This one is my design rather than a documented recipe, so test it on frame 7 before relying on it.

## Windows and other systems

| Part | Windows | Elsewhere |
| --- | --- | --- |
| `\` in the path | Works | Use `/` |
| `Apppath$` with files beside the game | Works | Reported not to work on Android. Not checked for Mac, iOS or HTML5 |
| .ogg files | Yes | Listed for Android and HTML5. Not stated for Mac or iOS |
| Menu bar, Ctrl+M, Ctrl+S | Works | Phones have no menu bar, so they need an on-screen button for `MusicOff` |
| Linux | Through Wine, using the Windows build | No Linux exporter |

**Fallback for phones:** import the 28 recordings into the project. Replace the single play event with 28 global events, one per track. Each one compares the track name in MusicCue and uses **Play and loop sample on a specific channel**. The 139 lines stay exactly as they are, so converting them now is not wasted work.

## What is confirmed and what is not

**Found in the game’s data:** line numbers, tracks, plays, sound effects on the same lines, one start cue per frame, and the menu text.

**Found in documentation:**

- [Sound object](https://clickwiki.github.io/mediawiki-archive/wiki/Sound_Object): the play, lock and volume actions, 0 meaning forever, 32 channels, and silence when a file is missing.
- [Application properties](https://docs.clickteam.com/clickteam-fusion/the-properties/the-application-properties/?doc_product=18): Multi-samples, Play sound over frames, global values, strings and events. The [older wiki page](https://clickwiki.github.io/mediawiki-archive/wiki/Application_Properties) covers renaming them.
- [Frame properties](https://docs.clickteam.com/clickteam-fusion/the-properties/the-frame-properties/): Include global events.
- [Fusion runtime guide](https://www.clickteam.com/creation_materials/tutorials/download/Fusion_runtime.pdf): the order of events, and the condition Menu option selected. Start of frame is checked before ordinary events, so a frame’s first cue should play in the same loop.
- [Channel volume](https://steamcommunity.com/app/248170/discussions/0/622954747297892203/): a Clickteam developer says it carries over to later sounds on that channel.
- [Apppath$ on Android](https://steamcommunity.com/app/248170/discussions/0/364042262885857259): the report that it does not work there, made about INI files in 2016.

**Not confirmed:**

| Item | If it looks different |
| --- | --- |
| “Compare to a global string”, “Set global string” | Look under the Special object for any entry that mentions a global string |
| “Ogg Vorbis” in Sound filters | Look for any filter that mentions Ogg |
| Dragging a check mark to copy an action | Add the action by hand |
| Global events being skipped when a frame lacks an object | From the project brief. I found no page that states it, and this design avoids it |
| What the built-in menu items do to samples | The Ctrl+M and Ctrl+S test shows it |
| `/` in a Windows path inside Fusion | Trial step 9 shows it |
