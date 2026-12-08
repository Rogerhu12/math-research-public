[回到本历史文稿的完整目录](gaps-archive-2026-12-04-through-the-two-moving-flat-marks.md)

## 两种不要求从旋转参考连续变到新初态的整体机制

**静态极限。** 固定同一标记环面、含宏幅见证的真带、材料圆作用 $P_h$（$h\in\mathbb R/\mathbb Z$），使其在带上给出所需相移。设存在嵌入 $X_n$，在统一材料图和刚体规范下有 $C^2$ 收敛子列（例如统一 $C^{2,\alpha}$ 界），最小切向奇异值统一正。要求真带和至少一个全程随刚体搬运的标记开盘保留，宏幅及 $\operatorname{reach}(X_n)-0.1D_n$ 有统一正余量，其中 $D_n=\operatorname{diam}X_n(M)$。若各 $g_n=X_n^*e$ 精确保持 $P_{1/n}$，则对任意 $h$ 取 $k_n/n\to h$，由 $P_{k_n/n}^*g_n=g_n$ 得 $P_h^*g=g$，$g=X^*e$。近似版也成立：若 $(1-\varepsilon_n)g_n\le P_{1/n}^*g_n\le(1+\varepsilon_n)g_n$ 且 $n\varepsilon_n\to0$，迭代至多 $n$ 次的两边因子均趋于一。对于单个载体，精确保持一个固定无理相位已因稠密性给出全部相位等距。小的一步误差自身不能保证这一结论。

上述极限不另欠嵌入性引理。设 $X_n\to X$ 于 $C^2$，$dX$ 满秩，所有像的 reach $\ge\rho>0$。每个 $X_n$ 满足 $|\nu_n(p)\cdot(X_n(q)-X_n(p))|\le |X_n(q)-X_n(p)|^2/(2\rho)$。若不同 $p,q$ 在极限映到一点，将该式先沿 $n$ 取极限，再令 $q$ 沿任一切向微动，得到两处切平面相同。在 $p,q$ 的互不相交小邻域内，由逆函数定理，两张 $X_n$ 曲面片在这个共同平面上的投影都覆盖重合点的投影。取投影相同的两点，它们是相距 $d_n>0$ 的不同像点，$d_n\to0$，连线平行于公共法向 $\nu$。同一不等式给 $d_n\ge2\rho|\nu_n\cdot\nu|\to2\rho$，矛盾。故极限是嵌入，原不等式逐对传到极限，再用 Federer 判据得 reach $\ge\rho$。比值有统一余量时可在 $D_n\to D$ 后应用。在取极限之后才实施一盘小修改，可免标记消失于极限。[Federer, *Curvature Measures*, Thm. 4.18](https://doi.org/10.1090/S0002-9947-1959-0110078-1) · [五标定理](results/five-transported-marks-on-two-screws-separate-moving-registered-images.md)

同一紧性思想也可用于全补域泛函，须同时给出调和坐标不退化、真实边界通量和标号匹配，以及完整残差趋零。**现有结果没有构造满足上述统一约束的竞争列，也没有证明残差下确界为零。** 不同 $n$ 有不同 $g_n$ 只能用于证明一个极限解存在；题面的数值加密要在选定该解的固定度量后另做。直接在固定 $g$ 的真实嵌入路径空间求解同样可行。[全补域零判据](results/whole-complement-harmonic-log-density-variance-and-the-clamped-physical-shape-adjoint.md)

**一次材料返回。** 设固定 $g$ 的真实闭面路径 $B_s$，$0\le s\le1$，满足 $B_1=A\circ B_0\circ\phi$，其中 $A\in{\rm E}(3)$，$\phi$ 是 $g$ 的等距自同构，可属于有限群。把第 $j$ 段定义为 $A^j\circ B_s\circ\phi^j$，各段逐材料完全吻合，关于时间在 $C^2$ 拓扑中连续。每一段的 reach、未标记形变以及固定 $g$ 的相对 Gram 上界都与首段相同。若首段已出现非全等像，且某个 $\phi^k$ 在 $B_0$ 上的材料配准下界达到 $0.3D$，即得到宏幅。这里仍缺一次确切返回及其末端恒等式；普通闭回路取 $\phi={\rm id}$ 时不累积。

有一个在搜索前可检验的全局约束。沿一条精确等距且 $C^2$ 连续的嵌入路径，在任何 $K_g>0$ 的固定材料点，外法向二形始终定号，符号无法改变。返回中的环境等距把有界侧和外法向一起搬运，故 $\phi$ 必须保持这些点的二形符号。邻题 R1058 给了直接反例：一对同一 $g$ 的闭环面有宏观握持位移且整像非全等，但指定正曲率材料点的二形翻号，因而不能由这种路径相连。只把离散等距端点换成相反的凹凸凹痕，无法构造所需返回。[R1058 的两个确切端点与定号检验](../visible-flex-larger-amplitude/results/R1058-two-exact-noncongruent-macroscopic-ends-and-the-sharp-round-radial-interpolation-bound.md)

