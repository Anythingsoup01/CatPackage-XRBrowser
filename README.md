# XR Browser (an addon: requires OpenXR and Web Browser)

The Web Browser package's browser in a window of its own, for XR. It joins the two without
either knowing of the other, and neither needs it. The Package Manager offers it as an optional
addon on both packages' pages; installing it installs whichever of them the project doesn't have
yet.

**Create > XR > Web Browser** places one; the scene needs the OpenXR package's XR Rig (its
XRUIPointer does the touching and pointing) and an Event System.

- Touch the page with a fingertip (or a controller's tip) to click; keep touching and move to
  drag. Or point and pull the trigger (pinch, with tracked hands).
- A thumbstick scrolls the page you point at.
- Grab the bar under the window (a fist, a pinch or the grip near it; or point at it and
  squeeze) to move it. It turns to face you.
- The keyboard comes up when a page wants typing; **Keys** brings it up any time.
- Links that open a new window, and sign-in popups, open in windows beside it.

`Tools/make_prefab.py` generates its prefab with the Web Browser package's own generator (give
it that package's folder, or keep the two repositories side by side), so the window stays like
the element.
