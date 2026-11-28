# Rule 5: a guest is in when more of his friends than his enemies are in; on a tie he stays as he was.
import numpy as np

rng = np.random.default_rng(1)
table = np.zeros((15, 15), dtype=int)                 # +1 for a friend, -1 for an enemy, 0 for a stranger
pairs = [(i, j) for i in range(15) for j in range(i + 1, 15)]
picked = rng.choice(len(pairs), 20, replace=False)
for n, k in enumerate(picked):
    i, j = pairs[k]
    table[i, j] = table[j, i] = 1 if n < 10 else -1   # 10 friendships, 10 feuds

who_is_in = (np.arange(32768)[:, None] >> np.arange(15)) & 1      # every party you could start with
for minute in range(40):
    score = who_is_in @ table
    who_is_in = np.where(score > 0, 1, np.where(score < 0, 0, who_is_in))

print(len({tuple(party) for party in who_is_in}), "final states out of 32768 starting parties")
