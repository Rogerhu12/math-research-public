# 四阶原旋转的相对单位及高斯商域的纯四次类数条件

令 $p>37$、$p\equiv3\bmod4$，设非 CM 的 $E/\mathbf Q$ 在 $p$ 的像为非裂 Cartan 的正规化子，$K$ 是其二次商，$J=j(E)\in\mathbf Z$。以下结论不要求原二挠或三挠分裂域与旋转域有交。由 Furio–Lombardo 定理1.5，射影旋转群是阶 $p+1$ 的循环群。

取旋转的四阶商与一个反射，得到原 $D_4$ 八次扩张 $H_4/\mathbf Q$。以几何复共轭 $c$ 的不动域为 $F$，以旋转生成元 $\sigma$ 和 $c$ 定向。则
$$
 L=F^{\langle\sigma^2\rangle}=\mathbf Q(\sqrt{p|d_K|}),\qquad
 [F:L]=2,\qquad \operatorname{sig}(F)=(2,1).
$$
在 $\operatorname{Nm}_{F/L}=1$ 的单位模挠群里，取一生成元 $\epsilon$，以一个实嵌入下的 $R^-=\lvert\log|\epsilon|\rvert$ 为相对调节子。存在绝对常数使
$$
 h(J)\ll p(1+R^-)\log(2p).
 \tag{1}
$$
特别这涵盖 $p\equiv7\bmod12$，此时原旋转没有三阶商。

## 原方类及相对单位

原线集是 $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ 的挠子。四种颜色由 $C^4$ 轨道给出，按 $0,1,2,3$ 编号，Tate 的乘法线属于0。它由实共轭固定，所以 $c$ 送 $j$ 到 $-j$，两实嵌入对应0和2，另外两嵌入共轭成对。$C$ 上唯一二次角色是行列式的 Legendre 号。因 $p\equiv3\bmod4$，行列式号在 $c$ 处为负，乘原商号才在 $c$ 处为正，故固定域 $L$ 的二次号为 $\varepsilon_K\chi_{-p}$。$p$ 在 $K$ 惰，保证 $L$ 为真正实二次。$\sigma^2$ 是中心，是 $F/L$ 的非平凡自同构。

采用[原三色判别式稿](2026-12-07-discriminant-ratios-of-original-p-lines-and-the-rotation-cubic-regulator.md)中的同一 $p$ 线判别式
$$
 d_\ell=\frac{\Delta(E/\ell,\omega_\ell)}{\Delta(E,\omega)},\qquad \phi_\ell^*\omega_\ell=\omega .
$$
它与 $\omega$ 的选择无关。记 $V_j=\prod_{\ell\text{ 属于颜色 }j}d_\ell,\ U_j=V_j/V_{j+2}$，下标模四。因原 $J$ 整，非 $p$ 素处各 $d_\ell$ 均为单位。在 $p$ 处先到含 $K_p$ 的低歧好约化底，一切 $\mathbf F_{p^2}^\times$ 可延拓为 $E[p]$ 有限平坦模型的自同构，再分裂具体 $p$ 线。所有 $d_\ell$ 具有同一 $p$ 赋值。这两条有限处结论已经在所引源稿对全部线证明，四个轨大小相等，故每个 $U_j$ 是普通单位。$U_0\in F$，$\sigma^2 U_0=U_0^{-1}$，$\sigma U_0=U_1$。相对单位秩是 $2-1=1$，因为 $L$ 的单位嵌入后范数取平方。$F$ 有实嵌入，根单位仅有 $\pm1$。相对基本单位的对数绝对值在四嵌入上为 $(R^-,-R^-,0,0)$ 的一个排序，故 $h(\epsilon)=R^-/4$。

## 唯一竖线及三个水平颜色

写 $L_\infty=-\log|q|$，采用标准基本域复参数。若 $L_\infty\le100p\log(2p)$，(1)由 $h(J)=\log^+|J|=L_\infty+O(1)$ 在尖邻域及其外的有界性即得。否则稳定判别式乘积在竖线和各横线的展开分别是
$$
 p^{12}q^{p-1}\big(1+O(e^{-L_\infty})\big),\qquad
 q^{1/p-1}\zeta_p^s\big(1+O(e^{-L_\infty/p})\big).
$$
所有横线展开在同一复参数中，误差常数绝对且 $s$ 遍历 $\mathbf F_p$。在 $U_0$ 中一条竖线替代了一条横线，在 $U_1$ 中全部是两份等长的横线乘积。因此
$$
 \log|U_0|=12\log p-(p-1/p)L_\infty+O(pe^{-L_\infty/p}),\qquad
 0<|U_1^p-1|\ll p^2e^{-L_\infty/p}.
$$
右边非零，因为左式使 $U_0$ 非挠，而 $U_1$ 是同一代数数的共轭。写 $U_0=\pm\epsilon^n$，得 $|n|R^-\asymp pL_\infty$。模一数 $\sigma\epsilon$ 非挠，取 $2pn$ 倍其主辐角与 $2\pi\mathbf Z$ 之间最近之差；它非零，上界 $O(p^2e^{-L_\infty/p})$。对 $\log(\sigma\epsilon)$ 及 $\log(-1)$ 用 Baker–Wüstholz 两对数下界，全部次数至多八，系数绝对值 $O(p|n|+1)$，遂
$$
 \frac{L_\infty}{p}\ll \log(2p)+(1+R^-)\log(2+p|n|).
$$
固定次数非挠代数单位高度有绝对正下界，故 $R^-\gg1$。代入 $|n|\ll pL_\infty/R^-$ 并令 $t=L_\infty/(p(1+R^-))$，得 $t\ll\log(2+p^3t)\ll\log(2p)$（最后一式指对该不等式求解），证毕。

## 原曲线无关的高斯算术检验

若 $K=\mathbf Q(i)$ 且 $p\equiv7\bmod8$，该原四次域准确为
$$
 F=\mathbf Q(\sqrt[4]{4p}),\qquad L=\mathbf Q(\sqrt p).
 \tag{2}
$$
证明时在 $K$ 上给原线性 Cartan 角及固定高斯 CM 曲线 $y^2=x^3-x$ 的角选择同一 CM 方向。类数一的十二次角比较（见 R2061 的原输入）使两角的十二次幂相等。四次商的指数 $(p^2-1)/4$ 被十二整除，故可在固定 CM 曲线上计算。该曲线在 $\mathbf Z[i]$ 上的 Grossencharacter 对主理想取生成元乘高斯根单位，四根单位被同一指数杀去。因此四次角在所有非 $p$ 位未歧（包括二处），所切域是 $K$ 模 $(p)$ 射线类域的四次子域。射线群 $\mathbf F_{p^2}^\times/\mu_4$ 为循环群，故此子域唯一。

在 $K$ 中 $-p$ 于唯一 $p$ 位赋值一，$K(\sqrt[4]{-p})/K$ 为循环四次、在 $p$ 温分歧。它在二处也未歧：$-p\equiv1\bmod8$ 在 $\mathbf Q_2$ 有奇单位平方根 $t$，$t$ 的平方类在 $\mathbf Q_2(i)$ 中由 $1,5$ 代表，而且 $\mathbf Q_2(\sqrt5)/\mathbf Q_2$ 未歧。其余素显然未歧，故由上项唯一性确定同一四次子域。利用 $(1+i)^4=-4$ 可将根改为 $\sqrt[4]{4p}$，真实复共轭固定正实四次根，得到(2)。

写 $h_F,h_L$ 为普通类数。$\mathrm{Cl}(F)\to\mathrm{Cl}(L)$ 的范数满射：$F/L$ 在一实位复化，故 $F$ 与 $L$ 普通希尔伯特类域交于 $L$，在该合成扩张用 Chebotarev 在每个理想类取分裂素即可。$R_F\asymp R_L R^-$ 的绝对比较来自有限指数至多二：范数单位像含 $\mathcal O_L^{\times2}$，在自由秩一部分指数至多二，挠单位只给绝对因子。

按 $D_4$ 的四顶点置换特征，$\zeta_F/\zeta_L=L(s,\mathrm{Ind}_{K}^{\mathbf Q}\chi)$，$\chi$ 为刚才的原四次角。其诱导 Artin 导子为 $4p^2$，故 $|d_F|/d_L=4p^2$。归一函数方程和 Phragmén–Lindelöf 在 $1\pm1/\log(2p)$ 两边给 $|L(1,\chi)|\ll\log^2(2p)$：右边用 $\zeta(\sigma)^2$，左边先在 $-\!1/\log(2p)$ 由函数方程及右边 Euler 界控制，再作通常矩形凸性，导子在 $s=1$ 仅花绝对常数。代入两域的解析类数公式便有
$$
 \frac{h_F}{h_L}R^-\ll p\log^2(2p).
$$
另一方面 R2061 对此类数一原 $K$ 的全部整 $J$ 给 $h(J)\gg p^2$。与(1)相接后，每个可能的原异常素数必须满足
$$
 \frac{h(\mathbf Q(\sqrt[4]{4p}))}{h(\mathbf Q(\sqrt p))}\ll\log^3(2p).
 \tag{3}
$$
这是仅由 $p$ 指定的整数比值。在给出的充分大绝对常数以上，违反(3)的素数一并排除该高斯商域的全部非 CM 整原点。此处未证明该比值恒超过阈值，所以仍容单枚越来越大的高斯异常素数。Nakamula 对此混合符号四次域的相对单位和类数比给过解析算法；其计算公式不提供跨全部这些素数的类数比下界。[Nakamula](https://matwbn.icm.edu.pl/ksiazki/aa/aa45/aa4534.pdf)。
