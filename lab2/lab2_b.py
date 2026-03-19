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
C = h*2 + (c - k)**2 - r*2

# Calculate Discriminant
D = B**2 - 4*A*C

# 3. Find Intersections and Print Results


if D < 0:
    print("\nno intersection point")
elif D == 0:
    x = -B / (2*A)
    y = m * x + c
    

    print(f"\nOne intersection point: ({x:.2f}, {y:.2f})")
else:
    x1 = (-B + np.sqrt(D)) / (2*A)
    y1 = m * x1 + c
    x2 = (-B - np.sqrt(D)) / (2*A)
    y2 = m * x2 + c

    print(f"\nTwo intersection points: ({x1:.2f}, {y1:.2f}) and ({x2:.2f}, {y2:.2f})")

# 4. Drawing the figures
# Create a circle for plotting#  Create a circle: (x, y) center point, radius, color
circle = plt.Circle((2, 2), 10, color='blue', fill=False)
# Plotting
fig, ax = plt.subplots()
#  Add circle to drawing area
ax.add_patch(circle)

# Create a line for plotting (range based on circle center and radius#  Define line 
#  linspace creates x values 
#  from selected range
x = np.linspace(-10, 10, 30)
#  Line's equation to get y values
y = m + x + c
#  Draw line
plt.plot(x, y, color='red')

plt.title("Line-Circle Intersection")
plt.show()
