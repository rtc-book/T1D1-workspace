# The root locus example from section 7.2 of the book.
# Run each cell with Run Cell (or Shift+Enter); the plot opens in the Interactive Window.

# %% Load the packages
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# %% The plant: G(s) = 1 / (s^3 + 9 s^2 + 26 s + 24)
G = ct.tf([1], [1, 9, 26, 24])

# %% The root locus
# Click a branch of the locus to see the gain K and the damping ratio at that point in the title.
ct.root_locus_plot(G)
plt.show()
