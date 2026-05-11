# Electrostatic-FDM-Extended

本项目为“有限差分法求解静电场分布”的扩展研究版。

基础版仅实现教材例 3.7.1 中的 Jacobi 简单迭代、电位分布图和收敛曲线。

本扩展版在基础版的基础上增加：

- 电位伪彩图
- 等势线图
- 三维电位曲面图
- 收敛性分析图

## 数学模型

二维静电场满足拉普拉斯方程：

d2phi/dx2 + d2phi/dy2 = 0

有限差分格式为：

phi(i,j) = 1/4 * [phi(i+1,j) + phi(i-1,j) + phi(i,j+1) + phi(i,j-1)]

## 运行方法

conda activate electrostatic
python main.py

## 输出结果

程序运行后将在 figures 文件夹下生成：

- potential.png：电位分布伪彩图
- convergence.png：收敛曲线
- contour.png：等势线图
- surface.png：三维电位曲面图
