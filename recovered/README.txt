Nelda Nockbladder's Anatomy Lesson 1.0 - recovered files
Game, art and music copyright Scott Miller. Shared as freeware with his permission.

project/NELDA.cca     Editable, unprotected Click & Create project (made with KlikBack).
                      Open from inside Click & Create, Multimedia Fusion or Clickteam Fusion 2.5.
                      NOT yet tested in an editor.
unpacked_game/        The original 16-bit game, extracted without running Setup.exe.
                      With winevdm: open NELDNOCK.exe with otvdmw.exe. NOT yet tested.
assets/               1,052 images (PNG), 30 music tracks (MIDI), 32 sounds (WAV).
unpacker_source/      C source for the installer unpacker.
                      Build: gcc -O2 -o nelda_unpack nelda_unpack.c
                      Use:   nelda_unpack setup.bin NELDNOCK.dat outdir

Known losses in the project: 13 blank comment rows, comment text, frame thumbnails,
editor object icons, the game icon, and any frame-transition names.
Standard objects used: INI, Button, Edit, Clock, Hi-Scores. No third-party extensions.
