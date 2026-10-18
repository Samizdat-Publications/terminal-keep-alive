# terminal-keep-alive

![Status: v1.0](https://img.shields.io/badge/status-v1.0-2ea043)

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

## Licence

Code is MIT (see [LICENSE](LICENSE)). Third-party assets listed above keep their own licences.
