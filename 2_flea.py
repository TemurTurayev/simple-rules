# Rule 2: a flea jumps halfway to a corner picked at random and leaves a dot.
import random
import matplotlib.pyplot as plt

corners = [(0, 0), (2, 0), (1, 1)]
x, y = 0.5, 0.5
dots = []
for jump in range(40000):
    cx, cy = random.choice(corners)       # throw the dice
    x, y = (x + cx) / 2, (y + cy) / 2     # jump halfway
    dots.append((x, y))

plt.scatter(*zip(*dots), s=0.1, color="black")
plt.axis("equal")
plt.savefig("2_flea.png", dpi=150)
