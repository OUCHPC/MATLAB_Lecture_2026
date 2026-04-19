import matplotlib.pyplot as plt
import numpy as np

# 2D Plot
x = np.linspace(0, 2*np.pi, 200)
plt.figure(figsize=(6, 4))
plt.plot(x, np.sin(x), "-r", linewidth=2, label="sin(x)")
plt.plot(x, np.cos(x), "--b", linewidth=2, label="cos(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Sine and Cosine Functions")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("matlab_plot_2d.pdf")

# 3D Plot
fig = plt.figure(figsize=(6, 4))
ax = fig.add_subplot(111, projection="3d")
X = np.arange(-5, 5, 0.25)
Y = np.arange(-5, 5, 0.25)
X, Y = np.meshgrid(X, Y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)
surf = ax.plot_surface(X, Y, Z, cmap="viridis", edgecolor="none")
plt.title("3D Surface Plot")
plt.tight_layout()
plt.savefig("matlab_plot_3d.pdf")

# Subplots
fig, axs = plt.subplots(2, 2, figsize=(6, 4))
x_line = np.linspace(0, 10, 100)
axs[0,0].plot(x_line, np.sin(x_line), "b-")
axs[0,0].set_title("Line Plot")
x_sc = np.random.rand(50); y_sc = np.random.rand(50); sizes = np.random.rand(50) * 100
axs[0,1].scatter(x_sc, y_sc, c=sizes, cmap="plasma", alpha=0.7)
axs[0,1].set_title("Scatter Plot")
axs[1,0].bar(["A", "B", "C", "D"], [3, 7, 2, 5], color="skyblue")
axs[1,0].set_title("Bar Chart")
axs[1,1].hist(np.random.randn(500), bins=15, color="orange", edgecolor="black")
axs[1,1].set_title("Histogram")
plt.tight_layout()
plt.savefig("matlab_plot_subplots.pdf")
