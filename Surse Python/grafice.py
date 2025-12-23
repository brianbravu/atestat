import matplotlib.pyplot as plt
import numpy as np

# plt.plot([1,2,3,4],[1,2,3,4])
# axa_ox=range(20) # 0..19
x = np.arange(0.0, 20.0, 1)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = (x - 5) / (x - 2)

plt.subplot(131)  # 1 = o linie   3 = coloane   1 = prima figura
plt.xlabel("Abscisa")
plt.ylabel("Ordonata")
plt.title("Functia sinus")
plt.plot(x, y1, "r^")
plt.bar(x, y1)

plt.subplot(132)
plt.xlabel("Abscisa")
plt.ylabel("Ordonata")
plt.title("Functia cosinus")
plt.plot(x, y2, "b-.")
plt.bar(x, y2)

plt.subplot(133)
plt.xlabel("Abscisa")
plt.ylabel("Ordonata")
plt.title("Functia (x-5)/(x-2)")
plt.plot(x, y3, "gs")
plt.bar(x, y3)

plt.axis([0, 20, -5, 5])

""" culori:
    'b' 'r' 'g' 'c' (cyan) 'm' (magenta) 'k' (black) 'y' 'w'

    tip linie
    '-' (solid line) '--' (dashed)  '-.' (dash-dot)
    ':'  (dotted) '^' (triangle) 's' (square)
"""
plt.show()
