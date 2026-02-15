# Flappy Clone

Flappy Clone is a recreation of the famous Flappy Bird game by .GEARS, using pygame.

## Current state

This project is yet another one of my attempt at recreating the original Flappy Bird. The first one was created in Scratch, and this second one aim to do the exact same thing, except in Python.

Unfortunately, due to the lack of time and courage, both of which have been abandoned for years. However, I'm looking forward to continue working on this soon, or perhaps, a complete rewrite of the project. In the mean time, maybe you'll find something useful or new ideas for your own project in this repository.

(You may expect the "not so beautiful code" and other weird stuff, so be careful :)

## What's working:

* Bird controls, physics
* Sound
* Pipe generation (incomplete)
* Other miscellaneous features (game pause, fullscreen, etc.)

NOTE: The ```config.json``` file currently doesn't serve any functionality, same goes for ```key_binding.json```

## Setup

1. Install pygame

```bash
pip install pygame
```
2. Download or clone this repository, then run ```flap.py```

## Controls

* SPACE/Up arrow: Fly
* Escape: Pause
* F11: Toggle fullscreen (buggy)

## Debugging

This makes life a little easier by giving you some extra things, run ```flap.py``` with ```-h``` argument to show help, which will give you this:
```
-h: Display this help
-d: Enable debug mode
-f: Enable fullscreen mode
-r: Use custom game resolution (-r [int a] [int b])
-s: Use custom game speed (-s [float a]) | Default: 1
-l: Limit game FPS (-l [float a]) | Default: 0 (Infinite)
-v: Enable VSync
-u: Undying
```
NOTE: Some may not work

## Notice

This project is intended for educational purposes only.

This project contains assets that're belong to DOTGEARS. ©  DOTGEARS Company Limited - All rights reserved.

Reference to the Scratch version: https://scratch.mit.edu/projects/749661293/

## License

[MIT](https://choosealicense.com/licenses/mit/)
