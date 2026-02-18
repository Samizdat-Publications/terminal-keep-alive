import pyautogui
import random
import time
from datetime import datetime

pyautogui.FAILSAFE = False

def main():
    print(f"[{datetime.now():%H:%M:%S}] Keep-alive started (Ctrl+C to stop)")
    try:
        while True:
            now = datetime.now().strftime("%H:%M:%S")
            if random.randint(1, 5) == 1:
                direction = random.choice([-1, 1])
                clicks = random.randint(1, 3)
                pyautogui.scroll(direction * clicks)
                print(f"  [{now}] scrolled {direction * clicks}")
            else:
                # keep cursor away from screen edges to avoid corner drift
                x, y = pyautogui.position()
                w, h = pyautogui.size()
                margin = 50
                if x < margin or x > w - margin or y < margin or y > h - margin:
                    pyautogui.moveTo(w // 2, h // 2, duration=0.2)
                    print(f"  [{now}] recentered (was near edge)")
                dx = random.randint(-5, 5) or 1
                dy = random.randint(-5, 5) or 1
                pyautogui.moveRel(dx, dy, duration=0.1)
                print(f"  [{now}] moved ({dx:+d}, {dy:+d})")
            time.sleep(random.uniform(30, 90))
    except KeyboardInterrupt:
        print(f"\n[{datetime.now():%H:%M:%S}] Goodbye!")

if __name__ == "__main__":
    main()
