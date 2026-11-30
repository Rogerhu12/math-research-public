# R1626　同一原分母的四维高度排斥与四个指定扭点的全球非零择一

2026-11-30，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1614–15、R1619 原四域同指标全负分支，$B_p(G_d)=Z^p>1$，$p$ 充分大。固定 $A=A_d,F,U,\gamma,\alpha$、两个原标记及 $M_2(x)=(a x+b)/(c x+e)$。令 $V_i=iU,\ i=1,2,3$。写 $D_0=D_F,\ P_0=P_F$，依 R1619 §1 取
$$
 d_i=x(V_i)-x_A,\quad D_i=D_0d_i,\quad
 P_i=\big(M_2(x(V_i)),\,y(V_i)/d_i^2\big)\in F^{(D_i)}(\mathbf Q).
$$
令 $\beta_i$ 为该真点的 $p$-Kummer 类经原同扭标记之像，$\beta_0=\beta_p,\ \beta_1=\beta_U$。本篇证明
$$
             (\beta_0,\beta_1,\beta_2,\beta_3)\ne(0,0,0,0),
 \qquad \beta_i\in\operatorname{Sel}_p(A^{(D_i)}/\mathbf Q).
 \tag{1626.1}
$$
无需限制 $\omega(Z)$。另证明若 $\beta_0=\beta_1=0$，则没有 $\ell\mid Z$ 同时满足 $\ell\equiv1\bmod4$ 及 R1574 的 $b_\ell=0$。所有结论允许原其它单位、调节子及本位读数为零。

## 1. 对逐地方的完整格子作 Fejér 求和

固定次数界 $[T:\mathbf Q]\le D$，曲线 $\mathcal E/T$ 为 $F$ 的任意扭在 $T$ 的基变。沿 R1615 §2 的基变不变局部高度；$v\mid v_0$ 的权为 $n_v=[T_v:\mathbf Q_{v_0}]/[T:\mathbf Q]$，每个 $v_0$ 上权和为一，且每个 $n_v\ge1/D$。潜在好位贡献非负；每个 $v\mid\ell\mid Z$ 在局部 Tate 分裂扩域取分量角 $\theta_v(P)\in\mathbf R/\mathbf Z$（整组用同一定向），有 $\lambda_v(P)\ge D_v B_2(\{\theta_v(P)\})/2$，$D_v=6pm_\ell\log\ell,\ m_\ell=v_\ell Z$。有理绝对值延拓时这个 $D_v$ 连 ramified 的 $T_v$ 也不改。各无穷位在同一 $j(F)$ 的复基本域用相同周期面积的 $D_v=-\log|q_\infty|$，下界再减绝对常数 $C$。因此
$$
                 \sum_{\rm Tate,\infty} n_vD_v\ll_d p^2 .
 \tag{1626.2}
$$
这包括所有有极的 $j$ 地方；二扭其它坏位均潜在好。见 R1615 (1615.4) 及其中所引 Silverman AWS 2024，§7 (7.6)–(7.8)。

给 $\mathbf Z$ 无关的非挠 $R_1,\ldots,R_t\in\mathcal E(T)$，$\hat h(R_i)\le C_0$，且任一非零整数组合均非挠。对 $I_M=\{-M,\ldots,M\}$ 置 $w(k)=1-|k|/(M+1)$，乘积权 $w(\mathbf k)=\prod_i w(k_i)$，权和 $W=(M+1)^t$。给正整数 $b_i$，令 $Q_{\mathbf k}=\sum k_i b_i R_i$。只删 $\mathbf k=0$；其它点全合法。由 Bernoulli 的绝对收敛 Fourier 级数，
$$
 \sum_{\mathbf k\in I_M^t} w(\mathbf k)
      B_2\!\left(\left\{\sum k_i b_i\theta_i\right\}\right)
 =\sum_{n\ge1}{1\over \pi^2 n^2}
      \prod_i \left(\sum_{k\in I_M}w(k)e^{2\pi i n k b_i\theta_i}\right)\ \ge0 .
 \tag{1626.3}
$$
每个括号都是实非负的一维 Fejér 核。左边的原点项只是 $B_2(0)=1/6$，尚未向无穷的 $\lambda_v(O)$ 赋值。因此去原点后各 Tate/无穷位的 Bernoulli 总损失至多 $D_v/12$，无穷位的额外常数损失至多 $CW$。另一方面规范高度的平方根满足三角不等式，故 $\sum_{\mathbf k\ne0}w(\mathbf k)\hat h(Q_{\mathbf k})\le C_0 W M^2(\sum b_i)^2$。

取 $t=4$，指定任意一个实际 $\ell\mid Z$ 及任意 $v\mid\ell$。对每个 $\theta_i=\theta_v(R_i)$ 分别用抽屉原理取 $1\le b_i\le100M$ 使 $\|b_i\theta_i\|\le1/(100M)$。这些是全局整数，全格及其余所有位使用同一组。故指定点位的全部组合角离零至多 $4/100$，$B_2\ge B_2(4/100)>0$。加总全部地方，指定上位的正贡献 $\gg_D(W-1)6pm_\ell\log\ell$，其它位按 (1626.2–3) 最多损失 $O_d(p^2+W)$。所以
$$
 pm_\ell\log\ell\ll_{d,D} C_0 M^4+1+p^2/(M+1)^4 .
 \tag{1626.4}
$$
取 $M=\lfloor p^{1/4}\rfloor$，固定 $C_0,D$ 给 $m_\ell\log\ell=O_{d,D,C_0}(1)$。而所有实际 $\ell$ 均满足 $\ell\equiv-1\bmod p$，特别 $\ell\ge p-1$。因 $Z>1$，对充分大 $p$ 矛盾。因此在同一有界次数域及同一扭上不存在上述四个独立有界高度点。

## 2. 原三个平方类在同一基曲线上的实际纤维

基曲线是原固定的光滑亏格一曲线 $X_A(6)$，不是变动的 $F$。在固定源根域，取 R1614 有序根比 $u=(e_i-e_j)/(e_i-e_k)$ 及靶的 $u'$。$u'/u=(e_k-x_A)/(e_j-x_A)$ 给
$$
                         x_A=(u'e_j-u e_k)/(u'-u).
 \tag{1626.5}
$$
它是 $X_A(2)$ 上一次坐标；三尖 $u'=0,1,\infty$ 分别映至 $e_k,e_i,e_j$。此坐标在原曲线上是 $\mathbf Q$ 有理函数：把三个根以及相应靶根同时共轭，唯一的 $M_2$ 随系数共轭，靶的 Weierstrass 仿射换框不改变 $M_2$ 的极点；源始终用固定 $A$ 的有理框架。等价地，(1626.5) 在同步置换三根及靶 Legendre 坐标下不变。

特征零在完整二标记的非尖点，添加相容三挠基是有限 étale。粗模中央 $\{\pm1\}$ 使基与其负标记同一，但在三挠基上自由交换；这不增加分歧。$j=0,1728$ 的额外自同构均在二标记上非平凡：前者的三阶元循环三个非零二挠，后者的四阶元在二挠上模中心是换位。因此整个 $X_A(6)\to X_A(2)$ 只在尖有可能分歧。原 $x(iU)$ 互异，皆非二根且有限，故每个 $x_A=x(iU)$ 纤维中所有几何点都是简单零。

对 $\{1,2,3\}$ 的每个非空子集 $I$，固定双盖
$$
                     Y_I^2=\prod_{i\in I}\bigl(x(iU)-x_A\bigr).
$$
每个所选纤维上的零为一阶，正规化后分歧、几何连通；基亏格一，Riemann–Hurwitz 给光滑射影模型亏格大于一。Faltings 原 Satz 7 给各模型仅有限个 $\mathbf Q$ 点。实际专化的参数为 $\eta(-((p+1)/6)G_d)$，其中 $G_d$ 非挠，互异 $p$ 给互异参数。因此七个固定双盖只排有限多个 $p$；其后 $d_1,d_2,d_3$ 在 $\mathbf Q^\times/\mathbf Q^{\times2}$ 线性无关。这里不对随 $p$ 改动的双盖调用统一 Faltings 界。[G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. **73** (1983), Satz 7，印刷 p.365](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83.pdf#page=17)。

## 3. 固定四点以及原平方类域上的独立性

R1619 的分式恒等式对每个固定 $V_i$ 给 $\delta_2(P_i)=\gamma+i\alpha$，并有 $\delta_2(P_0)=\gamma$。$\gamma$ 在一个奇 $m_\ell$ 处有分歧，固定 $\alpha$ 在该处未分歧，故这四个二类都非零。每条有理扭无有理二挠，因此这些点非挠。除有限多 $p$，每个固定 $iU$ 在全部 $\ell\mid Z$ 都整、也不约化成二挠或零点，因为固定坏分子分母只能含固定素数，$\ell\ge p-1$。R1619 §§1–3 的各真实当地证明于是逐点适用：同一根差给中分量深度 $3pm_\ell$；分裂乘法位实际 Kummer 类零，非分裂处为原未分歧线；$p$ 位过真二次好域用有限平坦标记及反迹，$2,3,d$ 与其余位同 R1614 §4。故所列四个 $\beta_i$ 均属于各自的 CM 有限 Selmer 群。固定有理函数专化或 R1614 §5 给 $\hat h(P_i)\ll_d p^2$，常数对这四点统一。

如四个 $\beta_i$ 都零，在对应有理扭各有 $P_i=[p]R_i$，$\hat h(R_i)\ll_d1$。在 $T=\mathbf Q(\sqrt{d_1},\sqrt{d_2},\sqrt{d_3})$ 上把它们经真正扭同构搬到 $F^{(D_0)}$，域次数八。它们在 $\mathcal E(T)\otimes\mathbf Q$ 中分别在平凡及三个不同二次字符中，且均非零。对不同字符投影即得独立，故没有任何非零格点给挠点或 $O$。现在 (1626.4) 矛盾，得 (1626.1)。

原 $L=\mathbf Q(\sqrt{D_AD_0})$ 在某实际奇 $m_\ell$ 处有分歧，所有 $d_i$ 在每个 $\ell\mid Z$ 均为当地单位（R1614 (M2) 及上段固定点条件）。因此 $[LT:\mathbf Q]=16$。在原 $E=A^{(D_A)}$ 上，四 $\beta_i$ 可同时限制到 $\operatorname{Sel}_p(E/LT)$ 相应的独立字符位；限制核由核限制乘 $[LT:\mathbf Q]$ 为零。若 $\beta_0=\beta_1=0$，R1614/1619 另给 $s\ge3$ 与 $[p+1]U\equiv O\bmod p^2$。这时各固定 $[p+1](iU)\equiv O\bmod p^2$，R1619 §3 在对应原单位扭上说明 $\beta_2,\beta_3$ 在本位均零；至少一条是 $E/LT$ 的真非零严格类，与 R1614 的原 $\alpha_p$ 分属不同字符。没有把该新类放回较小的 $E/L$。

## 4. 已指定的两个原点同时可除时，原支撑失去一个局部组合

若 $\beta_0=\beta_1=0$，在 $\mathbf Q(\sqrt{d_1})$ 上取相应独立 $R_0,R_1$。按第2节已排有限例外后，二者因相反字符独立；即使单独处理 $d_1$ 为有理平方的情形，也可由同一有理扭上独立的 $\gamma,\gamma+\alpha$ 模二类及无有理二挠得到独立。取第1节的对称二维格，点改为 $[2k_0]R_0+[2k_1]R_1$，两乘子恒为二。令 $N_{00}$ 为至少在一个上位 $v\mid\ell$ 有两个 $2R_i$ 的 Tate 分量角皆零的实际 $\ell\mid Z$；每个这样的 $\ell$ 选一个上位，其权至少 $1/2$。在整格的全部非零组合同时取得 $B_2(0)=1/6$。与 (1626.3) 同样相加得
$$
  p\sum_{\ell\in N_{00}}m_\ell\log\ell
      \ll_d M^2+1+p^2/(M+1)^2 .
$$
取 $M=\lfloor\sqrt p\rfloor$ 给 $\sum_{N_{00}}m_\ell\log\ell=O_d(1)$，故充分大 $p$ 时 $N_{00}$ 为空。扭的同构只在相同 Tate 圆上变号，保持零角。当 $\ell\equiv1\bmod4$ 且 $b_\ell=0$，R1615 (1615.3) 与 R1619 (1619.1) 给两个有理扭都非分裂，两个有理除点的双倍均有零分量。故任一个如此实际 $\ell$ 的存在即迫 $\beta_0$、$\beta_1$ 至少一个非零。其余支撑组合以及两者皆不可由本篇指定独立判非零的情形仍保留。

**root 独立核验。** 对完整四维格逐项核 Fejér 的乘积非负、只删原点的损失、同一组 Dirichlet 整乘子在所有地方的使用及上界 $O(C_0M^8)$，除权后确得 (1626.4)，没有将秩或域次数吸入随 $p$ 改动的常数。回读 R1336 的真 $X_A(6)$ 及有限同源 $\eta$，核 $x_A$ 的有理下降和非尖纤维的简单性；七个双盖均固定且分歧，Faltings 仅用于各自固定曲线的有限有理点，原文 Satz 7 印刷 p.365 已亲读。真实点的二类、同扭有限局部条件、四个字符投影和 $L$ 的额外奇赋值分歧逐项保留。二维零角格给的是指定共同零组合为空，并未排除其它支撑。固定覆盖的有限例外未有效列出；(1626.1) 只判四类中至少一个，不能指定 $\beta_0$ 或 $\beta_1$，也不能把新字符放回原 $E/L$。全部为纸面证明，未运行数学程序。
