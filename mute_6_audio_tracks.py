"""
Script Name: Mute 6 Audio Tracks
Written by: Kieran Hanrahan

Script Version: 1.0.0
Flame Version: 2022

URL: http://github.com/khanrahan/mute-6-audio-tracks

Creation Date: 11.23.22
Update Date: 03.10.25

Description:

    Toggles audio tracks 1-6 between mute or not on the selected clips and/or
    sequences.

Menus:

    Right-click selected clips and/or sequences on the Desktop Reels >
        Mute... > Toggle Audio Tracks 1-6

    Right-click selected clips and/or sequences in the Media Panel >
        Mute... > Toggle Audio Tracks 1-6

To Install:

    For all users, copy this file to:
    /opt/Autodesk/shared/python/

    For a specific user on Linux, copy this file to:
    /home/<user_name>/flame/python/

    For a specific user on Mac, copy this file to:
    /Users/<user_name>/Library/Preferences/Autodesk/flame/python/
"""  # noqa: D205, D212, D415

from typing import Any

import flame

TITLE = 'Mute 6 Audio Tracks'
VERSION_INFO = (1, 0, 0)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'


def message(string: str) -> None:
    """Print message to shell window, prefixed with MESSAGE_PREFIX.

    Args:
        string: Message string to print.
    """
    print(MESSAGE_PREFIX, string)


def mute_6_tracks(selection: tuple[object, ...]) -> None:
    """Toggle the mute state of the first 6 audio tracks.

    Clips and sequences with fewer than 6 audio tracks only have the
    tracks they have toggled.

    Args:
        selection: Tuple of the selected PyClip and PySequence objects.
    """
    message(TITLE_VERSION)
    message(f'Script called from {__file__}')

    for clip in selection:
        for index in range(6):
            try:
                mute = clip.audio_tracks[index].mute
            except IndexError:
                continue
            mute.set_value(not mute.get_value())

    message('Done!')


def scope_selection_media_panel(selection: tuple[object, ...]) -> bool:
    """Determine if selection is only PyClip or PySequence objects.

    Args:
        selection: Tuple of selected Flame objects to validate.

    Returns:
        True if all items are PyClip or PySequence objects.
    """
    valid_objects = (
        flame.PyClip,
        flame.PySequence,
    )

    return all(isinstance(item, valid_objects) for item in selection)


def get_media_panel_custom_ui_actions() -> list[dict[str, Any]]:
    """Add menu items to Media Panel or Desktop Reels right click menu."""
    menu_name = 'Mute...'
    action = {
        'name': 'Toggle Audio Tracks 1-6',
        'isVisible': scope_selection_media_panel,
        'execute': mute_6_tracks,
        'minimumVersion': '2022.0.0.0'
    }
    menu = {'name': menu_name, 'actions': [action]}
    return [menu]
