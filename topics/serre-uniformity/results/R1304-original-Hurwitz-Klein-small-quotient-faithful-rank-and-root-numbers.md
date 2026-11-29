# R1304：原零标量在 Hurwitz–Klein 小商上的有理二次点、忠实三幂增秩及根数

日期：2026-11-29。**已证明。** 会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。

在 R1285、R1287、R1302 的五个固定二挠域中，保留 $p>37,\ p\equiv1\bmod3$ 及原标量 $c=0$。置 $H=\mathbf Q(F[2])$，$K=\mathbf Q(\sqrt{-d})$，$d=11,19,43,67,163$，$T$ 为 $H$ 的任一三次子域。取任一非平凡三次单位根 $k\bmod p$；对费马角色线 $(1,k,k^2)$ 的商 $C$ 再除三轮换 $\rho$，记 $Y=C/\langle\rho\rangle$，$B=J_Y$，$h=(p-1)/6$。$B$ 的维数为 $h$。在 $E=\mathbf Q(\zeta_p)$ 取唯一 $3^v$ 次子域 $D$，$v=v_3(p-1)$，以及 $D$ 的指数三子域 $D_0$。记 $b(M)=\operatorname{rank}B(M)$。原候选同时要求
$$
 \operatorname{rank} B^K(\mathbf Q)\ge1,\qquad
 b(TD)-b(TD_0)-b(D)+b(D_0)\ \ge\ \varphi(3^v).
 \tag{HK.1}
$$
第一类由同一原点的确切二次像产生。第二式来自两份标准表示在同一 $B$ 上强迫一个忠实 $3^v$ 次有理分量。只要其中一条有更小的代数上界，即排除相应 $(d,p)$ 的整个原 $c=0$ 候选。两条三次单位根给出的商可由坐标换位交换，不将它们虚计为两份独立限制。

无需在 Gaussian 盘或对 $2$ 加 Wieferich 假设，此处 $B$ 的导子恒为 $p^{2h}$，且
$$
 W(B)=\left(\frac2p\right),\qquad
 W(B^K)=\left(\frac{-2}p\right),\qquad
 W(B,\mathrm{Std}_{H/\mathbf Q})=(-1)^h.                       \tag{HK.2}
$$
这些符号描述函数方程，没有把它们当成 Mordell–Weil 秩上界。

## 1. 原点在三轮换商上的位置

用 R1302 §2 有理模型 $C:y^p=x(1-x)^k$，取 $1\le k\le p-2$。三轮换保持该角色线，对其圆分甲板元 $\delta$ 的共轭为 $\delta\mapsto\delta^k$，必要时取反向的三轮换。$\rho$ 及 $C\to Y$ 均在 $\mathbf Q$ 上。$\rho$ 在 $x$ 线上循环置换 $0,1,\infty$，有两个不分歧的几何不动基点。在各自的 $p$ 元纤维，$\rho$ 是线性部分为 $k\ne1$ 的仿射变换，所以正好固定一点。其余点都没有非平凡稳定子。Riemann–Hurwitz 给 $g(Y)=h$。

R1302 §1 的 $P=(U:V:-1)$ 是真实 $H$ 点。Galois 左正则与几何右正则作用于其六点轨道。$G_H$ 在此处不另作几何识别；以下用 $\operatorname{Gal}(H/\mathbf Q)=S_3$。这六点经 $X\to C$ 仍互异。再映到 $Y$，六点按几何 $A_3$ 的两个轨道变成 $R,\bar R$。左右的 $A_3$ 轨道相同，故 $R\in Y(K)$ 且 $\bar R$ 是其非平凡共轭。$R\ne\bar R$，否则两个不同的三点轨道相同。取 $d$ 处的原惯性换位，两点同约化。$C,Y$ 在此有好约化：R1302 已证 $C$ 的好约化，$3$ 在 $d$ 为单位，光滑曲线的此 tame 商光滑（在固定点的严格局部参数上可把作用对角化，商参数为三次幂）。$Y$ 的正属使除子 $R-\bar R$ 非主；好约化局部的形式核在 $e=2<d-1$ 无挠。故 $[R-\bar R]$ 是 $B(K)$ 中无限阶反不变类，给 (HK.1) 首式。

## 2. 三次限制纯量的精确底域

写 $J=J_C$，$\iota:B\to J$ 为商的拉回，核有限。$\rho\iota=\iota$，$\frac13(1+\rho+\rho^2)$ 的像即 $\iota B$。$E$ 的端代数作用在 $E$ 上定义，$\rho a\rho^{-1}=\kappa(a)$，其中 $\kappa(\zeta_p)=\zeta_p^k$。置 $M=E^{\langle\kappa\rangle}$。$D\cap M=D_0$、$DM=E$，$\kappa$ 的限制生成 $\operatorname{Gal}(D/D_0)$。由于三幂部分可能大于三，原则上底域须取 $D_0$。

在 $D/D_0$ 取整正规基元的分母清除版本：从任一域正规基元出发乘整数使其及共轭整，不要求整数环自由正规基。记这三个共轭为 $a_j$。三映射 $a_j\iota:B\to J$ 在 $D$ 定义，因为任一绝对 Galois $\sigma$ 将 $a_j$ 按其在圆分域上的作用送到 $\sigma(a_j)$，且 $\iota$ 定义于 $\mathbf Q$。按 Galois 置换这三映射的方式下降，得
$$
        \operatorname{Res}_{D/D_0} B_D\ \longrightarrow\ J_{D_0}.         \tag{HK.3}
$$
它是同源。具体地，$V=H_1(J(\mathbf C),\mathbf Q)$ 为一维 $E$ 向量空间（$\dim_\mathbf Q V=p-1$，$E$ 忠实作用），$\rho$ 为 $\kappa$ 半线性且阶三。$\iota H_1(B)$ 是 $V^\rho$，由维数 $2h=[M:\mathbf Q]$ 是一维 $M$ 空间。取非零 $z\in V^\rho$，三个 $a_jz$ 成为 $V$ 的 $M$ 基，因为 $D/D_0$ 的基亦是 $E/M$ 的基。因此 (HK.3) 的有理同调映射可逆。$\rho(a_j\iota)=\kappa(a_j)\iota$，故 $\rho$ 对应限制纯量上的循环置换。在 $v=1$ 时 $D_0=\mathbf Q$。相关商、三个共轭因子的同源和端环的经典来源是 [C. H. Lim, *The Jacobian of a cyclic quotient of a Fermat curve*, §§2, 6](https://doi.org/10.1017/S0027763000003901)。

## 3. 整个三幂 Galois 群所强迫的增秩

$H\cap E=\mathbf Q$，见 R1302 §6。将 (HK.3) 在 $HD_0$ 求点并有理化，给 $J(HD_0)\otimes\mathbf Q\simeq B(HD)\otimes\mathbf Q$，左 $S_3$ 相容；$\rho$ 对应 $\operatorname{Gal}(HD/HD_0)=C_3$ 的一个生成元或其逆。此处须同时保留几何右 $\rho$ 和 Galois 左 $S_3$。

由 R1302 §§3–4，这个非双曲商上，六原点的增广正则表示注入 $J(H)\otimes\mathbf Q$。该映射还与右 $\langle\rho\rangle$ 相容，因为这里选的角色线稳定。右 $C_3$ 在符号块恒等，在标准矩阵块上没有不变向量（右标准表示限制到 $C_3$ 的两特征值为非平凡三次根）。四维矩阵块在 $B(HD)$ 中因而一面为左 $\mathrm{Std}^{\oplus2}$，一面被 $C_3$ 的范数杀掉。

全群为 $S_3\times C_{3^v}$。在 $V_0=B(HD)\otimes\mathbf Q$ 的 $S_3$ 标准重数空间 $\operatorname{Hom}_{S_3}(\mathrm{Std},V_0)$ 上，$C_{3^v}$ 具有非平凡作用于阶三子群的子表示。有限循环群的有理不可约表示为 $\mathbf Q(\zeta_{3^j})$，$0\le j\le v$。限制到阶三子群非平凡的只有 $j=v$。故 $V_0$ 至少包含
$$
        \mathrm{Std}_{S_3}\boxtimes \mathbf Q(\zeta_{3^v}).
$$
对左换位取不变线，再扣去 $S_3$ 平凡部分及 $C_3$ 不变部分，正得到 (HK.1) 的双差。更确切地，
$$
 b(HD)-b(HD_0)-b(KD)+b(KD_0)\ \ge 2\varphi(3^v),
$$
这里以 $A_3$ 不变部分扣掉平凡与符号两型。这些秩差只使用同一固定二挠域和指定圆分子域。文中没有假设这种上界已知。

## 4. Hurwitz 角色的 tame 局部导子

对 $p$ 进单位 $x$ 写 $q_p(x)=(x^{p-1}-1)/p\bmod p$。在 [Jie Shu, *Root numbers and Selmer groups for the Jacobian varieties of Fermat curves*, Propositions 3.4, 3.12 和 Theorem 3.13](https://arxiv.org/pdf/1809.09285#page=18) 的 $(r,s,t)=(1,k,p-1-k),\ \delta=1$，决定分歧深度的 Fermat 商是
$$
 q_p(k^k(-1-k)^{p-1-k})
     = k q_p(k)+(-1-k)q_p(-1-k).
$$
令 $\alpha$ 为 $k$ 的三次 Teichmüller 提升，$\beta=-1-\alpha=\alpha^2$。写 $k=\alpha+pu$，则 $-1-k=\beta-pu$。对任何 $p$ 进单位有 $q_p(a+pu)=q_p(a)-u/a\bmod p$。$q_p(\alpha)=q_p(\beta)=0$，故两项分别为 $-u$ 与 $u$。Shu 的 tame 分支适用，Jacobi-sum Hecke 角色在 $E$ 唯一 $p$ 位的导子指数为一；其余有限位未分歧。仅有 $p$ 及无穷处两个因素，其积给 $W(J)=(2/p)$。

$J$ 的有理 Weil 表示为这个 Jacobi-sum 角色从 $E$ 的诱导（Shu §2）。$E_p/\mathbf Q_p$ 为 tame 度 $p-1$，底上也 tame。惯性不变维为零：在 $I_{E_p}$ 上的各共轭角色全有导子一，没有平凡角色。因此子因子 $B$ 在 $p$ 亦 tame 且惯性不变维零，其他有限位好约化。由 Artin 导子定义 $N_J=p^{p-1}$，$N_B=p^{2h}$。

## 5. 小商与双曲商的确切根数

以权一表示的酉化记局部根数。先说明在奇次循环扩张 $L/\mathbf Q$ 下 $W(G/L)=W(G/\mathbf Q)$。由全局诱导的 Artin 形式性，左边为各个 $W(G,\psi)$ 之积，其中 $\psi$ 遍历此循环群的角色。非平凡角色按 $\psi,\psi^{-1}$ 配对，其两个酉表示互为对偶。局部根数之积为 $\det(V_G\otimes\psi)(-1)=\psi(-1)^{2\dim G}=1$，这里酉辛表示 $V_G$ 的行列式为一。实处也在此对偶公式内。于是 $W(J/\mathbf Q)=W(J/D_0)$，而 (HK.3) 的 Artin 形式性给 $W(J/D_0)=W(B/D)=W(B/\mathbf Q)$。局部对偶关系和未分歧扭公式可见 [M. Bisatt, *Explicit root numbers of abelian varieties*, §2 及 §6](https://arxiv.org/pdf/1711.09961)。

一般地设 $G/\mathbf Q$ 是维数 $g$、仅在 $p$ 有坏约化的此次阿贝尔簇，$N_G=p^a$，$\tau$ 取 $\epsilon_K$ 或 $\mathrm{Std}_{H/\mathbf Q}$，$p$ 在 $K$ 惰性、在 $H$ 未分歧。两者均自对偶，均有 $\det\tau=\epsilon_K$，在 $p$ 的 Frobenius 行列式为 $-1$。有
$$
 W(G,\tau)=W(G)^{\dim\tau}(-1)^{a+g}.
 \tag{HK.4}
$$
逐处验证如下。$p$ 处按 $\tau$ 的未分歧特征分解，额外因子为 $\det\tau(\mathrm{Frob}_p)^a$（取标准全局加性特征，有限处导子零）。其余有限处 $G$ 好约化，酉化表示未分歧且行列式一，额外因子为 $W_q(\tau)^{2g}=\det(\tau_q)(-1)^g$；位于 $p$ 处的同一行列式单位值为一。实处 $H^1$ 是 $g$ 份权一二维诱导，扭以实符号仍同构；故实处相对 $W_\infty(G)^{\dim\tau}$ 的因子为一。有限处行列式在 $-1$ 的积等于实处行列式值 $-1$（取 $g$ 次幂）。这给 (HK.4)，含可能在 $2,d$ 的全部 Artin 分歧。代入 $g=h,a=2h$，且 $(-1)^h=(-1/p)$，得 (HK.2)。

对于 R1302 的双曲商 $J_{\rm hyp}=J(y^2=1-4t^p)$，Gaussian 分量上若 $c=0$，R1288 §2 的原位条件迫 $q_p(2)=0$。此时 Shu 的 $(1,1,p-2)$ 也在 tame 支，$W(J_{\rm hyp})=(2/p),\ N=p^{p-1}$，故 $W(J_{\rm hyp}^K)=(-2/p)$。在 $p\equiv7\bmod24$ 时为 $-1$，在 $p\equiv19\bmod24$ 时为 $+1$。这说明原 Gaussian 一支的超椭圆符号条件并不一律给相同的奇偶预测；对本文 Hurwitz 商，(HK.2) 在全部 $p\equiv1\bmod3$ 已由 §4 独立证明。现有代数信息是 (HK.1) 与 R1302 的实际下界。未在本地或公开 CI 执行数学程序。
