# TODO

## Clips and sequences

- `scope_selection_media_panel` only accepts `PySequence`, but the script
  header still says "clips and/or sequences" (the README now says
  "timelines"). Clips selected in the Media Panel would not get the menu
  item. Test in Flame whether a `PyClip` can carry audio tracks to mute. If
  it can, accept `PyClip` in the scope; if not, change the header to say
  sequences only.
