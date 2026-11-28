# Simple rules

Five rules that each fit in one sentence, as short Python programs. They are the code from my video about simple rules that make complicated pictures.

| File | The rule in one sentence | Also known as |
|---|---|---|
| `1_windows.py` | A window is lit when exactly one of the two windows above it is lit. | a cellular automaton (rule 90) |
| `2_flea.py` | A flea jumps halfway to a corner picked at random and leaves a dot. | the chaos game |
| `3_mandelbrot.py` | Repeat `z = z*z + c` and count the rounds until `z` is further than 2 from home. | the Mandelbrot set |
| `4_fish_sharks.py` | Fish multiply and get eaten; sharks multiply when they eat and die off when they don't. | the Lotka-Volterra model |
| `5_party.py` | A guest is in when more of his friends than his enemies are in. | a Boolean threshold network |

## Running them

```
pip install matplotlib numpy
python 1_windows.py
```

Programs 1 to 4 write a picture next to themselves. Program 5 prints how many final states a party of 15 guests has.

![windows](1_windows.png)
![flea](2_flea.png)
![mandelbrot](3_mandelbrot.png)
![fish and sharks](4_fish_sharks.png)
