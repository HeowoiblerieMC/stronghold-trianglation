import math

x1 = 80.009
z1 = 63.009
theta1 = 45

x2 = 200
z2 = 20
theta2 = 120

r1 = math.radians(theta1)
r2 = math.radians(theta2)

dx1 = -math.sin(r1)
dz1 = math.cos(r1)

dx2 = -math.sin(r2)
dz2 = math.cos(r2)

t = ((x2 - x1) * dz2 - (z2 - z1) * dx2) / (dx1 * dz2 - dz1 * dx2)

x = x1 + t * dx1
z = z1 + t * dz1

print(f"Stronghold: X={x:.2f}, Z={z:.2f}")

