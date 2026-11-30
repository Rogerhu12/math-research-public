# 圆柱两端 37 维标记响应的无模型接口

`scripts/3f95_strong_99958_cylinder_energies.py` 提取[全标记能量矩阵与物理一变分](2026-11-29-3f95-strong-two-rim-energies-and-actual-capacity-repair.md)的公共积分接口。它复用实际登记的调和基、包含左右端互作用的参考 $H$、Cholesky 正规化、两种有符号物理应力。当对角参考只依赖 $s$，取 $p=\sqrt{e/g_{22}}$、$x(s)=\int_0^s p\,ds$、$\ell=x(L)$，可调用

```python
M = Cylinder(u, ds, p, x, ell, modes=(3,6,9,15,24,36,54,78,108))
data = M.matrices(E, F, G)
tests = M.probes(data)
rows = M.project(Xs, Xu, tests, factors)
```

$E,F,G$ 的尺寸为 $(n_s,n_u)$，$X_s,X_u$ 为相同整圈上的实际 Cartesian 切向量。两个物理径/角基对由 $factors[1,0]=(R_s,A)$、$factors[0,1]=(R,A_u)$ 给出，返回各真实系数的有符号梯度。一般 Jacobian 也可用 `M.covectors(Xs, Xu, probe)`，逐径块接受已包括积分权的物理协向量。`from_frozen(edges,L,target,order,angles,modes)` 可从原真实分片与正定原目标直接构造同一网；半扇镜射只在实际用户已证明且正确变换各 Cartesian 向量、$F$ 与左右两端完整模式时才可用于补全整圈。

`data["lower"]` 和 `data["upper"]` 是原参考白化标架中的 Dirichlet–Thomson 夹逼的数值积分，$\mathrm{lower}=\mathrm{dual}^{-1}$。固定探针下由 $1-v^T Uv$ 与 $2v^Tw-w^TQw-1$ 度量两种必要性违反，后者固定 $w=Q_{\rm parent}^{-1}v$。上侧与下侧应力均为负能量导，不把新位置仍固定的探针误当作重新选出的本征向量。这里原标量 \(g\)、运动、实际曲率/法管均由调用方给定。有限 Gauss/角向积分尚须另付连续积分误差才能成为严格 DtN 数值上下界。
