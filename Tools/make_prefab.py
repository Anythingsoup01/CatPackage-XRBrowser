#!/usr/bin/env python3
"""Writes Prefabs/XR Browser.catprefab: the Web Browser element on a world canvas with a bar to
move it by, and the on-screen keyboard on a canvas of its own, tilted toward someone in front.

Built with the Web Browser package's own generator (its Tools/make_prefab.py), so the window
stays like the element. Run from anywhere:

  make_prefab.py [the Web Browser package's folder]

It looks for it beside this package (../CatPackage-WebBrowser, or ../WebBrowser in a project's
Assets/Packages) when none is given.
"""
import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
XR_HANDLE = 7340591236548021002
HANDLE_H, PPU, KEYBOARD_PPU = 28, 1400.0, 1600.0


def web_browser_folder():
    if len(sys.argv) > 1:
        return sys.argv[1]
    for name in ("CatPackage-WebBrowser", "WebBrowser"):
        folder = os.path.join(os.path.dirname(ROOT), name)
        if os.path.isfile(os.path.join(folder, "Tools", "make_prefab.py")):
            return folder
    sys.exit("make_prefab.py: where is the Web Browser package? (give its folder)")


path = os.path.join(web_browser_folder(), "Tools", "make_prefab.py")
spec = importlib.util.spec_from_file_location("web_browser_prefab", path)
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)
wb.rng = random.Random(0x58B70A5)  # (IDs of its own, the same every run)

xr = wb.Entity("XR Browser")
xr.script("XRBrowser")
window_h = wb.ELEMENT_H + HANDLE_H
window = xr.child(wb.Entity("Window"))
wb.canvas(window, wb.ELEMENT_W, window_h, PPU)
window.child(wb.browser(0, window_h / 2 - wb.ELEMENT_H / 2, own_keyboard=False, KeyboardWhenTyping=wb.field(True),
                        WindowPrefab=wb.prefab_field(XR_HANDLE)))
window.child(wb.panel("Handle", 0, -window_h / 2 + HANDLE_H / 2, 360, 16, (0.55, 0.58, 0.64, 0.9)))
keys = xr.child(wb.Entity("Keyboard Canvas"))
keys.position = [0.0, -window_h / 2 / PPU - 0.16, 0.14]
keys.rotation = [-0.6, 0.0, 0.0]  # (tilted back, toward someone standing in front)
wb.canvas(keys, wb.KEYBOARD_W, wb.KEYBOARD_H, KEYBOARD_PPU)
keys.child(wb.keyboard("On-Screen Keyboard", 0, 0))
wb.write(xr, os.path.join(ROOT, "Prefabs"), "XR Browser", XR_HANDLE, "XRBrowser", ROOT)
