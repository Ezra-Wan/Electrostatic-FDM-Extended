import numpy as np


def solve_laplace(grid_size=50, tolerance=1e-4, max_iter=10000):
    """
    使用 Jacobi 简单迭代法求解二维静电场拉普拉斯方程。

    边界条件：
    上边界 phi = 100 V
    左边界、右边界、下边界 phi = 0 V
    """

    phi = np.zeros((grid_size, grid_size), dtype=float)

    # 设置边界条件
    phi[-1, :] = 100.0

    errors = []

    for _ in range(max_iter):
        old_phi = phi.copy()

        for i in range(1, grid_size - 1):
            for j in range(1, grid_size - 1):
                phi[i, j] = 0.25 * (
                    old_phi[i + 1, j]
                    + old_phi[i - 1, j]
                    + old_phi[i, j + 1]
                    + old_phi[i, j - 1]
                )

        max_error = np.max(np.abs(phi - old_phi))
        errors.append(max_error)

        if max_error < tolerance:
            break

    return phi, errors
