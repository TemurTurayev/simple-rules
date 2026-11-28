# Rule 3: repeat z = z*z + c and count the rounds until z is further than 2 from home.
import matplotlib.pyplot as plt

def rounds(c):
    z = 0
    for n in range(200):
        z = z * z + c
        if abs(z) > 2:
            return n
    return 200                 # it never got away

picture = [[rounds(complex(x / 200 - 2.2, y / 200 - 1.2)) for x in range(640)] for y in range(480)]
plt.imshow(picture, cmap="magma_r")
plt.savefig("3_mandelbrot.png", dpi=150)
