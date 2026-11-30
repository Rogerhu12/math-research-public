# R1466 原范数圆在同一真实分母的非平凡谱与短乘积

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明下述范数圆的短增广关系和谱下界；未排除原完幂。**

沿 [R1465](R1465-original-torsion-factor-height-gap-and-faithful-Cartan-spectrum.md) 的四个 $d$、原同指标 $B_p(G_d)=Z^p>1$、$E_0,K_0,D,A,P,V_v$ 及规范虚单位 $u_v=(A-X(V_v))/(2-X(V_v))$。$u_v=u_{-v}$；本篇的圆积**按全部非零 $v\in\mathbf F_{p^2}$**，所以每对正负计二。置
$$
 \mathcal A_t=\prod_{v^{p+1}=t}u_v\qquad(t\in \mathbf F_p^\times),\qquad M=p-1 .
$$
在 $D^\times/D^{\times p}$ 中令 $\mathcal M$ 为这些类的张成。对 $M$ 的任何素因子 $l$，$\mathcal M$ 至少有 $\gg_d\log p$ 个不同的实际范数角色，其阶的 $l$ 部为 $l^{v_l(M)}$，此常数与 $l$ 无关。特别 $\dim\mathcal M\gg_d\log p$。这些角色在范数核上全平凡，和 R1465 的忠实 $\mathbf F_{p^2}^\times/\{\pm1\}$ 角色不相交。此处并未指定范数一次权或二次权非零。

## 1　全实下降与单个原素数处的区分

$\operatorname{Gal}(D/K_0)=\mathbf F_{p^2}^{\times}$，引自 R1437 §1。固定一个复嵌入，复共轭在 $p$ 挠标签上的作用为 $v\mapsto a v^p$；它将复乘端元交换共轭，且平方为一，故 $a^{p+1}=1$。于是各 $\mathcal A_t$ 属于同一全实循环域 $J$：其固定群是 $\ker N\rtimes\langle\iota\rangle$，为 $\operatorname{Gal}(D/\mathbf Q)$ 上将 Cartan 送到 $N$、$\iota$ 送到一的同态之核。$[J:\mathbf Q]=M,\ [D:J]=2(p+1)$。各实嵌入恰以同一 $\lambda\in\mathbf F_p^\times$ 同时送 $t\mapsto\lambda t$。若 $R\in J^\times$ 在 $D$ 为 $p$ 次幂，从 $D/J$ 的范数及 $(2(p+1),p)=1$ 给出 $R=U^p$、$U\in J^\times$。

任取原 $\ell\mid Z$。R1465 §1 证明每个 $v\bmod\pm$ 在某个 $\ell$ 位独占正赋值，其余单因子为单位，$2-X(V)$ 的真六挠在这里不碰撞。因此对每个 $t$ 仍有一个位只有 $\mathcal A_t$ 的赋值为正。所有非零整数系数向量的圆积绝不为根单位。R1465 (1465.2) 给 $h(\mathcal A_t)\le(p+1)C_d$。

## 2　按标记的一致圆均值，允许有限个异常圆

取 $E_0(\mathbf C)=\mathbf C/\Omega\mathbf Z[\zeta_3]$ 的周期图，固定一次有界线性变换后视作二维实环面。$p$ 挠是其 $(1/p)\mathbf Z^2/\mathbf Z^2$ 网。实际初始标记相对这组网格标签是乘一个 $\mathbf F_{p^2}^\times$ 元，只统一置换 $t$。因此每个 $(p+1)$ 点集合 $C_t=\{v:Nv=t\}$ 确为这张网的一个范数圆。

给出所需有限域估计。若 $s\ne0$，表示 $s=v+w$、$v,w\in C_t$ 必有 $\operatorname{Tr}(v\bar s)=N(s)$，是一条仿射直线；将 $N(v)=t$ 限到这条直线得到至多两个解，因方向非零、其范数非零。对 $s=0$ 恰有 $p+1$ 对。因此加法能量 $\#\{v_1+v_2=v_3+v_4:\ v_i\in C_t\}\le3(p+1)^2$。对非规范化加性 Fourier 变换，正交性给 $\sum_\xi |\widehat{\mathbf1}_{C_t}(\xi)|^4\le3p^2(p+1)^2$。乘范数一元置换 $C_t$，双对偶在非零频率上轨长 $p+1$，且 Fourier 绝对值在轨上相同。遂有
$$
                  \max_{\xi\ne0}|\widehat{\mathbf1}_{C_t}(\xi)|
                       \le (3p^2(p+1))^{1/4}.
$$
任何环面轴向矩形的网格点是两个模 $p$ 区间的积（跨边界可分至多四块）。区间 Fourier 系数由几何级数的界 $\min(p,p/(2\min(j,p-j)))$ 给 $\ell^1$ 范数 $O(p\log p)$。两坐标反演并比较离散和连续面积（每个边数差至多一格）得
$$
  \#(C_t\cap S)=(p+1)\operatorname{area}(S)+O(p^{3/4}\log^2p).       \tag{1}
$$
面积按环面总量一归一，各误差常数一致。

在环面置 $g(z)=\log|(A-X(z))/(2-X(z))|$，$I=\int g$。零、极只在固定的 $\pm P,\pm(2,3)$，对数型奇性可积（$O$ 处原比等于一）。各网格点距离彼此 $\gg1/p$，所以去掉距各奇点小于固定 $c/p$ 的网格点只去掉 $O(1)$ 个点。称含这些点的 $t$ 为异常，其个数 $O(1)$。在其余圆的所有网格点 $|g|\ll_d\log p$；无需给那几个去掉的点下任何椭圆对数界。

将环面分成边长 $\asymp p^{-1/16}$ 的 $O(p^{1/8})$ 个方块。把与上述奇点半径 $\delta=p^{-1/32}$ 邻域相交的方块列为坏块，其总面积 $O(\delta^2)$，$\int_{\rm bad}|g|\ll\delta^2\log p$。由 (1) 各块误差总计 $\ll p^{7/8}\log^2p$。在非异常圆上，坏块所有被计点的贡献绝对值至多 $O_d((p\delta^2+p^{7/8}\log^2p)\log p)$。其余块上 $|\nabla g|\ll_d1/\delta$，振幅 $O_d(p^{-1/32})$，块内以一个值作 Riemann 和，另付块误差总量乘 $O_d(\log p)$。由此对每个非异常 $t$，
$$
       \log|\mathcal A_t|=(p+1)I+O_d(p^{31/32}\log^3p).              \tag{2}
$$
这里仅取一个固定复嵌入，其他嵌入按 §1 统一置换标签。

## 3　实位乘积公式与真实谱

若 $(a_t)\ne0$，设 $S=\sum |a_t|$，并要求 $\sum a_t=0$。假定 $\prod \mathcal A_t^{a_t}=U^p$，§1 给出同一全实域 $J$ 中的根。它满足 $U^2\ne1$、$h(U)\le C_d(p+1)S/p\le2C_d S$。把 $M$ 个实嵌入按是否将支集中的某一标记送入异常圆分开。至多 $O(S)$ 个实嵌入异常；其余嵌入由 (2) 消去公共积分，得到
$$
                 |\log|\sigma U||\ll_d S p^{-1/32}\log^3p .           \tag{3}
$$
如果 $S\le c\log p$，充分大 $p$ 后好嵌入有 $|\sigma(U^2-1)|\ll S p^{-1/32}\log^3p$，因为 $\sigma U$ 为实数，正号或负号平方后都适用。在例外实嵌入用 $\log|\sigma(U^2-1)|\le\log 2+2\log^+|\sigma U|$，在所有有限位用 $\log|U^2-1|_w\le2\log^+|U|_w$。对非零数 $U^2-1$ 的乘积公式遂给
$$
  0\ \le\ -(1-O(S/M))\big(\tfrac{1}{32}\log p-O_d(\log\log p)\big)
                   +2h(U)+O(1).
$$
取依 $d$ 的充分小正数 $c_d$ 后矛盾。因此所有非零的增广零整数关系若取值为全域 $p$ 次幂，则 $S>c_d\log p$。

取 $\operatorname{Gal}(J/\mathbf Q)=\langle g\rangle$。指定任一素数 $l\mid M$，用群环 $E_l=1-g^{M/l}$，其带号向量恰有两个异支撑且系数和零。可贪心取至少 $M/4$ 个互不交支撑的平移。若取其中 $k=\lfloor c_d\log p/5\rfloor$ 个相乘，则两种不同子集的比对应非零整数向量且 $S\le4k<c_d\log p$，按上段在模 $p$ 幂后仍不同。故
$$
 \dim_{\mathbf F_p}E_l\mathcal M\ \ge\
 \frac{\log\binom{\lfloor M/4\rfloor}{k}}{\log p}\gg_d\log p .
$$
$\mathcal M$ 是循环正则模的商，$M\mid p-1$ 使各角色在 $\mathbf F_p$ 上分裂、重数至多一。$E_l$ 在一个角色上非零恰在其阶的 $l$ 部达到 $l^{v_l(M)}$，证明所述结论。常数对 $l$ 统一，未把不同 $l$ 的保证误用于同一条角色。这里产生的虚单位并未全部被证实在 $\ell\mid Z$ 的剩余域分裂；只用了各标记的真实赋值。全文纸证。


## 来源与读取范围

- [R1465](R1465-original-torsion-factor-height-gap-and-faithful-Cartan-spectrum.md) §1–2 给同一原 ℓ 的独占位、规范虚单位及单因子高度界。这里新的实位乘积公式使用增广零关系，不重用其 7 处间隙冒充圆积的对数下界。
- [R1437](R1437-original-Mordell-torsion-factor-Hilbert-and-fixed-coefficient.md) §1 给原完整 Cartan 群及真实 CM 标记。
- 本文所需圆 Fourier 界由四阶能量、范数一轨及区间几何级数自证。对数奇点用有限异常圆隔离；未调用 David 下界、Weil 和式界或数值均匀分布。
- 根端核准全实固定群与同一标签置换、p 次根的范数下降、全部正负重复、坏块面积和正负高度预算。每个素因子 l 的保证各自成立，未声称有一组共同达到所有 l 满阶的范数角色；也未保证两个指定低权字符非零。
