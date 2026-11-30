# R150：一般 u=0 的三个 mean 二次头公共零面整闭与两张首一图覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论。** 在同一原三邻、原 m 非零、完整活动 K4、一般 u=0 图中，三个完整内部 mean 的二次头不存在公共原零面。更准确地，若
$$
\mathfrak h=4n\beta-c,\qquad
A_2=c\beta(\beta-1)-2nRz,
$$
则在原单位局部化中有
$$
\boxed{1\in(I_{\rm original},u,\mathfrak h,A_2).}
\tag{1}
$$
因此整个 u0 原图由 \(\mathfrak h\ne0\) 与 \(A_2\ne0\) 两张真正首一 b 二次图覆盖。这里只支付二生成元理想，不支付任一单头为全局单位。

证明使用真实 \(P_D,N_D\)、完整前两条 mean 和已刊普通恢复。没有调用 uα0 的新程序结果，也不预设 alpha 或 beta 为单位。全文为纯手推证明，数学程序执行0次。

## 1. 原来源、定义和必须保留的恢复误差

引用：

- [一般 n 非零完整原矩阵与首一 D 二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [u0 三条完整原 mean、九系数与保头线性来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，式(3)–(4)、(10)–(16)、(21)–(25)；
- [整个零权和面的普通穷尽及一般 Delta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-zero-weight-sum-exclusion-and-global-delta-units.md)。

记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n=1+2d,\quad
a=-\frac d{2n}.
$$
本篇仅使用已经付款的 \(n,d,R,z,\Delta\) 以及 u0 上的 \(Q,\kappa\)。后两者来自原
$$
d\Delta-4nQ\kappa=\frac{8n}{R}(N_D-dP_D);
\tag{2}
$$
所以在 u0 原商中 \(Q\kappa=d\Delta/(4n)\) 为单位。这里
$$
Q=\frac R4[z+2\alpha(n\alpha+\beta)],\qquad
\kappa=c\alpha-4nz,
$$
$$
\Delta=dc\alpha^2-8dnz\alpha
+z[2n\beta^2-c\beta+c/2]+4n^2z^2.
\tag{3}
$$
\(\kappa\) 是实际 D 三列的中心量，不是另取的代数根。

先沿已刊原恢复
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn},\qquad
J-\beta b-\omega=\frac{E_D}{R},
$$
$$
\omega=\frac z2+\alpha(Rn\alpha+R\beta-d^2/n)
\tag{4}
$$
书写系数。所有后继式与恢复前原式的差，均由有限 \(\lambda,J\) 差商乘(4)回填；这些差商不是对未知头作逆。

完整 mean 仍为
$$
\mathcal M_0=\tau_\triangle\mathscr E-3dE_D,\qquad
\mathcal M_1=\tau_\triangle(v\mathscr E)/R,
$$
$$
\mathcal M_2=
[\tau_\triangle((e+2zn)\mathscr E)-2zndE_D]/R.
\tag{5}
$$
写 \(\mathcal M_i=A_i b^2+B_i b+C_i\)。其三个二次头准确是
$$
A_0=2(4n\beta-2n-1)(4n\beta-c),\qquad
A_1=(2\beta-1)(4n\beta-c),
$$
$$
A_2=c\beta(\beta-1)-2nRz.
\tag{6}
$$
从而有无需任何新逆的普通身份
$$
\boxed{A_0-4nA_1=-2\mathfrak h.}
\tag{7}
$$
反向 \(A_0,A_1\) 都是 \(\mathfrak h\) 的普通倍数，所以
\((A_0,A_1,A_2)=(\mathfrak h,A_2)\)。

## 2. 公共头面上的精确 beta、z 恢复；c 只是条件单位

以下令
$$
\mathcal J=(I_{\rm original},u,\mathfrak h,A_2)
$$
而不先约化它。定义
$$
\beta_*=\frac c{4n},\qquad
z_*=-\frac{3c^2}{32n^3},
$$
$$
\delta_\beta=\beta-\beta_*=\frac{\mathfrak h}{4n},\qquad
\delta_z=z-z_*.
$$
完整普通差式为
$$
\boxed{
\delta_z=
\frac{c(\beta+\beta_*-1)}{8n^2R}\mathfrak h
-\frac{A_2}{2nR}.}
\tag{8}
$$
它来自
\(A_2=c(\beta-\beta_*)(\beta+\beta_*-1)-2nR(z-z_*)\)。
所有分母都是原 \(n,R\) 单位。

c 的付款尤其简单。令
$$
B_c=\frac{\beta(\beta-1)}{2nRz},\qquad
H_c=\frac{A_2}{2nRz}.
$$
直接有
$$
\boxed{cB_c=1+H_c.}
\tag{9}
$$
因此 c 在 \(\mathcal J\) 商中是真单位；\(B_c\) 是其明确普通逆代表。没有从 \(z_* \ne0\) 的点集语言倒推，没有把 c 付款搬到一般 u0。

后文为阅读方便可写 c 的逆，但最后第6节完全使用 \(B_c\)、原单位及(9)消掉这一条件逆，保全部厚度。

## 3. 真实 PD 与原 kappa 支付 alpha 恢复

真正 D 三次节点是
$$
\mathcal F:=-2nz^2+z(3d\alpha+3\beta^2-3\beta/2)
+d\alpha^2(2n\alpha+3\beta)
=-4P_D/R.
\tag{10}
$$
在 \(\beta_*,z_*\) 处，置
$$
x=\frac{8n^2\alpha}{3c},\qquad
K=\frac{27dc^3}{256n^5}.
$$
完整恒等式为
$$
\boxed{
\mathcal F(\alpha,\beta_*,z_*)=K(x+1)^2(x-1).}
\tag{11}
$$
例如三个部分分别给 \(K(x^3+x^2)\)、\(-Kx\)、\(-K\)，没有少掉常数项。

同时
$$
\kappa_*:=c\alpha-4nz_*=
\frac{3c^2}{8n^2}(x+1)=\kappa+4n\delta_z.
\tag{12}
$$
原 \(\kappa\) 已是 u0 单位，故在公共头商中 \(x+1\) 为单位。这里不使用 alpha 单位；由(10)–(12)才得到 \(x-1=0\)。

为给出完全不含 \(x+1\) 逆的 ordinary 版本，定义
$$
\alpha_*=\frac{3c}{8n^2},\qquad \chi=\alpha-\alpha_*,
$$
$$
D_\beta=3z(\beta+\beta_*-1/2)+3d\alpha^2,
$$
$$
D_z=-2n(z+z_*)+3d\alpha+3\beta_*^2-3\beta_*/2.
$$
准确差式是
$$
\mathcal F-\mathcal F(\alpha,\beta_*,z_*)
=D_\beta\delta_\beta+D_z\delta_z.
$$
而(11)清 c 后等价于
$$
c^2\mathcal F(\alpha,\beta_*,z_*)=2dn\kappa_*^2\chi.
$$
所以有完整普通恒等式
$$
\boxed{
\begin{aligned}
2dn\kappa^2\chi={}&
c^2\mathcal F-c^2D_\beta\delta_\beta-c^2D_z\delta_z\\
&-16dn^2\delta_z(\kappa+2n\delta_z)\chi .
\end{aligned}}
\tag{13}
$$
(13)左系数是原单位。右边每项都有原 \(P_D\)、\(\mathfrak h\) 或 \(A_2\) 标签。系数中可以含 \(\chi\)，但没有除它；因此这就是 \(\chi\in\mathcal J\) 的 ordinary 表达式，保持非约化商全部厚度。

## 4. 真实 ND 得到 E=6d^2−1

记
$$
\nu=d\Delta-4nQ\kappa,\qquad
\mathcal E=6d^2-1.
$$
在 \((\alpha_*,\beta_*,z_*)\) 的完整值为
$$
Q_*=\frac{3Rc^2}{32n^3},\qquad
\kappa_*=\frac{3c^2}{4n^2},\qquad
\Delta_*=\frac{9dc^3}{16n^4}.
$$
所以
$$
\boxed{
\nu_*=\frac{9c^3}{32n^4}(2d^2-Rc)
=\frac{9c^3}{32n^4}\mathcal E.}
\tag{14}
$$
这里 \(Rc=1-4d^2\)，常数项为 \(-1\)，不是 \(+1\)。

给足恢复误差。按依次 beta、z、alpha 的固定顺序，令 \(U_\beta,U_z,U_\alpha\) 是 \(\nu\) 的多项式有限差商，使
$$
\nu-\nu_*=
U_\beta\delta_\beta+U_z\delta_z+U_\alpha\chi.
\tag{15}
$$
每个 \(U\) 的定义是有限幂和，例如
\((X^j-Y^j)/(X-Y)=\sum_{i=0}^{j-1}X^{j-1-i}Y^i\)；
没有对差值取逆。式(3)已经给出 \(\nu\) 的完整原多项式，因此(15)指定了唯一固定回填，不是未付的新源。

令
$$
P_\nu=\nu-U_\beta\delta_\beta-U_z\delta_z-U_\alpha\chi.
$$
由(2)、(8)、(13)，\(P_\nu\in\mathcal J\)，并且(14)是
\(P_\nu=9c^3\mathcal E/(32n^4)\)。

若只在商中看，c 单位立即付 \(\mathcal E\)。完整 ordinary 公式则由(9)给
$$
\boxed{
\mathcal E=
\frac{32n^4}{9}B_c^3P_\nu
-H_c\,\mathcal E(3+3H_c+H_c^2).}
\tag{16}
$$
因为 \(c^3B_c^3=(1+H_c)^3\)。式(16)只含原单位分母和 \(\mathcal J\) 来源，完全不需要新的 c 逆。

## 5. 完整 M0、M1 的精确 E 误差

在本节，星号只表示将 \(\alpha,\beta,z\) 换成 \(\alpha_*,\beta_*,z_*\)，**内部自由坐标 b 保持不动**。各原式与星号式之差均有(8)、(13)、(15)同样的有限差商回填；原 \(\lambda,J\) 差另由(4)回填。

令
$$
W=6-3d-42d^2=-(1+3d)-7\mathcal E.
$$
由原 \(\omega\) 得
$$
\boxed{\omega_*=\frac{cW}{32n^3}
=-\frac{c(1+3d)}{32n^3}-\frac{7c}{32n^3}\mathcal E.}
\tag{17}
$$
\(\mathfrak h=0\) 恰使 \(A_0^*=A_1^*=0\)，因此两条完整原 mean 均成为线性 b 式。直接从已刊全部系数展开，有以下**精确**恒等式，不只是约化点值：
$$
\boxed{
B_0^*=\frac{Rc}{n^2}
+\frac{4Rc}{n^2}\mathcal E,}
$$
$$
\boxed{
C_0^*=\frac{c^2(18d-5)}{16n^4}
+\frac{c^2(156d^2+24d-23)}{16n^4}\mathcal E,}
\tag{18}
$$
$$
\boxed{
B_1^*=-\frac{cd}{n^3}
+\frac{c(3-14d)}{8n^3}\mathcal E,}
$$
$$
\boxed{
C_1^*=\frac{c(1+7d)}{64n^5}
+\frac{c(300d^3+192d^2-23d-17)}{64n^5}\mathcal E.}
\tag{19}
$$

为使两个较长常数项可直接核对，原展开分别是
$$
C_0^*=\frac{c^2}{32n^4}
[W^2+2RdW+3dR^2(4-5d)],
$$
且括号准确等于
$$
36d-10+(6d^2-1)(312d^2+48d-46).
\tag{20}
$$
另外
$$
C_1^*=\frac c{128n^5}
[36+60d-588d^2-876d^3+2304d^4+3600d^5],
$$
其中方括号准确为
$$
2+14d+(6d^2-1)(600d^3+384d^2-46d-34).
\tag{21}
$$
所以(18)–(19)没有利用某个选定二次根，也未把普通 trace 换成加权迹。

## 6. 原 mean 的最后普通常数返回

定义
$$
b_*=\frac{c(5-18d)}{16Rn^2},\qquad \delta_b=b-b_*,
$$
$$
T_0=\frac{4Rc}{n^2}b
+\frac{c^2(156d^2+24d-23)}{16n^4}.
$$
(18)逐字给
$$
\boxed{\mathcal M_0^*=\frac{Rc}{n^2}\delta_b+\mathcal E T_0.}
\tag{22}
$$
这只用已付的原完整 M0，不预先除一个未知线性头。用(9)可直接写出
$$
\boxed{
\delta_b=\frac{n^2B_c}{R}
(\mathcal M_0^*-\mathcal E T_0)-H_c\delta_b.}
\tag{23}
$$
因此 \(\delta_b\in\mathcal J\)，仍只使用旧单位分母。

再令
$$
\mathcal T=9d+4,
$$
$$
T_1=
\frac{c(3-14d)}{8n^3}b
+\frac{c(300d^3+192d^2-23d-17)}{64n^5}
+\frac{c(3+24d)}{64Rn^5}.
$$
完整(19)与 \(b_*\) 的代入给
$$
\boxed{
\mathcal M_1^*=
-\frac{cd}{n^3}\delta_b+\frac{c}{64Rn^5}\mathcal T
+\mathcal E T_1.}
\tag{24}
$$
所用短多项式恒等式为
$$
-4cd(5-18d)+R(1+7d)
=(9d+4)+(3+24d)(6d^2-1).
$$
所以普通地
$$
\boxed{
\mathcal T=
64Rn^5B_c\left[
\mathcal M_1^*+\frac{cd}{n^3}\delta_b-\mathcal E T_1
\right]-H_c\mathcal T.}
\tag{25}
$$
式(25)准确付 \(\mathcal T\in\mathcal J\)。

最后是非零整数恒等式
$$
\boxed{
15=81(6d^2-1)-(54d-24)(9d+4)
=81\mathcal E-(54d-24)\mathcal T.}
\tag{26}
$$
把(25)、(23)、(16)、(13)、(8)、(2)、(4)依次回填，就是常数15的完整 ordinary 原组合。除15是 QQ 中数值单位。因此(1)成立。没有仅证明约化零点为空，也没有漏掉任何幂零厚度。

## 7. 两张真正首一二次图的全覆盖

由(1)，原 u0 商中二生成元理想 \((\mathfrak h,A_2)\) 为整个环。这只给
$$
D(\mathfrak h)\cup D(A_2)=\text{整个原 u0 图}.
$$
在第一张图，才使用真实单位 \(\mathfrak h\)，定义
$$
\boxed{
q_{\mathfrak h}
=\frac{\mathcal M_0-4n\mathcal M_1}{-2\mathfrak h}
=b^2+\frac{B_0-4nB_1}{-2\mathfrak h}b
+\frac{C_0-4nC_1}{-2\mathfrak h}.}
\tag{27}
$$
其原来源就是(5)的完整组合，首项由(7)支付。

在第二张图，才使用真实单位 \(A_2\)，定义
$$
\boxed{
q_2=\mathcal M_2/A_2
=b^2+(B_2/A_2)b+C_2/A_2.}
\tag{28}
$$
它保留完整第三 mean 的 D 点误差。

两个式子都没有选根或倒共轭 norm；原系数余面全部保留。本篇不说 \(\mathfrak h\) 或 \(A_2\) 单独为全局单位，不删除任一头零纤维，也不称一般 u0 排空。新的结论是一个完整普通两图覆盖，可供后继真实原有限呈示使用。
