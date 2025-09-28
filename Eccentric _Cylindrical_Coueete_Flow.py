import numpy as np
import matplotlib.pyplot as plt

# Parameters
R1 = 1.0               # Inner cylinder radius
R2 = 2.0               # Outer cylinder radius
Omega1 = 5.0           # Inner cylinder angular velocity
epsilon = 0.1          # Small eccentricity (offset)

# Create a grid of r and theta
theta = np.linspace(0, 2 * np.pi, 360)
r = np.linspace(R1, R2, 200)
R, THETA = np.meshgrid(r, theta)

# Analytical velocity (approximate solution)
u_theta = Omega1 * R1**2 * (1 / R - R / R2**2) + \
          epsilon * Omega1 * R1**2 * ((R**2 - R1**2) / (R * R2**2)) * np.cos(THETA)

# Convert to Cartesian for plotting
X = R * np.cos(THETA)
Y = R * np.sin(THETA)

# Plotting
plt.figure(figsize=(8, 6))
cp = plt.contourf(X, Y, u_theta, levels=100, cmap='viridis')
plt.colorbar(cp, label='Azimuthal Velocity $u_\\theta$')
plt.title('Azimuthal Velocity Profile (Eccentric Cylindrical Couette Flow)')
plt.xlabel('x')
plt.ylabel('y')
plt.gca().set_aspect('equal')
plt.grid(True)
plt.show()
