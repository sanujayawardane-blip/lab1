# ------------------------------------------------------------
# AI Tool Used: ChatGPT (OpenAI)
#
# Prompt(s) Used:
# "Implement a Python program that computes and plots the
# intersection between a circle and a line as described in Lab 2b.
# The program should ask for user input, calculate intersection
# points using mathematical substitution, print the result, and
# visualize the circle, line, and intersection points using matplotlib."
# ------------------------------------------------------------

import matplotlib.pyplot as plt
import numpy as np

# 1. Input parameters
print("Circle Parameters:")
h = float(input("Enter center x-coordinate (h): "))
k = float(input("Enter center y-coordinate (k): "))
r = float(input("Enter radius (r): "))

print("\nLine Parameters (y = mx + c):")
m = float(input("Enter slope (m): "))
c = float(input("Enter y-intercept (c): "))

# 2. Mathematical Logic (Substitution into circle equation)
A = 1 + m**2
B = -2*h + 2*m*(c - k)
C = h**2 + (c - k)**2 - r**2

# Calculate Discriminant
D = B**2 - 4*A*C

# 3. Find Intersections and Print Results
intersections_x = []
intersections_y = []

if D < 0:
    print("\nNo intersection point")
elif D == 0:
    x = -B / (2*A)
    y = m * x + c
    intersections_x.append(x)
    intersections_y.append(y)
    print(f"\nOne intersection point: ({x:.2f}, {y:.2f})")
else:
    x1 = (-B + np.sqrt(D)) / (2*A)
    y1 = m * x1 + c
    x2 = (-B - np.sqrt(D)) / (2*A)
    y2 = m * x2 + c
    intersections_x.extend([x1, x2])
    intersections_y.extend([y1, y2])
    print(f"\nTwo intersection points: ({x1:.2f}, {y1:.2f}) and ({x2:.2f}, {y2:.2f})")

# 4. Drawing the figures
# Create a circle for plotting
theta = np.linspace(0, 2*np.pi, 100)
circle_x = h + r * np.cos(theta)
circle_y = k + r * np.sin(theta)

# Create a line for plotting
line_x_vals = np.array([h - r - 2, h + r + 2])
line_y_vals = m * line_x_vals + c

# Plotting
plt.figure(figsize=(8, 8))
plt.plot(circle_x, circle_y, label='Circle')
plt.plot(line_x_vals, line_y_vals, label='Line')

# Plot intersection points if they exist
if intersections_x:
    plt.scatter(intersections_x, intersections_y, color='red', zorder=5, label='Intersections')

plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.grid(True, linestyle='--')
plt.gca().set_aspect('equal', adjustable='box')
plt.legend()
plt.title("Line-Circle Intersection")
plt.show()







