# Mute 6 Audio Tracks

Plugin for [Autodesk Flame software](http://www.autodesk.com/products/flame).

Toggle audio tracks 1-6 between mute or not on the selected clips and/or sequences.

## Compatibility
|Script Version|Flame Version|
|---|---|
|v2.X.X|Flame 2025 and newer|
|v1.X.X|Flame 2022 up to 2024.2|
|v0.X.X|Flame 2021 up to 2021.2|

## Installation
Download the latest release from [Github](https://github.com/khanrahan/mute-6-audio-tracks/releases).

Extract the zip and copy the `mute-6-audio-tracks-#.#.#/` folder to the appropriate location below:

### Flame 2025 and newer
To make available to all users on the workstation, copy the folder to `/opt/Autodesk/shared/python/`

For specific users, copy the folder to the appropriate path below...
|Platform|Path|
|---|---|
|Linux|`/home/<user_name>/flame/python/`|
|Mac|`/Users/<user_name>/Library/Preferences/Autodesk/flame/python/`|

**Upgrading from an earlier release?** Delete the old single `mute_6_audio_tracks.py` from your python folder first.  Otherwise Flame loads both copies and the menu item shows up twice.

### Last Step
Finally, inside of Flame, go to Flame (fish) menu `>` Python `>` Rescan Python Hooks

## Menus
- Right-click selected clips and/or sequences on the Desktop `>` Mute... `>` Toggle Audio Tracks 1-6
- Right-click selected clips and/or sequences in the Media Panel `>` Mute... `>` Toggle Audio Tracks 1-6

## Acknowledgments
UI Templates from [Logik-Portal/qt-snippets](https://github.com/logik-portal/qt_snippets)
