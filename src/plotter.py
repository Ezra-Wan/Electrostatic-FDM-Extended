import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D


def plot_potential(phi, save_path):
    plt.figure(figsize=(6, 5))
    plt.imshow(phi, origin="lower", cmap="jet")
    plt.colorbar(label="Potential / V")
    plt.title("Potential Distribution")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_convergence(errors, save_path):
    plt.figure(figsize=(6, 5))
    plt.semilogy(errors)
    plt.title("Convergence Curve")
    plt.xlabel("Iteration")
    plt.ylabel("Maximum Potential Change")
    plt.grid(True)
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_contour(phi, save_path):
    x = np.arange(phi.shape[1])
    y = np.arange(phi.shape[0])
    X, Y = np.meshgrid(x, y)

    plt.figure(figsize=(6, 5))
    contour = plt.contourf(X, Y, phi, levels=20, cmap="jet")
    plt.colorbar(contour, label="Potential / V")
    plt.contour(X, Y, phi, levels=20, colors="black", linewidths=0.5)
    plt.title("Equipotential Contours")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_surface(phi, save_path):
    x = np.arange(phi.shape[1])
    y = np.arange(phi.shape[0])
    X, Y = np.meshgrid(x, y)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, phi, cmap="jet")

    ax.set_title("3D Potential Surface")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("Potential / V")

    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close()
