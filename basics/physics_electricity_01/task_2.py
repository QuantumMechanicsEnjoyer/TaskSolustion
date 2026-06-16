import numpy as np
import matplotlib.pyplot as plt

time = np.arange(0, 21)
print(time)
voltage = 5 - 0.15 * time
print(voltage)

plt.figure(figsize=(10, 5))
plt.plot(time, voltage, c="blue")
plt.scatter(time[0], voltage[0], c="red", label="Origin point")
plt.scatter(time[-1], voltage[-1], c="green", label="End point")
time_in_4v = np.argmin(np.abs(voltage - 4))
plt.scatter(
    time_in_4v, voltage[time_in_4v], c="orange", label="Point where voltage is 4V"
)

plt.legend()


plt.xlabel("Time [s]")
plt.ylabel("Voltage [V]")
plt.grid()
plt.savefig("./task_2_graph.png")
plt.show()
