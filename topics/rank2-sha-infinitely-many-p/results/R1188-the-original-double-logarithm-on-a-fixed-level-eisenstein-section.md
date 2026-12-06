# R1188 — 原双离散对数系数的固定层权一截面与其在普通、超奇异轨道上的零点

**状态：已证明。** 本文保留原两个环类离散对数及全部旧标记；最后的加权和非消失仍是未闭门。

设 $K=\mathbf Q(\sqrt{-3})$，$O=O_K$，$E:y^2=x^3+17$。使用 [R1185](R1185-the-actual-rational-mixed-logarithm-and-complete-period-budget.md) 的微分、格 $\Lambda=\Omega_0O$、实周期 $\Omega_R$、有限特征 $e$ 与素于 $2\cdot3\cdot17$ 的大研究素数 $p$。取两个不同的惰素 $q_i\ne p$，$p\mid q_i+1$，$Q=q_1q_2$，以及满射 $\ell_i:(O/q_i)^\times/\mathbf F_{q_i}^\times\to\mathbf F_p$。设 $n_0=2\cdot3\cdot17$，原旧满层标记为 $\iota_0(b)=b\Omega_0/n_0\bmod\Lambda$。对 $q_i$ 的循环子群 $L_i\subset E[q_i]$，取其非零元素相对于 $\Omega_0/q_i$ 的 $O/q_i$ 坐标，定义 $\ell_i(L_i)$ 为对应对数。更换其 $\mathbf F_{q_i}$ 生成元不影响此数。固定旧标记中 $e(u)=u^{-1}$ 对 $u\in O^\times$，$e(m)=\chi_K(m)$ 对素于 $n_0$ 的有理整数。

## 精确固定层公式

在固定满层 $X(n_0)$ 定义
$$
 \mathscr F(C,\iota,\omega)
  = \frac{\Omega_0}{6n_0\Omega_R}
    \sum_{b\in(O/n_0)^\times}e(b)^{-1}
                   E_1^*(\iota(b),\Lambda_\omega).
$$
这里格由微分 $\omega$ 确定，$E_1^*$ 是主部 $1/z$ 的双周期完成 zeta。每一标记 $n_0$-挠上的单点和是全纯权一 Eisenstein 截面：其在特征零由 Hecke 正则和定义，代数定义可将 $t$ 逐次加到 $(n_0-1)t=-t$，投以 Weierstrass 加法的割线/切线公式并除以 $n_0$。任意非尖点处各分母对 $p\nmid 6n_0$ 都是单位。全纯权一模形式及其扩张至紧化可见 Khuri-Makdisi §§2–3，尤其 Corollary 3.13。固定 $\Omega_0/\Omega_R\in K^\times$ 后只须去掉固定有限多个研究素数即得整截面（亦可由特征零的紧化截面铺开）。[Khuri-Makdisi, IJNT 2012](https://doi.org/10.1142/S1793042112500418)；[原文](https://arxiv.org/pdf/0903.1439)。

写 $C_{12}=E/(L_1+L_2)$，令 $\phi:E\to C_{12}$ 为相应商映射，$\iota_{12}=\phi\iota_0$，$\phi^*\omega_{12}=\omega_E$。则原双矩满足
$$
 M(q_1,q_2)=Q^{-1}\sum_{L_1,L_2}
       \ell_1(L_1)\ell_2(L_2)\,
       \overline{\mathscr F}(C_{12},\iota_{12},\omega_{12}).
 \tag{1}
$$
对各 $q_i$ 的非平凡复阶 $p$ 角色以 $\vartheta_i(L_i)$ 替换两个对数、不作约化，右端精确等于相应原 $L(\bar\psi\vartheta_1\vartheta_2,1)/\Omega_R$。

证明。原 ray Eisenstein 和中把 $a/(n_0Q)$ 写为 $b/n_0+t_1/q_1+t_2/q_2$。有 $a\equiv Qb\bmod n_0$ 且 $e(Q)=1$；各 $\ell_i$ 与 $\vartheta_i$ 杀有理单位倍数。惰性给各 $t_i\in (O/q_i)^\times$ 恰好是所有非零挠点。对任一格与有限子群 $L$，
$$
   \sum_{t\in L}E_1^*(z+t,\Lambda)=E_1^*(z,\Lambda_L),
   \qquad \Lambda_L/\Lambda=L .
 \tag{2}
$$
两边在 $\Lambda_L$ 同周期，有相同主部及反全纯微分（右格面积为原格面积除以 $|L|$），剩下的常数由奇性为零。逐群把非零挠点的迹补上零，每个单边或空的修正项至少乘一个 $\sum_{L_i}\ell_i(L_i)=0\in\mathbf F_p$ 或 $\sum_{L_i}\vartheta_i(L_i)=0$；故两次 (2) 得 (1)。原系数 $1/(n_0Q)$ 相对固定层留下 $Q^{-1}$。

在任意旧满层源点有精确恒等式
$$
    \sum_{L\subset C[q],\ |L|=q}\mathscr F(C/L)
         =q(1+\chi_K(q))\mathscr F(C),\quad q\nmid n_0 .
 \tag{3}
$$
始终使用送下去的同一标记、归一化微分。因为零挠点出现 $q+1$ 次、非零点只出现一次，单个 $z$ 在左边给 $qE_1^*(z,\Lambda)+E_1^*(z,q^{-1}\Lambda)$；后项等于 $qE_1^*(qz,\Lambda)$，在旧加权和中重排给 $qe(q)\mathscr F$。故 (1) 未加对数的矩阵在特征零每一行、每一列完全和零。

## 商点与零点

$\mathscr F$ 在原满层的 Weil 配对分支上非恒零。[R1184](R1184-many-inert-conductors-at-one-prime-and-the-rank-zero-neighbour.md) 的双惰素首矩给至少一对非零原中心值，故精确特征零公式给至少一个端点非零。其 Weil 配对是原标记配对的 $Q$ 次方。预复合标记以 $c\in(O/n_0)^\times$ 将 $\mathscr F$ 乘 $e(c)$，将配对升至 $N(c)$ 次方。模 $2,17$ 的范数到各相应有理单位群满射，模 $3$ 的单位范数是 $1\bmod3$，由 CRT 其像是 $1\bmod3$ 的全子群。每个双惰素 $Q$ 均在此子群。因此 $\mathscr F$ 在所有可能的端点分支上非恒零，除固定有限多个 $p$ 后其约化在每个此类分支非恒零（以代数非零 Fourier 系数或铺开保证）。每分支的几何零点数，计重数在内，至多固定的 $D=\deg_{X(n_0)_{\mathrm{one\ component}}}\omega$。

若 $p$ 在 $K$ 分裂，则在全部 $(q_1+1)(q_2+1)$ 个实际商点（按有序对子计数）中，至多 $3D$ 个有 $\overline{\mathscr F}=0$。事实上 $\mathrm{End}^0(E_{\overline{\mathbf F}_p})=K$，且整自同态环含极大整环 $O$，故等于 $O$。若两个商曲线同构，取任一同构 $f$ 并令 $a=\phi'^{-1}f\phi\in K^\times$，有 $N(a)=1$ 且 $Qa\in O$。在惰素 $q_i$，识别原 $T_{q_i}(E)=O_{q_i}$；两个商的 Tate 超格均形如 $O_{q_i}+\mathbf Z_{q_i}v/q_i$（$v\in O_{q_i}^\times$）。各自的 $O_{q_i}$-饱和都是 $q_i^{-1}O_{q_i}$，而 $a$ 把两格互换，故 $a$ 在 $q_i$ 为单位。在其余素处，$Qa\in O$ 和 $N(a)=1$ 给单位。于是 $a\in O^\times=\mu_6$，两核仅相差全局单位，$\pm1$ 固定各线，故任一商曲线重数至多 3。加标记后重数只减小。所有该对的商点在同一配对分支，得界。对数为零的第 $i$ 轴恰占 $1/p$。从而原 (1) 的非零项比例至少
$$
 (1-1/p)^2-3D/((q_1+1)(q_2+1)).
 \tag{4}
$$

若 $p$ 在 $K$ 惰性则原约化超奇异。在任意固定的 $L_1$ 行上，值 $\mathscr F=0$ 的 $L_2$ 个数是
$$
    O_{n_0}((q_2+1)/p+\sqrt{q_2}).
 \tag{5}
$$
固定 $C_1=E/L_1$ 及其旧标记，则 $L_2$ 传到 $C_1[q_2]$ 的所有线，每条恰一次。超奇异满层 $q_2$-同源图在目标配对分支上的顶特征投影为常数平均，该分支约有 $pD$ 个点：Hasse 截面的简单零点恰为所有超奇异点，在满层每分支的度为 $(p-1)D$。满层免除自同构加权。令 $Z$ 为目标分支上 $\mathscr F$ 的零集，大小 $\le D$。邻接算子 $A$ 在各配对分支的常数空间以 $q_2+1$ 倍循环，正交余空间的算子范数至多 $2\sqrt{q_2}$。这里 $A$ 正规，因为反向边由对偶同源和可交换的标量 diamond $\langle q_2\rangle^{\pm1}$ 识别；全部非顶谱界为 Codogni–Lido Theorem 1.6（取 $H=\{1\}$ 的满层结论）。将 $\delta_{C_1}$ 与 $A1_Z$ 配对，主项 $(q_2+1)|Z|/((p-1)D)$，误差 $\le2\sqrt{q_2|Z|}$。这给 (5)。代回 (1) 后非零项比例为 $1-O_{n_0}(p^{-1}+q_2^{-1/2})$；两轴可互换。[Codogni–Lido, JNT 2026](https://www.sciencedirect.com/science/article/pii/S0022314X26000594)；[原文 Th. 1.6](https://arxiv.org/pdf/2308.13913)。

(4)–(5) 计数的是同一原导子矩中真正的非零项。(3) 同时给这些数据的精确消去关系。不同非零项求和后，原 $M(q_1,q_2)$ 的模 $p$ 非消失仍待证明。

