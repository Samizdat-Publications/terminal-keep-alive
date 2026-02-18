# terminal-keep-alive

Prevents your computer from going idle by simulating small mouse movements and occasional scrolls at random intervals.

## Install

```
pip install -r requirements.txt
```

## Run

```
python keep_alive.py
```

Press **Ctrl+C** to stop.

## How it works

- Moves the mouse by 1-5 pixels in a random direction every 30-90 seconds
- ~20% of the time it scrolls instead of moving
- Prints a timestamp for each action so you can confirm it's running
- PyAutoGUI's failsafe is enabled — move your mouse to the top-left corner to force-stop
