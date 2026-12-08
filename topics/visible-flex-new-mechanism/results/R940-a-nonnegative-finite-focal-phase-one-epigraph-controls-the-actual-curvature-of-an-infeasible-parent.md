# R940：不可行初物的有限焦 phase-I 仍有真实曲率含义

**类型：已证明。** 这是有限步局部几何不等式；单独不证明完整闭面的 reach，也不把有限采样当成连续检查。

## 1. 命题

在一个真实材料点，令 $F$ 为秩二的二喷，$G$ 为其第一基本形式。用固定于当前父物的 $G$ 正交化坐标表示，使父切向量矩阵为 $T$ 且 $TT^\top=I$。对一个真实有限场增量 $V$ 写
$$
\delta T=T A+n b^\top
$$
（依行列约定可同时转置 $A$，以下只用奇异值），并设 $\|A\|_F\le a_0<1$。令 $r>0$，允许真实半径增量满足 $0<r'=r+\delta r\le r_{\max}$。

采用[有限焦余项定理](R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md)的真实协变二阶增量、正权重及非负二次式 $\eta(V,\delta r)$。记该定理的两个父矩阵及其真实仿射首变为 $P_\pm$、$L_\pm(V,\delta r)$。**不要求父 $P_\pm$ 半正定。**

若给定 $e\ge0$ 且
$$
P_\pm+L_\pm(V,\delta r)-\eta(V,\delta r)I+eI\succeq0,
\tag{1}
$$
则新真实场满足
$$
G'\pm r'II'\succeq-eI,\qquad
r'|\kappa'_j|\le1+\frac{e}{(1-a_0)^2}\quad(j=1,2).
\tag{2}
$$
所有矩阵在同一父正交化材料坐标中书写。特别地，$e=0$ 给真实的两个局部焦不等式；若 $e>0$，式(2)明确量化尚未消去的焦缺口。

在有限组材料点上，若 $V$ 对控制系数仿射、$\delta r$ 对参数仿射，则以 $e$ 为目标的(1)、切向信赖域和二次余项 epigraph 是凸二阶锥问题。初始几何不可行不破坏这一凸性或曲率结论。

## 2. 证明

上述有限焦定理证明的是逐点矩阵下界
$$
G'\pm r'II'\succeq
P_\pm+L_\pm(V,\delta r)-\eta(V,\delta r)I.
\tag{3}
$$
其推导只用真实秩二父二喷、正常半径区间、$\|A\|<1$ 和二次余项；并没有使用 $P_\pm\succeq0$。将(1)代入(3)即得第一个结论。

新的切映射在父切平面上的投影为 $I+A$ 或其转置；法向分量贡献非负平方。因此对任何二维向量 $v$，
$$
v^\top G'v\ge |(I+A)v|^2
\ge(1-\|A\|_{\rm op})^2|v|^2
\ge(1-a_0)^2|v|^2.
\tag{4}
$$
以 $G'^{-1/2}$ 合同变换两个(2)的矩阵不等式：
$$
I\pm r'G'^{-1/2}II'G'^{-1/2}
\succeq-eG'^{-1}
\succeq-\frac{e}{(1-a_0)^2}I.
$$
取新真实形算子的两个特征向量，分别使用正负号，得到曲率估计。

余项可写成某个固定线性映射的平方范数
$\eta=\|Q(V,\delta r)\|^2$。引入每点标量 $\xi\ge\|Q(V,\delta r)\|^2$，并把(1)中的 $\eta$ 换成 $\xi$；用一个旋转二阶锥表示该 epigraph，用二维对称矩阵的 Lorentz 三元组表示两个半正定条件。剩余项均仿射，$\|A\|_F\le a_0$ 亦是二阶锥。证毕。

## 3. 对真实两圆盘实现的适用方式

新完整载体由两个 Cartesian 盘及完全保留的平柱组成。在盘内，三维 cardinal cubic B-spline 系数构成真正的 $C^2$ 函数；一个点每个坐标只用邻近16个系数。固定 quintic 领口函数乘上此真实函数，所有六个空间导数均按乘积规则计算。在开柱领上增量及所有二阶以下导数恒零。固定两轴系数镜像后，下盘取世界 $y$ 反射，整个物理增量仍仿射。

因此，每点16个系数、三个世界方向的48个局部列可直接组装全局稀疏矩阵；它们不需要独立插值一阶或二阶导数。实现另以任意实际系数方向逐项核对稀疏乘积与完整场的真实增量。原已拟合 n64 的父本身在要求半径下不满足焦不等式，所以必须如实保留 $e$；不能先称父可行再使用仅适用于可行起点的线搜索。

可复现源为
[r940_correct_the_true_closed_cartesian_disks_with_sparse_finite_focal_geometry.py](../scripts/r940_correct_the_true_closed_cartesian_disks_with_sparse_finite_focal_geometry.py)，初始commit \`5a8b1c350790c31367cff544b0d9b04e766fd9b5\`，blob \`0b4fd4f500abe3ef8a97bb7c171df1e67abc147d\`；配置
[20261208-correct-the-two-actual-C2-disks-with-sparse-finite-focal-geometry.json](../computations/20261208-correct-the-two-actual-C2-disks-with-sparse-finite-focal-geometry.json)，触发 \`2187936c91c392644d555125b44d64149928ae89\`。

两号球间隙、直径、支撑、真实三角面和完整场缺口另对每个有限试物重新计算。它们的有限点通过仍不等于连续正常管证书。此命题不给共同度量、不保证优化收敛，也不宣称已产生满足本题标准的族。
