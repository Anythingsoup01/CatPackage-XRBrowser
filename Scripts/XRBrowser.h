#pragma once

// The XR Browser's window (the "XR Browser" prefab's root): the Web Browser element on a world
// canvas, used with your hands through the XR Rig's XR UI Pointer (touch to click, keep
// touching to drag; point and pull the trigger from afar). This adds what a window in a room
// needs: it turns to face you when it opens, a thumbstick scrolls the page you point at, and the
// bar under it moves it (grab it, or point at it and squeeze).
//
// Touch Screen: used only by touch, like a tablet. The lasers pass it by (they stop short of it
// and don't point or click); your fingertips (a controller's tip) press, drag and scroll it, and
// a hand near the bar still grabs it.

#include <CatScriptCore/ScriptInclude.h> // (the engine's XR: CatScriptCore/XR/XR.h)

using namespace CatEngine;

class WebView;

class XRBrowser : public Object {
public:
  float ScrollSpeed = 1400.0f; // page pixels a second, the stick pushed all the way
  float GrabReach = 0.08f;     // a hand this close to the bar grabs it (metres)
  bool TouchScreen = false;    // only fingertips use it: the lasers pass it by

  void OnStart();
  void OnUpdate(float ts);
  void OnDestroy();

private:
  uint64_t m_Handle = 0, m_Page = 0;
  bool m_Placed = false;
  int m_Grabbing = -1; // the hand moving it
  glm::vec3 m_GrabOffset{0.0f};
  float m_ScrollRest = 0.0f;

  void FaceHead();
  glm::vec3 HandleWorld() const;
};
