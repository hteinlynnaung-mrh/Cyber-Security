# DoS / DDoS Attack Simulation
# Educational Traffic Simulation

import numpy as np                  # numpy version 1.24.4
import matplotlib.pyplot as plt     # matplotlib version 3.7.5

# 1. Simulation Configuration
SIMULATION_TIME = 60
TIME_STEP = 1

SERVER_CAPACITY = 120
LEGITIMATE_RATE = 40

NUM_ATTACK_SOURCES = 5
ATTACK_RATE_PER_SOURCE = 30

# 2. Time Configuration
time = np.arange(0, SIMULATION_TIME, TIME_STEP)

# 3. Initialize Data
legitimate_requests = np.zeros(len(time))
attack_requests = np.zeros(len(time))
total_requests = np.zeros(len(time))

processed_requests = np.zeros(len(time))
dropped_requests = np.zeros(len(time))

server_utilization = np.zeros(len(time))

# 4. Simulation
for i, t in enumerate(time):

    # Legitimate user traffic
    legitimate_requests[i] = LEGITIMATE_RATE

    # Simulated attack traffic
    if t < 15:
        attack_requests[i] = 0

    elif t < 30:
        # Single-source DoS scenario
        attack_requests[i] = ATTACK_RATE_PER_SOURCE

    else:
        # Distributed DDoS scenario
        attack_requests[i] = (
            NUM_ATTACK_SOURCES * ATTACK_RATE_PER_SOURCE
        )

    # Total incoming requests
    total_requests[i] = (
        legitimate_requests[i] +
        attack_requests[i]
    )

    # Server processing capacity
    processed_requests[i] = min(
        total_requests[i],
        SERVER_CAPACITY
    )

    # Requests exceeding capacity
    dropped_requests[i] = max(
        0,
        total_requests[i] - SERVER_CAPACITY
    )

    # Server utilization
    server_utilization[i] = (
        processed_requests[i] /
        SERVER_CAPACITY
    ) * 100


# 5. Display Statistical Results
print("====================================")
print("DoS / DDoS SIMULATION RESULTS")
print("====================================")

print("Server Capacity:", SERVER_CAPACITY,"requests/sec")

print("Average Legitimate Traffic:",np.mean(legitimate_requests))

print("Maximum Incoming Traffic:",np.max(total_requests))

print("Maximum Server Utilization:",np.max(server_utilization), "%")

print("Total Dropped Requests:",np.sum(dropped_requests))

print("====================================")

# 6. Visualization
fig, axes = plt.subplots(3, 1, figsize=(12, 11))

# Graph 1: Traffic Rate
axes[0].plot(
    time, legitimate_requests,
    label="Legitimate Traffic",
    color="green", linewidth=2
)

axes[0].plot(
    time, attack_requests,
    label="Simulated Attack Traffic",
    color="red", linewidth=2
)

axes[0].plot(
    time, total_requests,
    label="Total Incoming Traffic",
    color="blue", linewidth=2
)

axes[0].axhline(
    SERVER_CAPACITY,
    color="black",
    linestyle="--",
    label="Server Capacity"
)

axes[0].set_title("Network Traffic Analysis")
axes[0].set_ylabel("Requests / Second")
axes[0].legend()
axes[0].grid(True, alpha=0.3)


# Graph 2: Server Utilization
axes[1].plot(
    time, server_utilization,
    color="purple",
    linewidth=2
)

axes[1].axhline(
    100,
    color="red",
    linestyle="--",
    label="Maximum Capacity"
)

axes[1].set_title("Server Utilization")
axes[1].set_ylabel("Utilization (%)")
axes[1].set_ylim(0, 120)
axes[1].legend()
axes[1].grid(True, alpha=0.3)


# Graph 3: Dropped Requests
axes[2].plot(
    time, dropped_requests,
    color="orange",
    linewidth=2
)

axes[2].fill_between(
    time, dropped_requests,
    color="orange", alpha=0.2
)

axes[2].set_title("Requests Exceeding Server Capacity")
axes[2].set_xlabel("Simulation Time (Seconds)")
axes[2].set_ylabel("Requests / Second")
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
