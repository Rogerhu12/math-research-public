# 全部原旋转角色同时作用后的满幂 Hecke 矩

2026-12-06。设原有理非 CM 异常曲线在 $p>37$ 有好超奇异二次扭，$K$ 是模 $p$ 的真非裂 Cartan 商域，$H_2=\mathbf Q(E[2])$ 的群为 $S_3$，其二次域 $k\ne K$。按 R1999 取两个不同的真实二邻节点，$w=[S_i]-[S_j]$。取 $N>1$，$N\mid p+1$、$(N,6)=1$，允许为素幂或混阶。以同一个原射影 Cartan 旋转的 $N$ 阶商 $C=\langle\sigma\rangle$ 标号。对任意 $\ell\mid N$，取足够大的有限 $\ell$ 进系数域的整数环 $O$。

对下述同一组三重积测试，先形成每个环类部分的**真实素水平迹**，得到整算子 $T_c\in\mathbb T^0\otimes O$，$0\le c<N$。令 $\mathscr B$ 为自由几何超奇点格，Hecke 作用取具有真实重数的同源除子。原点强制
$$
 \left(\sum_{c=0}^{N-1}cT_c\right)w\in N(\mathscr B\otimes O),\qquad
 \left(\sum_{c=0}^{N-1}c^2 T_c\right)w\in N(\mathscr B\otimes O).
 \tag{1}
$$
这里 $NO=\ell^{v_\ell(N)}O$。对于 $N=\ell^a$，两个整数矩都被完整的 $\ell^a$ 整除。R1999 单独固定一个角色的同余位于 $(1-\zeta_{\ell^a})$；(1) 在全部原角色的同一个范数零点格上工作。

## 1. 取迹以后的一整个有限 Fourier 族

置 $B=\mathrm{Std}(E[2])$。固定原来在 $p$ 未歧的第二条奇 spin $\rho_2$ 及权一新形式 $h_2$。取 $K$ 上的固定有限角色 $\xi$，由 $\rho_2|_{G_K}=B|_{G_K}\otimes\xi^{-1}$ 和投影公式得
$$
 (\mathrm{Ind}_K^{\mathbf Q}\xi\chi)\otimes\rho_2
       \simeq(\mathrm{Ind}_K^{\mathbf Q}\chi)\otimes B
$$
对每个原 $\chi\in\widehat C$ 同时成立。$\xi$ 在 $p$ 未歧。原 $\lambda_N$ 在 $p$ 外未歧（潜好射影惯性的素因子仅为二、三，潜乘射影惯性平凡），在 $p$ 惯性上满。因此每个非平凡 $\chi$ 都给 $p$ 处导子指数二的 tame dihedral supercuspidal 型；其余坏素的导子次数不随 $\chi$ 改变。

对与 $p$ 及 $\xi$ 的导子互素的整理想 $\mathfrak a$，写 $\lambda_N(\mathrm{Fr}_{\mathfrak a})=\sigma^{c(\mathfrak a)}$。用 $c(\mathfrak a)=c$ 的原权 $\xi(\mathfrak a)$ 求部分 theta 级数 $h_c$。在同一算术 Frobenius 约定下，
$$
 \sum_c\chi(\sigma)^c h_c =
 \begin{cases}
 h_{1,\chi},&\chi\ne1,\\
 h_{1,0}^{[p]},&\chi=1 .
 \end{cases}
$$
每个 $h_c$ 也可以在特征零用有限 Fourier 逆变换定义为共同层的形式。固定同一批素于 $p$ 的平移或其有限线性组合；在 $p$ 用原 $g$ 边新向量与 $h_2(p^2z)$。对每个 $c$ 将相应的 $h_ch_2(p^2z)$ 求和取迹到 $S_2(\Gamma_0(p))$，记为 $F_c$。所有平移、行列式陪集及归一常数对 $c$ 相同；取迹不除覆盖次数。选 Emerton 尖超奇异模的整生成元 $v$，由可逆模同构唯一写
$$
 F_c=T_c\Theta(v,v),\qquad P(X)=\sum_{c=0}^{N-1}T_cX^c .
$$
换 $v$ 仅使所有系数共同乘一个整单位。

本定理要求实际各 $F_c$ 均整。可以直接在好水平 $p$ 验证，或在共同高层以 Katz 的 $q$ 展开原理验证各竖分量的整性，再用有限求和迹。公共层与平移指标素于 $\ell$ 时，可在几何连通 $X_1$ 层从原部分 theta 的整理想和验证，再拉至各细标记分量；钻石作用与根单位的系数自同构保持相应整性。公共层或平移指标有 $\ell$ 因子时，单一高层尖的整展开不足，须对最终迹或有关各分量验证，也可对所有 $c$ 同时乘一个清分母的常数后使用 (1)。

低迹给**特征零等式** $P(1)=0$。两条低球形权一表示的 $a_p$ 都零；低 $p$-depletion 的第零、第二平移与 $h_2$ 的第二平移对 Steinberg 边的配对是 $A_{02}+c'A_{22}=0$。这对同时选择的素于 $p$ 平移均成立。对于 $\chi\ne1$，$P(\chi(\sigma))$ 的非零 Hecke 分量 $g$ 必满足 $L(g\otimes\mathrm{Ind}\,\chi\otimes B,1)\ne0$，因为采用真实三重积迹和 Harris–Kudla 公式。这里只用这一方向。[低迹、原 spin 与 Emerton 整同构](2026-12-06-the-original-theta-first-moment-and-integral-supersingular-multiplication.md)；[Harris–Kudla](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)

## 2. 整群环作用在同一个范数零代表上

置 $F=KH_2,\ H=F H_N$，其中 $H_N/K$ 是 $\lambda_N$ 的核域。$(N,6)=1$ 且 $k\ne K$ 给 $\mathrm{Gal}(H/\mathbf Q)=D_{2N}\times S_3$：两因子群唯一可能的非平凡共同商为二次商，已由 $k\ne K$ 排除。写 $A=J_0(p)$。在 $F$ 上由 $(\lambda_N,(j-J_i)/(j-J_j))$ 得真实类 $\gamma\in H^1(C,A(H))$。对任意 $\ell\mid N$，Mazur 的素水平 Eisenstein 指数与 $\ell$ 互素；若 $A(H)[\ell]\ne0$，其非 Eisenstein 二维不可约分量的行列式须使像阶 $\ell-1>2$ 的圆分特征通过上述直积群的指数二交换化，矛盾。于是
$$
 H^1(C,A(H))_\ell \simeq H^1(C,A(H)/\mathrm{tors})_\ell .
$$
取 $M=(A(H)/\mathrm{tors})\otimes O$。循环上同调给 $\ker(1+\sigma+\cdots+\sigma^{N-1})/(\sigma-1)M$，取 $\gamma$ 的代表 $x$。可用整 $S_3$ 标准幂等元选择 $x$，因为六是单位，原三项差类来自纯标准子模。特征零中 $x$ 的平凡 $C$ 分量为零。

若 $\chi\ne1$，$x_\chi$ 是同一自由点格的真 $\chi$ 分量。在每个 $g$ 及相应系数嵌入上，若此分量非零，R1999 的 BSV 严格局部 Selmer 加代数子群定理给出同一 $g,\chi$ 的中央值为零。R1999 的解析论证对任一阶素于六的非平凡 $\chi$ 都适用：$p$ 惯性不变量为空，$D_\chi$ 不可约，其切出域与 $H_2$ 线性不交，固定第二 spin 在 $p$ 未歧，三水平公因数一；辅助普通位的 Chebotarev 和对数论证不要求角色为素幂阶。因此
$$
 P(\chi(\sigma))x_\chi=0
$$
在所有非平凡分量同时成立。这个论证允许 $x_\chi=0$，尤其未断言混阶角色都有真非挠点。若以 $\chi^{-1}$ 标记原循环作用，因 $\mathrm{Ind}\,\chi^{-1}\simeq\mathrm{Ind}\,\chi$，同一等式仍成立。[R1999 的原循环类、同一点格与中央零逆否](../results/R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md)

在 Laurent 多项式环 $(\mathbb T^0\otimes O)[X,X^{-1}]$ 中取
$$
 Q_1(X)=P(X)/(X-1),\qquad
 Q_2(X)=\{P(X)+P(X^{-1})\}/(X-1)^2 .
$$
两商均整，因为 $P(1)=0$ 且第二个分子的首导在一处相消。两个相反原角色对应同一 Artin 表示，故 $Q_2$ 分子的两份也在每个 $\chi\ne1$ 分量杀 $x_\chi$。在特征零的每一非平凡分量除以非零标量 $(\chi(\sigma)-1)^i$，加上平凡分量为零，得到 $Q_i(\sigma)x=0$。$M$ 无扭，故这是整等式。上同调中 $\sigma$ 作用为一，从而 $Q_i(1)\gamma=0$ 于 $\ell$ 初上同调。

在同一 $p$ 位对连通核分支作 R1999 的 Tate 对偶插值。$\lambda_N$ 的 $\ell$ 初剩余单位角色具有完整阶 $\ell^{v_\ell(N)}$：原惯性余指数仅含二、三，且 $F/K$ 次数也仅含二、三。每个真实超奇异标记处可独立指定剩余非零值。因此 $T\gamma=0$ 蕴含 $Tw\in\ell^{v_\ell(N)}(\mathscr B\otimes O)$；对完整的素水平 $U_p$ 亦成立，由 $U_p=-W_p$ 和同一节点上的 Frobenius 作用得到。最后
$$
 Q_1(1)=P'(1)=\sum_c cT_c,\qquad Q_2(1)=\sum_c c^2T_c.
$$
后一式可逐项看 $X^c+X^{-c}-2$ 的二阶首系数。代回即得 (1)。

若把指数 $c$ 换为 $c+Nk$，两式的差均为 $NO$ 倍。一般将 $P$ 换为 $P+(X^N-1)A$ 亦然，第一导在一处添 $NA(1)$，对称二阶项的变化为 $N^2A(1)+2NA'(1)$。因此 (1) 仅依赖有限群上的原系数。

这些是真迹以后的必要整除，允许用完整 Brandt 格或素水平 Sturm 范围检验。普通 Fourier 正交需先有相应特征零坐标的零值才能恢复零的类函数；逐角色的剩余整理想自身不给这一条件。本稿未证明两个矩中必有违反 (1) 的系数。
