"""
AI TOOL USED:
ChatGPT (OpenAI)

PROMPT USED:
"Verify and finalize a Python program that simulates a cashier queue.
The program should ask for the number of simulation rounds (100–1000),
validate the range, run the simulation, and plot total customers,
longest queue, and idle time as three bars per round using matplotlib."
"""

import random
import numpy as np
import matplotlib.pyplot as plt

rounds = int(input("Enter number of simulation rounds (100-1000): "))

if rounds < 100 or rounds > 1000:
    print("Number of rounds out of range. Closing program.")
    quit()

total_customers = np.zeros(rounds)
longest_queue = np.zeros(rounds)
idle_time = np.zeros(rounds)

simulation_time = 100
arrival_prob = 0.5
service_prob = 0.6

r = 0
while r < rounds:
    queue = 0
    max_queue = 0
    idle = 0
    customers = 0

    t = 0
    while t < simulation_time:
        if random.random() < arrival_prob:
            queue = queue + 1
            customers = customers + 1

        if queue > 0:
            if random.random() < service_prob:
                queue = queue - 1
        else:
            idle = idle + 1

        if queue > max_queue:
            max_queue = queue

        t = t + 1

    total_customers[r] = customers
    longest_queue[r] = max_queue
    idle_time[r] = idle

    r = r + 1

x = np.arange(1, rounds + 1)
width = 0.2

plt.figure(figsize=(12, 6))
plt.bar(x, total_customers, width=width, color='green', label='Total Customers')
plt.bar(x + width, longest_queue, width=width, color='blue', label='Longest Queue')
plt.bar(x + 2 * width, idle_time, width=width, color='red', label='Idle Time')

plt.xlabel("Simulation Round")
plt.ylabel("Value")
plt.title("Cashier Queue Simulation Results")
plt.legend()
plt.show()
