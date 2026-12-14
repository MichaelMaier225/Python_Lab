
import pyautogui
import keyboard
import time

# Settings
tap_interval = 60  # Seconds between A/D taps
tap_duration = 0.1  # How long to tap each key
start_delay = 3

running = True
paused = False

print(f"Starting in {start_delay} seconds...")
print("Holding S continuously.")
print("Tapping A and D every 60 seconds.")
print("F6 = Pause/Resume")
print("F7 = Stop")

time.sleep(start_delay)

last_tap = time.monotonic()
f6_was_pressed = False

try:
    pyautogui.keyDown('s')

    while running:
        # Stop
        if keyboard.is_pressed('f7'):
            running = False
            break

        # Pause / Resume
        f6_pressed = keyboard.is_pressed('f6')

        if f6_pressed and not f6_was_pressed:
            paused = not paused

            if paused:
                pyautogui.keyUp('s')
                print("Paused")
            else:
                pyautogui.keyDown('s')
                last_tap = time.monotonic()
                print("Resumed")

        f6_was_pressed = f6_pressed

        if paused:
            time.sleep(0.05)
            continue

        # Tap A and D every minute
        if time.monotonic() - last_tap >= tap_interval:
            for key in ['a', 'd']:
                if keyboard.is_pressed('f7'):
                    running = False
                    break

                if keyboard.is_pressed('f6'):
                    break

                print(f"Tapping {key.upper()}")
                pyautogui.keyDown(key)
                time.sleep(tap_duration)
                pyautogui.keyUp(key)

            last_tap = time.monotonic()

        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nStopped manually.")

finally:
    # Release all keys safely
    for key in ['w', 'a', 's', 'd']:
        pyautogui.keyUp(key)

    print("Auto movement stopped.")
