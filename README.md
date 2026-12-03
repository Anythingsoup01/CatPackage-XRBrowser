# XR Browser (an addon for Web Browser)

The Web Browser package's browser in a window of its own, for XR (the engine's: CatEngine with
script API 18). The Package Manager offers it as an optional addon on the Web Browser's page;
installing it installs the Web Browser if the project doesn't have it yet.

**Create > XR > Web Browser** places one; the scene needs an XR Rig (Create > XR > XR Rig: its
XR UI Pointer does the touching and pointing) and an Event System.

- Touch the page with a fingertip (or a controller's tip) to click; keep touching and move to
  drag. Or point and pull the trigger (pinch, with tracked hands).
- A thumbstick scrolls the page you point at.
- Grab the bar under the window (a fist, a pinch or the grip near it; or point at it and
  squeeze) to move it. It turns to face you.
- The keyboard comes up when a page wants typing; **Keys** brings it up any time.
- Links that open a new window, and sign-in popups, open as tabs.
- **Touch Screen** (on the XR Browser): used only by touch, like a tablet. The lasers pass it by;
  fingertips press, drag and scroll it, and a hand near the bar still grabs it.
- Your hands show in front of it (world-space UI is hidden by what's in front of it).
