"""Replay a manually recorded Phone Link session with guarded, timed inputs.

Run: .venv\\Scripts\\python.exe playback.py
Requires the existing recorder dependencies (pynput and PyGetWindow).
"""
from __future__ import annotations

import json
import sys
import threading
import time
from pathlib import Path

import pygetwindow as gw
from pynput import keyboard, mouse

ROOT = Path(__file__).resolve().parent
RECORDINGS = ROOT / "recordings"
VERSION = "POKEMON TCG PLAYBACK V1.1 - 0.85x SPEED"
PLAYBACK_SPEED = 0.85
WINDOW_TERMS = ("phone screen", "phone link", "link to windows", "s20+")


def choose_session():
    if len(sys.argv) > 1:
        candidate = Path(sys.argv[1]).expanduser()
        if candidate.is_file() and candidate.name == "actions.json":
            return candidate.parent
        return candidate
    sessions = sorted((p for p in RECORDINGS.glob("session_*") if (p / "actions.json").is_file()), reverse=True)
    if not sessions:
        raise FileNotFoundError("No recordings found. Put your session folder under recordings/ or pass its path as an argument.")
    print("Available sessions:")
    for i, p in enumerate(sessions, 1):
        print(f"  {i}. {p.name}")
    answer = input("Session number [1 = newest]: ").strip() or "1"
    if not answer.isdigit() or not (1 <= int(answer) <= len(sessions)):
        raise ValueError("Invalid session number")
    return sessions[int(answer) - 1]


def choose_window():
    windows = [w for w in gw.getAllWindows() if w.title.strip() and w.width >= 150 and w.height >= 150]
    preferred = [w for w in windows if any(term in w.title.lower() for term in WINDOW_TERMS)]
    if len(preferred) == 1:
        print("Phone window:", preferred[0].title)
        return preferred[0]
    print("Choose the mirrored PHONE SCREEN window:")
    for i, w in enumerate(windows, 1):
        print(f"  {i}. {w.title} ({w.width}x{w.height})")
    answer = input("Window number: ").strip()
    if not answer.isdigit() or not 1 <= int(answer) <= len(windows):
        raise ValueError("Invalid window number")
    return windows[int(answer) - 1]


def calibrate(window):
    print("Move the mouse to the TOP-LEFT GAME pixel and press Enter in the terminal.")
    input()
    p1 = mouse.Controller().position
    print("Move the mouse to the BOTTOM-RIGHT GAME pixel and press Enter in the terminal.")
    input()
    p2 = mouse.Controller().position
    left, right = sorted((int(p1[0]), int(p2[0])))
    top, bottom = sorted((int(p1[1]), int(p2[1])))
    if right - left < 100 or bottom - top < 100:
        raise ValueError("Calibration area is too small")
    return (left - window.left, top - window.top, right - window.left, bottom - window.top)


class Player:
    def __init__(self, window, offsets, actions):
        self.window = window
        self.offsets = offsets
        self.actions = actions
        self.controller = mouse.Controller()
        self.condition = threading.Condition()
        self.paused = False
        self.stopped = False
        self.current = 0

    def focused(self):
        try:
            active = gw.getActiveWindow()
            return active is not None and active._hWnd == self.window._hWnd
        except Exception:
            return False

    def bounds(self):
        l, t, r, b = self.offsets
        return self.window.left + l, self.window.top + t, self.window.left + r, self.window.top + b

    def xy(self, point):
        l, t, r, b = self.bounds()
        x = l + float(point["relative_x"]) * (r - l)
        y = t + float(point["relative_y"]) * (b - t)
        return (round(x), round(y))

    def on_key(self, key):
        with self.condition:
            if key == keyboard.Key.f6:
                self.paused = not self.paused
                print("PAUSED" if self.paused else "RESUMED", flush=True)
                self.condition.notify_all()
            elif key == keyboard.Key.f7:
                self.stopped = True
                self.condition.notify_all()
                print("STOP REQUESTED", flush=True)
                return False

    def wait(self, seconds):
        remaining = max(0.0, seconds / PLAYBACK_SPEED)
        while remaining > 0:
            with self.condition:
                if self.stopped:
                    return False
                if self.paused or not self.focused():
                    if not self.paused:
                        self.paused = True
                        print("PAUSED: Phone Link is not focused. Focus the phone, then press F6.", flush=True)
                    self.condition.wait(timeout=0.1)
                    continue
            step = min(0.025, remaining)
            start = time.monotonic()
            time.sleep(step)
            remaining -= time.monotonic() - start
        with self.condition:
            return not self.stopped

    def act(self, event):
        path = event.get("path") or []
        if not path:
            return
        button = mouse.Button.right if "right" in event.get("button", "") else mouse.Button.left
        start = self.xy(path[0])
        self.controller.position = start
        self.controller.press(button)
        try:
            previous = float(path[0]["t"])
            for item in path[1:]:
                current = float(item["t"])
                if not self.wait(current - previous):
                    return
                self.controller.position = self.xy(item)
                previous = current
            end = event.get("end")
            if end:
                self.controller.position = self.xy(end)
        finally:
            self.controller.release(button)

    def play(self):
        print(f"PLAYBACK SPEED: {PLAYBACK_SPEED:.2f}x", flush=True)
        print("F6 = pause/resume | F7 = emergency stop", flush=True)
        print("If the phone loses focus, playback PAUSES rather than clicking another app.", flush=True)
        previous = 0.0
        with keyboard.Listener(on_press=self.on_key):
            for index, event in enumerate(self.actions, 1):
                target = float(event["path"][0]["t"]) if event["type"] in ("click", "swipe") and event.get("path") else float(event["t"])
                if not self.wait(target - previous):
                    break
                if event["type"] == "checkpoint":
                    print(f'CHECKPOINT {event.get("number", "?")}/6: {event.get("name", "")}', flush=True)
                elif event["type"] in ("click", "swipe"):
                    self.act(event)
                    print(f'Action {index}/{len(self.actions)}: {event["type"]}', end="\r", flush=True)
                previous = float(event["t"])
                self.current = index
                if self.stopped:
                    break
            print()
            print("STOPPED" if self.stopped else "PLAYBACK FINISHED", flush=True)


def main():
    print("=" * 60)
    print(VERSION)
    print(f"Speed: {PLAYBACK_SPEED:.2f}x (all recorded timing scaled)")
    print("=" * 60)
    session = choose_session()
    data = json.loads((session / "actions.json").read_text(encoding="utf-8"))
    actions = [x for x in data if x.get("type") in ("click", "swipe", "checkpoint")]
    print(f"Session: {session}")
    print(f"Actions: {sum(x['type'] in ('click', 'swipe') for x in actions)}; checkpoints: {sum(x['type'] == 'checkpoint' for x in actions)}")
    print("WARNING: Replays coordinates, not game state. Use a test account and watch the entire run.")
    window = choose_window()
    offsets = calibrate(window)
    print("Keep the mirrored phone the same size and in the same orientation.")
    answer = input("Type PLAY and press Enter to begin (anything else cancels): ").strip()
    if answer != "PLAY":
        print("Cancelled")
        return
    print("Switch to Phone Link now. Playback begins in 5 seconds.")
    time.sleep(5)
    player = Player(window, offsets, actions)
    if not player.focused():
        print("Phone Link is not focused. Focus it, then press F6 to resume.")
        player.paused = True
    player.play()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
    except Exception as exc:
        print(f"Playback error: {exc}")
        raise
