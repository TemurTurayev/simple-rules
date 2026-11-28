# Rule 4: fish multiply and get eaten; sharks multiply when they eat and die off when they do not.
import matplotlib.pyplot as plt

a, b, c, d = 1.0, 1.0, 1.0, 1.0
F, S, dt = 2.2, 0.4, 0.002     # many fish, few sharks
fish, sharks = [], []
for step in range(14000):
    dF = a * F - b * F * S
    dS = c * F * S - d * S
    F += dF * dt
    S += dS * dt
    fish.append(F)
    sharks.append(S)

plt.plot(fish, label="fish")
plt.plot(sharks, label="sharks")
plt.legend()
plt.savefig("4_fish_sharks.png", dpi=150)
