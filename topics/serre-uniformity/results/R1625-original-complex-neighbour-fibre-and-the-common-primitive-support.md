# R1625　非实邻元零纤维与原有理除点的共同原始支撑

2026-11-30，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1614–15 的四个固定 $d$、充分大的同指标 $p$ 及原全负分支 $B_p(G_d)=Z^p>1$。保同一 $A=A_d,F,G=G_d,U,\beta_p,\beta_U$ 和原二挠、$p$ 挠标记。这里 $\beta_p$ 是 R1614 对实际扭点 $P_F$ 定义的 Kummer 类；本篇不限制 R1366 的单位标量。写 $N=\{\ell:\ell\mid Z\}$。设
$$
 K=\mathbf Q(\sqrt{-d}),\quad K_0=\mathbf Q(\zeta),\quad
 \pi=1+2\zeta,\quad b_0=(p+\zeta)/\pi,\quad u=Nb_0=(p^2-p+1)/3 .
$$

## 1. 不依赖任何单位标量的固定 CM 邻近素数

在 $M_d:y^2=x^3+(3d)^3$ 用 $[\zeta](x,y)=(\zeta x,y)$。删固定有限集 $S_d$，含 $6d$、R1420 §1 的固定坏位、$U$ 的坏分母以及原三基点诸坐标或微分的坏位。记 $\mathcal Q$ 为 R1420 (NR.2) 的原始零纤维。对 $q\in\mathcal Q$，$q$ 在 $K_0$ 分裂，只在一个 $w\mid q$ 有 $[b_0]\bar G=O$，且 $\operatorname{Ann}(\bar G)=(b_0)$。令 $e_q=v_w(t_M([b_0]G))>0$，$t_M=-x/y,\ v_w(q)=1$。其实际点的有理阶为 $u$，所以 $(u,p)=1$ 及 $u>1$ 给 $[p]\bar G\ne O$，故 $q\notin N$。$p$ 惰于 $K_0$，也不是这样的 $q$。

R1420 (NR.1–2) 的证明只用固定曲线 $M$、$G$ 及理想约数格，不曾用该篇 §3 的单位标量。确切地，$\mathcal O_0/(b_0)=\mathbf Z/u$；对每个理想因子 $J$ 好分母的半权和为 $NJ\,\hat h(G)+O_d((\log p)^{C_d})$，作 Möbius 反演时非原始赋值残项只来自单一素理想幂，总量至多 $\tfrac12\log u$。唯一 $w$ 来自共轭差 $\zeta-\bar\zeta=\pi$ 和排除 $[\pi]\bar G=O$ 的固定坏位。于是
$$
 \frac12\sum_{q\in\mathcal Q}e_q\log q
   =\varphi(u)\hat h(G)+O_d(\tau(u)(\log p)^{C_d}).
 \tag{1625.1}
$$
在指定 $w$ 上实际作用于 $M$ 的普通 Frobenius 为 $\varpi_M=1+b_0g,\ g\in\mathcal O_0,\ N\varpi_M=q$，因为它固定 $\bar G$；这是同一 $K_0$ 位的射线条件。

原二标记定义 $M_2(x)=(ax+b)/(cx+e)$。在每个 $q\nmid 6dZ$ 取实际好整模型和整原始矩阵；矩阵可逆，三个 $ce_i+e$ 全为单位。$t_q=v_q(c)$ 在此规范下等于原两有序三根的仿射比之差的赋值（R1614 §2）。对上述 $\mathcal Q$，扭同构把 $G$ 送到 $E_0$ 上原 $P$，$[\pi]Q_i=P$。在容纳原基点和 $w$ 的共同未分歧延拓，
$$
    [p+\zeta]Q_i=[b_0]P,\qquad t_q=e_q .
    \tag{1625.2}
$$
两近点可取 $[-p]Q_i$ 和 $[\zeta]Q_i$，差的深度恰为 $e_q$；固定函数 $(1+Y)/2$ 在后者与在 $Q_i$ 的值相同，且该处微分为单位。共同改变一次 Legendre 排列，其导数仍为单位。故 (1625.2) 使用真实三标记，只用有序差本身，不要求三个单位根在 $H$、$\mu_p$ 在剩余域、或 $q$ 分裂于 $H$。

## 2. 固定同一个有理除点后，形式核中所有邻近位的总预算

设 $\beta_p=0$，则 $\mathcal E=F^{(D_F)}$ 上 $P_F=pR$，$R$ 是 R1615 的唯一有理非挠点，$\hat h(R)\ll_d1$。在任一 $q\notin S_d\cup N\cup\{p\}$ 且 $t_q>0$ 处，$a,e,\Delta_0,N_0$ 为单位。R1614 的 $x_F=a/c,\ D_F=\Delta_0^3/(c^3N_0)$ 给 $v_q(x_F)=-t_q,\ v_q(D_F)=-3t_q$。过 $T_q=\mathbf Q_q(\sqrt{D_F})$ 回未扭好 $F$，点 $P_F=(x_F,\sqrt{D_F})$ 在形式核，深度恰为 $t_q/2$（$v_q(q)=1$）。这里每个地方只分裂同一个全球平方类。$q\ne p$，故 $\bar R$ 在该好模型上要么为 $O$，要么阶恰为 $p$。若 $t_q$ 奇，$T_q$ 分歧，惯性固定剩余点却在未扭 $R$ 上取负，故 $2\bar R=0$，必为 $O$。若 $t_q$ 偶，可用未分歧单位扭的好整模型在 $\mathbf F_q$ 上读 $\bar R$；在这模型上亦有同一二择。

记 $\mathcal B$ 为以上**所有** $t_q>0$ 且 $\bar R=O$ 的地方。在这些地方，$[p]$ 在形式核是等距自同构，故 $R$ 的深度仍为 $t_q/2$。每个 $[k]R,\ k\ge1$ 的深度至少如此。R1615 §2 所用绝对局部高度经好扩域不变，故 $\lambda_q([k]R)\ge(t_q/2)\log q$，连分歧二次时也用这一半，不再乘扩域次数。以 $w_k=1-k/(M+1)$ 对 $k\le M$ 求和，左边 $\sum w_k\hat h([k]R)\ll_d M^3$；指定全部 $\mathcal B$ 的正项至少 $(M/4)\sum_{\mathcal B}t_q\log q$。其余潜在好位非负，$N$ 位及无穷位的加权下界由 R1615 (1615.4) 及 §3 的 Fejér 不等式总共为 $-O_d(p^2+M)$。取 $M=\lfloor p^{2/3}\rfloor$ 得
$$
 \sum_{q\in\mathcal B}t_q\log q\ll_d p^{4/3}.              \tag{1625.3}
$$
特别，所有指定好位中 $t_q$ 为奇者总量满足这个上界。并且在 $\mathcal Q^*=\mathcal Q\setminus\mathcal B$，$e_q=t_q$ 为偶，$\mathcal E$ 局部好，$\bar R\in\mathcal E(\mathbf F_q)$ 阶恰为 $p$。因此 (1625.1) 的右边扣 $O_d(p^{4/3})$ 后仍是其半权总量，$\gg_d p^2/\log\log(3p)$。在每个 $\mathcal Q^*$ 的同一好模型，$[p]R$ 的分母深度恰为 $e_q/2$，更小正指标没有分母。等价地，把 $\bar R$ 唯一提升为同一未分歧好模型上的 $p$ 挠点 $T_q'$ 后，$R-T_q'$ 的深度恰为 $e_q/2$。此处使用 $p$ 对 $q$ 可逆及有限 étale $p$ 挠专化；没有要求 $G$ 的阶 $u$ 含 $p$。

## 3. 两个 CM 域的定向比较，含惰性支

对 $q\in\mathcal Q^*$，令 $\epsilon_q=\chi_{D_F}(\operatorname{Fr}_q)$（先除 $D_F$ 的偶赋值取单位）。$\bar R$ 阶 $p$ 及原同扭的 $p$ 标记说明 $\epsilon_q\rho_{A,p}(\operatorname{Fr}_q)$ 有特征值一。若 $q$ 分裂于 $K$，真实 $A$ 的 Frobenius 在非分裂 Cartan 中，拈出一个 $\mathbf F_p$ 特征向量即迫其为标量。故 $\rho_{A,p}(\operatorname{Fr}_q)=\epsilon_q I$，$q\equiv1\bmod p$，$q=N_K(1+p\theta)$。若 $q$ 在 $K$ 惰性，$A$ 迹为零，特征值 $\epsilon_q,-\epsilon_q$，所以 $q\equiv-1\bmod p$。两支都有 $\rho_{A,p}(\operatorname{Fr}_q)^2=I$。

两支都迫 $q\ge c_dp^3$。反设 $q<c_dp^3$ 且 $c_d>0$ 取得充分小。由第一节同一 $\varpi_M=1+b_0g$ 得 $|g|\le(\sqrt q+1)/|b_0|$，故 $0\le N(\pi+\zeta g)<p/2$。此数模 $p$ 等于 $N(\pi\varpi_M)=3q$。惰性支给 $-3\bmod p$，已矛盾。分裂支给恰为三，故 $\pi+\zeta g=\pi v,\ v\in\mu_6$，$\varpi_M=v(1+pa_v)$，$a_v=\bar v(v-1)/\zeta$。由两个范数的等式，$|\theta|\le |a_v|+2/p$ 且 $p(N\theta-Na_v)=\operatorname{Tr}a_v-\operatorname{Tr}\theta$。六种 $a_v$ 固定，两整迹、整范数必须分别相等。非实 $a_v$ 与 $K\ne K_0$ 冲突；实 $a_v$ 则给整数平方 $q$。这是 R1420 §4 的双范数论证在当前分裂支的消费。惰性支只使用第一个范数，仍未将其冒充 $K$ 射线全裂。

## 4. 原伴随点同时可除时，同一实际邻位的固定仿射 Frobenius

再设 R1619 的 $\beta_U=0$。对**每个**上述好 $t_q>0$，用第1节同一 $q$ 原始矩阵。置 $d_U=c^4D_U=\Delta_0^3(e+cx_U)/N_0$，这是单位，$\bmod q^{t_q}$ 为 $a^3e$。对三个根逐一用 $e_i'\equiv(ae_i+b)/e$，有首一多项式恒等 $f_F((ax+b)/e)\equiv(a/e)^3 f_A(x)\bmod q^{t_q}$。因此
$$
 (x,y)\longmapsto ((ax+b)/e,y/e^2)
$$
给出原好 $A$ 到 $d_UY^2=f_F(X)$ 的模 $q^{t_q}$ 群同构，送 $U$ 到真实 $P_U$。这也是 R1619 §3 在 $q$ 的证明，此处不必把它与另一层 $p$ 挠标记认同。$P_U=pR_U$ 在好模型约化，故 $\bar U\in pA(\mathbf F_q)$。

令 $\mathcal A=\mathbf Q(A[p],p^{-1}U)$，含原固定有理 $U$ 的全部 $p$ 除点，取算术 Frobenius。在所用 $q$ 处 $p^{-1}U$ 为有限 étale，刚得的条件是其仿射 Frobenius 有不动点。在 $\mathcal Q^*$ 上，第三节另给线性部分平方为一；以该不动点计算平方即得
$$
       \operatorname{Fr}_q^2=1\ \text{于 }\operatorname{Gal}(\mathcal A/\mathbf Q).
       \tag{1625.4}
$$
特别在分裂 Cartan 且实际标量 $+I$ 的那些 $q$，整仿射域完全分裂；剩余 $\epsilon_q=-1$ 或惰性支仍容许非平凡对合。即使没有 $\beta_U=0$，前三节已独立成立。(1625.4) 是对于 (1625.1) 的同一实际有向质量，不是仅为某些 Chebotarev 共轭类预言存在别的素数。至今没有相反的原始偶深度质量上界；本篇没有推出这些原始素数有大量奇赋值，也未排两个全球 Kummer 类同时为零。

## root 独立核验

root 全文回读 R1420，区分其 (NR.1–2) 与后来使用单位标量的 §3：前两式的固定 CM 理想分母、原始 Möbius 卷积和唯一有向位都不需 $c=1$。原阶 $u$ 与 $p$ 互素，故这批实际位与 $Z$ 支撑不重合。把 R1420 的 $[p+\zeta]Q_i=[b_0]P$ 改写为 $[-p]Q_i$ 与 $[\zeta]Q_i$ 的差，原 $\lambda$ 在后一固定点的值和单位导数分别核查，才得到真实有序根比及 $t_q=e_q$，没有要求该位在 $H$ 全裂。

局部回到好未扭模型时，root 核 $v(x_F)=-t_q$、$v(\sqrt{D_F})=-3t_q/2$，形式深度确为 $t_q/2$。奇深的分歧对合在剩余点上既恒等又取负，结合 $p\bar R=0$ 才迫 $\bar R=O$。Fejér 的正地方项为 $M\sum t_q\log q/4$，其它地方的全部 Bernoulli 下界只亏 $O(p^2)$，统一的无穷余项亏 $O(M)$；除以 $M$ 后选 $M\asymp p^{2/3}$，得 (1625.3)。剩余偶深位的实际剩余 $p$ 挠及首分母深度均在同一有理除点上读取。

两个 Frobenius 分支另核：分裂 CM 的一个有理特征向量使非裂 Cartan 元成为实际 $\epsilon_q I$；惰性支只给迹零、$q=-1\bmod p$。小范数 $N(\pi+\zeta g)<p/2$ 在惰性支直接矛盾，在分裂支才退到六个范数三单位与原不同二次域的比较。伴随点的好仿射约化只用于推出 $\bar U\in pA(\mathbf F_q)$，再与实际线性平方一结合，得到同一仿射域中的 Frobenius 平方一。未把任一密度估计当作原始支撑上界，全文纸证，无数学程序。
