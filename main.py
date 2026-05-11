import os

from src.solver import solve_laplace

from src.plotter import (
    plot_potential,
    plot_convergence,
    plot_contour,
    plot_surface
)


def main():
    os.makedirs("figures", exist_ok=True)

    grid_size = 50
    tolerance = 1e-4
    max_iter = 10000

    phi, errors = solve_laplace(
        grid_size=grid_size,
        tolerance=tolerance,
        max_iter=max_iter
    )

    plot_potential(phi, "figures/potential.png")
    plot_convergence(errors, "figures/convergence.png")
    plot_contour(phi, "figures/contour.png")
    plot_surface(phi, "figures/surface.png")

    print("扩展版计算完成！")
    print(f"网格规模：{grid_size} x {grid_size}")
    print(f"迭代次数：{len(errors)}")
    print(f"最终最大变化量：{errors[-1]:.6e}")
    print("已生成：potential.png, convergence.png, contour.png, surface.png")


if __name__ == "__main__":
    main()
