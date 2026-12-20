# Pendulum Wave

40 pendulums with slightly different speeds start together and draw waves, snakes and chaos. Physics in pure Python.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + math

## Setup
```bash
pip install pillow numpy imageio imageio-ffmpeg
```

## Run
```bash
python main.py
```

## Video (auto-saved)
When the run finishes, a vertical 1080x1920 (9:16) video named **pendulum_wave.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
The footer "made with ❤️ codingwithvishesh" is already added at the bottom of the video.
The run takes about 1 minute, because the picture is drawn again for every frame. A turtle window opens and you can watch the waves.

## How it works
All pendulums start together, and each one swings a little faster than its neighbour: just 1 swing more in 64 seconds. Python draws them as balls on rails and joins them with a line. First a smooth snake appears, then more and more waves. The video shows the first quarter of the full cycle.

## Settings (top of main.py)
- `BALLS`: number of pendulums
- `CYCLE`, `FIRST`: after `CYCLE` seconds all pendulums would be lined up again; the first one swings `FIRST` times, the next one `FIRST + 1` times, ...
- `AMPLITUDE`: how far the balls swing, `TAIL`: length of the ghost trail
- `SECONDS`, `FPS`: length and smoothness of the video
- `redraw=True` in `recorder.start(...)` is needed because the picture is cleared and drawn again on every frame

## Follow
Instagram: @codingwithvishesh
