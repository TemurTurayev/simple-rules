# Rule 1: a window is lit when exactly one of the two windows above it is lit.
import matplotlib.pyplot as plt

row = [0] * 257                # a row of dark windows
row[128] = 1                   # light the one in the middle
floors = [row]
for floor in range(127):       # floor by floor
    row = [0] + [row[i - 1] ^ row[i + 1] for i in range(1, 256)] + [0]
    floors.append(row)

plt.imshow(floors, cmap="binary")
plt.savefig("1_windows.png", dpi=150)
