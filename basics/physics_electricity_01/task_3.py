import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

time = np.array([0, 4, 8, 12, 16, 20])
voltage = np.array([5, 4.42, 3.85, 3.21, 2.68, 2.02])


plt.figure(figsize=(10, 5))
plt.scatter(time, voltage, c="orange", label="Voltage over time")

cs = CubicSpline(time, voltage)

time_new = np.linspace(0, 20, 100)
voltage_new = cs(time_new)
plt.plot(time_new, voltage_new, c="blue", label="Cubic Spline Interpolation")
plt.legend()
plt.grid()
plt.xlabel("Time [s]")
plt.ylabel("Voltage [V]")
plt.savefig("./task_3_graph.png")
plt.show()

max_diff = np.max(np.abs(voltage_new - (5 - 0.15 * time_new)))
print(
    f"Maximum difference between the interpolation and the linear function: {max_diff:.4f} V"
)
