import numpy as np
import matplotlib.pyplot as plt

# Neuron parameters
V_rest = -70.0
V_reset = -75.0
V_thresh = -55.0
tau_m = 10.0
R = 10.0
t_ref = 2.0

# Time setup (0 to 200 ms)
dt = 0.1
times = np.arange(0, 200, dt)

# Run simulation
V = V_rest
ref_timer = 0.0
V_trace = []
spikes = []

for t in times:
    I = 2.0 if 30 <= t <= 170 else 0.0

    if ref_timer > 0:
        V = V_reset
        ref_timer -= dt
    else:
        V += ((V_rest - V) + R * I) * (dt / tau_m)

    if V >= V_thresh:
        V_trace.append(30.0)   # Draw spike peak
        spikes.append(t)
        V = V_reset
        ref_timer = t_ref
    else:
        V_trace.append(V)

# Plot results
plt.plot(times, V_trace)
plt.axhline(V_thresh, color="red", linestyle="--", label="Threshold")
plt.title(f"LIF Neuron ({len(spikes)} spikes)")
plt.xlabel("Time (ms)")
plt.ylabel("Voltage (mV)")
plt.legend()
plt.show()