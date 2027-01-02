# In-game help frame plan

Dec 26, 2026

Add one new frame, frame 51, that reads the help text from a small text file and shows 13 rows at a time. The first version has 11 topics and opens from frame 3. It uses only String, Active and INI objects. `Neldnock.html` and the F1 help stay exactly as they are on Windows.

The text file, the button pictures and a picture of the layout are already made. The events were tried in a simulation outside Fusion, not in Fusion itself.

## How it works

- **Text:** `nelda_help_1.ini` holds one group per topic. Each line of the group is one row on screen, already cut to fit. A script made it from `Neldnock.html` and stops if any character of the wording is lost, so odd spellings stay.
- **Topics:** the title sits in the yellow bar and 13 rows of 24 pixels show below it.
- **Links:** a link sits on its own green row, and tapping anywhere on that row opens it. Where there is room, the empty row below a link works too, because a 24 pixel row is small for a finger. The words are unchanged, but some sentences break at a link.
- **Scrolling:** Up and Down move 10 rows. The arrow keys move one row. Nothing is taller than one row, so no object needs clipping or a long String.
- **Back:** remembers each topic you came from and how far you had scrolled.
- **Return:** goes back to frame 3.
- **Pop-ups:** the original shows short definitions in a pop-up. Here they open as ordinary topics, and Back returns.

**Keeping the game’s state.** Jumping to another frame ends the frame you leave. So the first version offers help only from frame 3, which should have nothing to lose except its animation and music starting again. Lessons need a Sub-Application object, which leaves the lesson frame loaded underneath. That is a second step, described under Later.

## Objects and support

| Object | Used for | Windows, Mac, Android, iOS, HTML5 | Still to check |
| --- | --- | --- | --- |
| String | Title and text rows | [Listed for all five](https://clickwiki.github.io/mediawiki-archive/wiki/String) | Android [replaces PC fonts](http://download.clickteam.com/misc/en/android/Android_things_to_know.pdf) with its own. Rows leave about 15% spare width for this. |
| Active | Buttons | Standard object. I found it listed for [HTML5](https://clickwiki.github.io/exporters/HTML5) only. | The game already depends on it |
| INI | Reading the text | [Listed for all](https://clickwiki.github.io/extensions/storage/), though [an older page](https://clickwiki.github.io/mediawiki-archive/wiki/INI) marks Mac “Unknown” | Loading the file on Mac, iOS and HTML5 |
| Sub-Application | Help during a lesson, later | [Listed for all five](https://clickwiki.github.io/extensions/interface/) | Whether the lesson really pauses on Android and iOS |
| Rich Edit | Not used | [Windows only](https://clickwiki.github.io/extensions/interface/) |  |

The wiki pages are community-written and partly from 2020, so treat them as a starting point. Linux has no exporter of its own: it would use the Windows build in Wine, or HTML5.

## Build the first version

Work on a copy of the .mfa. The files are in the project folder `help-frame`. Menu names marked (?) are from memory and may be worded differently in your build.

### 1. Put the text file in place

1. Copy `nelda_help_1.ini` into the folder that holds the .mfa. For a Windows build, also put it beside the .exe, as you do with `Neldnock.html`.
2. For Mac, Android, iOS and HTML5 builds, also add it to the application’s **Data Elements**, on the **Binary Data** tab.

### 2. Add global values and strings

Select the application in the Workspace and open the **Values** tab (?) in Properties. Add these at the end of each list, so nothing the game already uses moves.

| Global values | Start at | Global strings | Start at |
| --- | --- | --- | --- |
| HelpButton | 1 | HelpTopic | empty |
| HelpTop | 0 | HelpTrail | empty |
| HelpRows | 0 | HelpRow | empty |
| HelpRedraw | 0 | HelpLink | empty |
| HelpTap | 0 |  |  |
| HelpReturn | 0 |  |  |

`HelpButton` is the on/off switch for the new Help button. Set it to 0 for a build that should look exactly like the original.

### 3. Add the frame

1. Right-click the application in the Workspace and choose **New Frame**. It must be the last frame, number 51, so the numbers used by the game’s passwords do not change.
2. Name it `Help` and set its size to 633 x 435. Give it a white background.
3. Insert these objects:

| Object | Name | X, Y | Size | Settings |
| --- | --- | --- | --- | --- |
| Quick Backdrop | Top bar | 0, 0 | 633 x 44 | Solid color 255, 255, 128 |
| Quick Backdrop | Bottom bar | 0, 366 | 633 x 69 | Solid color 128, 128, 128 |
| String | Help title | 16, 10 | 600 x 24 | Arial bold 12, color 0, 0, 127 |
| String | Help text | 16, 48 | 600 x 24 | Arial 14, black, left, no border |
| String | Help link | 16, 48 | 600 x 24 | Arial 14, color 0, 127, 0, left, no border |
| Active | Btn Back | 14, 374 | 113 x 52 | Import `back.png` |
| Active | Btn Contents | 137, 374 | 113 x 52 | Import `contents.png` |
| Active | Btn Up | 260, 374 | 113 x 52 | Import `up.png` |
| Active | Btn Down | 383, 374 | 113 x 52 | Import `down.png` |
| Active | Btn Return | 506, 374 | 113 x 52 | Import `return.png` |
| INI | Help INI | Outside the frame |  | See below |

4. Set the hot spot of each Active to its top left corner (0, 0), or the positions above will be off.
5. Right-click **Help text** and choose **Duplicate**, with 13 rows, 1 column and 0 spacing. Do not use Clone, which makes a different object. The copies must sit at Y = 48, 72, 96 and so on down to 336. Check the last one in Properties.
6. Do the same with **Help link**, directly on top of the text rows.
7. For **Help INI**, turn **off** “Create INI file in Application Data folder” and turn **on** UTF-8. This is the opposite of the save-game INI objects. Leave those alone.

### 4. Events for the Help frame

Enter them in this order. In the expressions, `INI(topic, item)` is my shorthand, not something to type: insert it by choosing the Help INI object and its **Get string (group - item)** (?) expression, then fill in the group and the item. Pick global names from the expression editor’s list instead of typing them.

**Load and draw**

| Line | Conditions | Actions |
| --- | --- | --- |
| 1 | Start of Frame | Help INI: Set current file to `Apppath$ + "nelda_help_1.ini"`. Set HelpTopic to `"t000"`, HelpTrail to `""`, HelpTop to 0, HelpRedraw to 1 |
| 2 | HelpRedraw = 1 | Set HelpRows to `Val(INI(HelpTopic, "n"))` |
| 3 | HelpRedraw = 1 | Set HelpTop to `Max(0, Min(HelpTop, HelpRows - 13))` |
| 4 | HelpRedraw = 1 | Set HelpRow to `INI(HelpTopic, "t")` |
| 5 | HelpRedraw = 1 | Help title: Change alterable string to `Right$(HelpRow, Max(0, Len(HelpRow) - 1))` |
| 6 | HelpRedraw = 1 | Special: Start loop `"draw"`, 13 times |
| 7 | HelpRedraw = 1 | Set HelpRedraw to 0 |
| 8 | On loop “draw” | Set HelpRow to `INI(HelpTopic, "r" + Str$(HelpTop + LoopIndex("draw")))` |
| 9 | On loop “draw” | Set HelpLink to `INI(HelpTopic, "k" + Str$(HelpTop + LoopIndex("draw")))` |
| 10 | On loop “draw” + Y position of Help text = `48 + LoopIndex("draw") * 24` | Help text: Change alterable string to `""` |
| 11 | On loop “draw” + Y position of Help link = `48 + LoopIndex("draw") * 24` | Help link: Change alterable string to `""` |
| 12 | On loop “draw” + HelpLink = `""` + Y position of Help text = `48 + LoopIndex("draw") * 24` | Help text: Change alterable string to `Right$(HelpRow, Max(0, Len(HelpRow) - 1))` |
| 13 | On loop “draw” + HelpLink <> `""` + Y position of Help link = `48 + LoopIndex("draw") * 24` | Help link: Change alterable string to `Right$(HelpRow, Max(0, Len(HelpRow) - 1))` |

The `Right$` part removes a marker at the start of each row. The marker is there because Windows drops spaces and outer quote marks when it reads an INI file, and Cousin Boris is all quote marks.

**Tap a link**

| Line | Conditions | Actions |
| --- | --- | --- |
| 14 | User clicks with left button within zone (0, 48) to (632, 359) | Set HelpLink to `INI(HelpTopic, "k" + Str$(HelpTop + Int((YMouse - 48) / 24)))`. Set HelpTap to 1 |
| 15 | HelpTap = 1 + HelpLink = `""` | Set HelpTap to 0 |
| 16 | HelpTap = 1 + Compare two general values: `Val(INI(Left$(HelpLink, 4), "n"))` equal to 0 | Set HelpTap to 0 |
| 17 | HelpTap = 1 | Set HelpTrail to `HelpTrail + HelpTopic + Right$("000" + Str$(HelpTop), 3)` |
| 18 | HelpTap = 1 | Set HelpTopic to `Left$(HelpLink, 4)`. Set HelpTop to `Val(Right$(HelpLink, 3))` |
| 19 | HelpTap = 1 | Set HelpTap to 0. Set HelpRedraw to 1 |

Line 16 makes a link do nothing when its topic is not in the file yet, which is normal in the 11-topic version.

**Buttons and keys**

| Line | Conditions | Actions |
| --- | --- | --- |
| 20 | User clicks with left button on Btn Back + HelpTrail <> `""` | Set HelpTopic to `Left$(Right$(HelpTrail, 7), 4)`. Set HelpTop to `Val(Right$(HelpTrail, 3))`. Set HelpRedraw to 1 |
| 21 | User clicks with left button on Btn Back + HelpTrail <> `""` | Set HelpTrail to `Left$(HelpTrail, Len(HelpTrail) - 7)` |
| 22 | User clicks with left button on Btn Contents + HelpTopic <> `"t000"` | Set HelpTrail to `HelpTrail + HelpTopic + Right$("000" + Str$(HelpTop), 3)` |
| 23 | User clicks with left button on Btn Contents | Set HelpTopic to `"t000"`, HelpTop to 0, HelpRedraw to 1 |
| 24 | User clicks with left button on Btn Up | Subtract 10 from HelpTop. Set HelpRedraw to 1 |
| 25 | User clicks with left button on Btn Down | Add 10 to HelpTop. Set HelpRedraw to 1 |
| 26 | Upon pressing Up Arrow | Subtract 1 from HelpTop. Set HelpRedraw to 1 |
| 27 | Upon pressing Down Arrow | Add 1 to HelpTop. Set HelpRedraw to 1 |
| 28 | User clicks with left button on Btn Return + HelpReturn > 0 | Storyboard Controls: Jump to frame, using a calculation (?): `HelpReturn` |
| 29 | User clicks with left button on Btn Return + HelpReturn = 0 | Storyboard Controls: Jump to frame 3 |

### 5. Add the way in, on frame 3

1. Insert an Active named **Btn Help**, import `help.png` (72 x 40) and put it in a corner that covers nothing you can click.
2. Add these at the **end** of frame 3’s events, so the existing line numbers stay the same.

| Conditions | Actions |
| --- | --- |
| Start of Frame + HelpButton = 0 | Btn Help: Destroy |
| User clicks with left button on Btn Help | Set HelpReturn to 3 |
| User clicks with left button on Btn Help | Storyboard Controls: Jump to frame 51, “Help” |

Do not change the **Help file** property or the Help menu.

## Test it

Use **Run Application**, not Run Frame, so frame 3 leads to Help and back. Compare the screen with `layout_mockup.png`.

- [ ] Contents shows seven green links and the first rows of the page.
- [ ] Contents, Tips for Completing Lessons, Down, Elasticow, then Back returns to the same scroll position in Tips. Back again returns to Contents.
- [ ] Glossary does nothing, because it is not in the small file.
- [ ] Up and Down stop at the first and last row.
- [ ] Bullets in “Saving a Game” look like •, not strange characters.
- [ ] Return goes to frame 3, and the game then plays on normally.
- [ ] F1 on Windows still opens `Neldnock.html`.
- [ ] The built game works from another folder, with both help files beside it.
- [ ] On a phone, rows line up with their taps and no row is cut off on the right.

| If you see | Check |
| --- | --- |
| An empty page | The .ini is beside the .mfa or .exe, its name matches in upper and lower case, and the AppData option is off |
| Every row shows the same text | The Y position conditions on lines 10 to 13 |
| Only some rows fill | The rows are at 48, 72, 96 and so on, exactly |
| Strange characters for bullets | UTF-8 is on in Help INI |
| Works on Windows but the page is empty on Mac, iOS or HTML5 | On line 1, try `"nelda_help_1.ini"` without `Apppath$` |
| New text does not appear on Android | Android [keeps its first copy](http://download.clickteam.com/misc/en/android/Android_things_to_know.pdf) of an INI file. Give each new version a new name, such as `nelda_help_2.ini`, and change line 1 |

⚠️ The paging cheat (“max”, then “q”) may now go from frame 50 to the Help frame if it uses Next frame. Return would then go to frame 3. I have not read those events.

## Later

### All 191 topics

`nelda_help_full_1.ini` already holds every topic from `Neldnock.html`, and all 682 link rows lead to a topic in the file. Put it in place of the small file and change the name on line 1. No other event changes.

It has no pictures. 18 topics have one in the HTML help, including the Glossary’s letter strip and the picture you click to find the Mystery Gland password. The Glossary is long without its letters, so add those first, as Actives that set HelpTop.

### Drag to scroll

Replace line 14 with a press that remembers `YMouse` and HelpTop. While the button is held, set HelpTop from the distance moved, divided by 24. On release, follow the link only if the finger moved less than 12 pixels. This needs three more global values.

### Help during a lesson

Insert a **Sub-Application** object in the lesson frame, with “Create at start” off. Set its source to a frame of this application (?), frame 51, with **Modal** on. A button creates it at 0, 0. In that mode Return must use **End the application** instead of Jump to frame, which ends only the help and not the game. After that, destroy the object.

Try this first in a spare .mfa with a moving ball and a timer. Help is safe to offer in lessons only on systems where both stop and then carry on.

- HTML5 needs a recent build. Its change log fixes [Modal](https://steamcommunity.com/app/248170/discussions/0/1696046342856221528) in 291.6 and [End Application](https://steamcommunity.com/app/248170/discussions/0/154642447917202224/) in a sub-application in 287.9.
- iOS had [position and stretch fixes](https://steamcommunity.com/app/248170/discussions/0/1696046342856221528) in 291.6.
- I found nothing that confirms Modal on Android or iOS.

The Pause application action does not replace this. It is [meant for desktop](https://steamcommunity.com/app/248170/discussions/0/620712364027707227/) and waits for a key.

## Found and guessed

**Found in the project’s files:** the frame size and numbers, the wording, the topic links and the green link color.

**Tested outside Fusion:** the wording check on all 191 topics, every link in the full file, and the tap, scroll and Back logic, using a small Python simulation.

**Guesses:**

- Frame 3 has nothing to lose when you leave it. This comes from its name, “Nelda Working Out”, not from reading its events.
- A first touch on a phone counts as a left click.
- The 14 point text is large enough on a phone held sideways.
- Fusion’s exact wording for the items marked (?).

Clickteam’s forum pages could not be opened for this plan, so sub-application advice posted there is not included. The help text is Scott Miller’s, so a public build containing it needs his permission.
