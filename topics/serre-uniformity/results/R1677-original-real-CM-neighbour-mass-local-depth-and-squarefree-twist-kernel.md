# R1677　同一 Möbius 除点的实方向偶切触质量、本位深度与扭曲的平方自由核

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1614、R1620、R1675 原四域，取充分大 $p$、全负 $B_p(G_d)=Z^p>1$、$\beta_F=0$。记 $A=A_d,\ F_*=F^{(D_F)},\ E=A^{(D_F)},\ P_F=pR$；$R$ 是同一个有理非挠点，$\widehat h(R)\ll_d1$。$N=\{q:q\mid Z\}$。这里研究的素数在 $N$ 外，但来自同一标记的两个有序二根三元组及同一原曲线 $F$。

固定 $E_0:Y^2=X^3+1$，$P$ 为 $G_d$ 在原二次域上的同构像，$\zeta=\zeta_3,\ \pi=\sqrt{-3},\ [\pi]Q=P$ 取 R1366 的任一指定原像。$Q$ 非挠。令 $L$ 为含这组固定标记、$\zeta$ 及固定 $M_d\to E_0$ 扭同构的固定 Galois 域（它把 $G_d$ 送到 $P$）。变化的 $F_*\to F$ 同构只在各处另取的至多二次域上使用，$n_w=[L_w:\mathbf Q_q]/[L:\mathbf Q]$。所有赋值延拓 $v_q(q)=1$。对 $a=0,1,2$ 写
$$
       Q_a(p)=[p+\zeta^a]Q,\qquad
       H_a(p)=N_{\mathbf Q(\zeta)/\mathbf Q}(p+\zeta^a)\,\widehat h(Q).
$$
取固定有限集 $S_d$，含 $2,3,d$、$L$ 的分歧、原标记的所有坏素数、$P$ 约化为 $O$ 的素数，以及使某两个 $\zeta^aQ$ 碰合、$Y$ 于这些点分歧或所用好微分比例不是单位的素数。下文 $q\notin S_d\cup N$ 时取 R1614.(M3) 的有理整数 $t_q=v_q(c)$：此处的 $c$ 是归一原始 Möbius 矩阵的左下项，归一容许乘单位。只对 $t_q>0$ 考虑切触。可用任何一处有序二根域的同标记交比读它。

称 $q$ 合条件，若 $q\notin S_d\cup N\cup\{p\}$，$t_q$ 正且偶，在未分歧扭的好模型上 $\bar R\in F_*(\mathbf F_q)$ 具有准确阶 $p$。对每个 $a$ 都有
$$
 \boxed{\quad
 \sum_{\substack{q\ {\rm 合条件}\\w\mid q,\ \overline{Q_a(p)}=O}}
       n_w\,t_q\log q=H_a(p)+O_d(p^{4/3}).
 \quad}                                                              \tag{1677.1}
$$
每个这样的 $q$ 在 $K=\mathbf Q(\sqrt{-d})$ 惰时为 $-1\bmod p$；在 $K$ 分裂时为 $1\bmod p$ 且 $q\ge(p-1)^2$。在 (1677.1) 的 $a=1,2$ 两行还必有 $q\equiv1\bmod3$。另外同一扭的平方自由核满足
$$
 \log\operatorname{rad}(|D_F|_{\rm sf})\ll_d p^{4/3},
       \qquad (s-2)\log p\ll_d p^{4/3},\quad s=\mathrm{depth}_p([p+1]G_d).
                                                                         \tag{1677.2}
$$
R1625 §§1–3 已在相同的 $\beta_F=0$ 假设下证明非实本原理想支撑的偶切触质量和 $q\gg_d p^3$，并对所有 $q\ne p$ 的形式核给出 (1625.3)。本文补入 $a=0$ 的实方向（含本位）、逐个完整邻点的质量与 (1677.2)。具体地，对 $a=1,2$ 取 $b_a=(p+\zeta^a)/\pi$，则 $Q_a(p)=[b_a]P$；在 R1625 (1625.2) 的本原位及其共轭上，其 $e_q$ 就是下式 (1677.4) 的 $t_q$。非实本原支撑的原下界不另作新结论。这里 $|D_F|_{\rm sf}$ 是有理平方类唯一带符号平方自由整数代表的绝对值。这些估计不要求固定 $\#N$，亦不调用变化曲线上的 Lang 型猜想。

## 1. 同一规范下潜在好位的形式深度总预算

在 $q\notin S_d\cup N$ 取两曲线的好整方程，把二根两两配对。R1614 §2 证明，若 $c$ 为非单位，则 $\Delta_0$ 为单位，矩阵的两个对角元及所有 $ce_i+e$ 为单位，且
$$
        v_q(x_F)=-t_q,\qquad v_q(D_F)=-3t_q,\qquad
        t_q=v_w(u'-u) .                                                  \tag{1677.3}
$$
若 $c$ 为单位，$D_F$ 在此的平方类估值为零。$u',u$ 是这两个有序好三元组的相同 Legendre 参量；两者及其与一之差全是单位，换共同的六种交比排列保深度。在所选原标记可取 $u=(1+Y(Q))/2,\ u'=(1+Y([-p]Q))/2$。因此 $t_q>0$ 在每个 $w\mid q$ 恰对应 $[-p]\bar Q=\zeta^a\bar Q$ 的一个 $a$。三点不同，$\partial Y/\partial\omega=3X^2$ 在此为单位。好形式群的整平移及 étale 坐标给
$$
  v_w\bigl(T(Q_a(p))\bigr)=t_q \quad\text{在该支},\qquad T=-X/Y.       \tag{1677.4}
$$
每个 $q$ 的 $t_q$ 自身有理，与 $w$ 无关；$a$ 在不同 $w$ 处可以变化。

对 $q\ne p$ 直接用 R1625 §2 的同一除点：在 $\mathbf Q_q(\sqrt{D_F})$ 回到好 $F$ 时，$P_F$ 的形式深度为 $t_q/2$。若 $t_q$ 奇，分歧惯性在未扭 $R$ 上取负、在剩余点上平凡，故 $2\bar R=p\bar R=O$；若 $t_q$ 偶则在原未分歧好扭中读 $\bar R$。只要 $\bar R=O$，$[p]$ 在好形式核上等距。这正是 (1625.3) 的例外集与绝对高度规范。以下在同一预算里另计本位。

令 $\mathcal E$ 为所有 $q\notin S_d\cup N\cup\{p\}$ 中 $t_q>0$ 且在该好扩域 $\bar R=O$ 的集合。$p$ 处 R1614.(M3)、R1620 给 $s\ge3$，在真好扭分裂域 $\operatorname{depth}_p(R)=s/2-1$。对每个非零整数 $j$，好形式群的 $[j]$ 是无常数整幂级数，故在任一这些位 $[2j]R$ 的深度至少是 $R$ 的深度。用与 $\widehat h$ 相容的绝对局部 Néron 高度，在好模型形式核上
$\lambda_q([2j]R)=-\log|T([2j]R)|_q$。即使有理扭曲模型原为加性，仍在好扩域的**同一同构不变规范**下计算：趋近零点的规范为 $\tfrac12\log|x|-\tfrac1{12}\log|\Delta|$，坐标与判别式缩放的两项同步抵消，好模型的 $\Delta$ 为单位。所有共轭上位深度相同，绝对权之和是一，不能在分歧二次扩域后额外除二。见 R1615 §2 及 [Silverman, AWS，§7 (7.6)–(7.8)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=40)。

现在取 $[2h]R$，$0\le h\le M=\lceil p^{2/3}\rceil$，$J=M+1$。对 $h\ne h'$，每个实际有序差点在这些好扩域的总局部高度至少为
$$
          \tfrac12\sum_{q\in\mathcal E}t_q\log q+
                              (s/2-1)\log p .
$$
其余潜在好位非负。$N$ 与复位的全 Bernoulli 和由正 Fourier 系数非负，去掉对角损失 $O_d(Jp^2)$，复基本域的其余乘积统一只损 $O(J^2)$（R1615.4、R1632 §1、R1675 §1）。这些地方的局部高度没有在 $O$ 取值。所有差点互异于 $O$，各高度 $\le4M^2\widehat h(R)$，故
$$
              \sum_{q\in\mathcal E}t_q\log q+(s-2)\log p
                        \ll_d M^2+p^2/M+1\ll_d p^{4/3}.                  \tag{1677.5}
$$
在 $N$ 上 R1614.(M2) 给 $v_q(D_F)=6p m_q$ 为偶；有限 $S_d$ 对平方自由核只贡献固定常数，$p$ 至多贡献 $\log p$。其它奇赋值素数全含于 $\mathcal E$，由此得 (1677.2)。

## 2. 每个固定 CM 标记的总分母质量

每个 $Q_a(p)$ 非零非挠，且其规范高度准确等于 $H_a(p)$。在固定 $E_0$ 上 $h(X(Q_a(p)))/2=H_a(p)+O_d(1)$。对 $q\notin S_d$ 的每个位，绝对局部量 $\tfrac12\log^+|X(Q_a(p))|_w$ 在非形式盘为零，在形式盘为 $v_w(T(Q_a(p)))\log q$。无穷位的和为 $O_d((\log p)^{C_d})$：在每个固定复格中用 $Q$ 的一个固定椭圆对数 $z_Q$、两个固定周期，取最近格点。系数为 $p+\zeta^a$ 及两个 $O_d(p)$ 的整数；线性形式非零因 $Q$ 非挠。David Théorème 2.1 的底域、曲线、三个复对数及其点均固定，系数高度 $O_d(\log p)$，从而得到所写界。在不靠近极点的紧部则直接有界。参 [S. David, *Minorations de formes linéaires de logarithmes elliptiques*, Théorème 2.1，印 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf#page=11)、R1396 §4。

固定有限 $w\mid S_d$ 的贡献也是 $O_d(1+\log p)$。在固定好扩域取足够深、形式对数等距的开子群，取固定非零整数 $h$ 将 $Q$ 送入其中。若 $Q_a(p)$ 进入更深的盘，则 $[h]Q_a(p)$ 的对数同时是 $h\log Q_a(p)$ 和 $(p+\zeta_w^a)\log([h]Q)$。$\log([h]Q)$ 非零固定，$\zeta_w$ 是此处同一 CM 微分的本位像。因此深度至多常数加 $v_w(p+\zeta_w^a)=O_d(\log p)$，后者由非零有理范数 $\le(p+1)^2$ 直接得出。不入深盘时原横坐标有界；换回原固定坐标只改常数。

在 $q\in N$，$[p]\bar P=O$ 且 $\bar P$ 阶 $p$（R1457 §2）。如 $\overline{Q_a(p)}=O$，再乘 $[\pi]$ 得 $[p+\zeta^a]\bar P=O$，从而 $[\zeta^a]\bar P=O$，矛盾。故所有 $N$ 都没有进入任何一行。$p$ 处好，$\mathrm{Fr}_p^2=[-p]$ 且 $\bar Q$ 属 $\mathbf F_{p^2}$（R1614 §3）。故 $a=0$ 的形式深度正是 $s$，$a=1,2$ 则由固定三点不碰合而不在形式核。$s\log p=O_d(p^{4/3})$ 已独立由 (1677.5) 付清，没有假设 $s$ 随 $p$ 一致小。

于是 $q\notin S_d\cup N\cup\{p\}$ 的总分母质量对每个 $a$ 是 $H_a(p)+O_d(p^{4/3})$。用 (1677.4) 逐位换成 $t_q$；若 $q$ 不合条件，所有进入该行的 $q$ 都在 $\mathcal E$，其权和受 (1677.5) 控制。这证明 (1677.1)。这里一个 $a$ 的 $H_a(p)\asymp_d p^2$；没有从三行之和大推出每行都大。

## 3. 当地 Frobenius 与固定 CM 方向

在 (1677.1) 的每个 $q$，$F_*,E$ 都好，原 $\phi_*$ 给剩余 $p$ 挠的 Frobenius 共轭。$\bar R$ 是在 $\mathbf F_q$ 上定义的准确 $p$ 挠点。若 $q$ 在 $K$ 惰，$A$ 的 CM Frobenius 迹零，未分歧扭 $E$ 的迹也为零，因此 $p\mid q+1$。若 $q$ 在 $K$ 分裂，$E[p]$ 的此 Frobenius 属于非分裂 Cartan $\mathbf F_{p^2}^\times$，其作用为域乘法；有非零不动向量即为恒等。于是 $E(\mathbf F_q)$ 含全部 $E[p]$，$q\equiv1\bmod p$；Hasse 上界 $p^2\le(\sqrt q+1)^2$ 给 $q\ge(p-1)^2$。这使用同一 $D_F$ 的当地未分歧扭。

最后若 $q$ 在 $\mathbf Q(\zeta)$ 惰，局部算术 Frobenius 将 $\zeta$ 交换为 $\zeta^2$。在固定域中 $\sigma P=\pm P,\ \sigma\pi=\pm\pi$ 给 $\sigma Q=\pm Q+T_0$，$T_0\in\ker[\pi]$。$p+\zeta^a$ 在该核上作用为 $p+1\equiv0\bmod3$。若 $a=1$ 或 $2$ 的 $\overline{Q_a(p)}=O$，取同一 $w$ 的 Frobenius 迫另一个非实方向也在该盘。相减得 $[\zeta-\zeta^2]\bar Q=O$，即 $\bar P=O$，与固定坏集外的有限非零初值矛盾。故非实两行每个有贡献的 $q$ 还在 $\mathbf Q(\zeta)$ 分裂。

R1625 §3 的双 CM 范数已在非实本原子集上给出更强的小素数排除。本文 (1677.1) 计每个完整邻点的赋值质量，所给新界包括实方向、本位和扭的平方自由核；它不限制全部合条件素数的数目，也没有排除 $\beta_F=0$。

## 独立核验

root 全文核修订稿，亲回读 R1625 的完整原始支撑和形式预算，明确本篇新增的是实方向、本位深度及平方自由核；非实本原质量和小素数排除不重复登记。固定 L 只容纳 G_d 的固定标记及固定扭同构，变化 F_* 的好二次域逐处另取。原 P 约化 O、Y 微分及标记碰合的固定坏位均已列入。绝对局部高度的坐标/判别式两项同步缩放，分歧二次处没有额外二分之一；p 处的 s/2−1 在同一全部有序差预算中独立付清。逐臂分母高度、固定复对数及坏位范数、N 不贡献、非实 Frobenius 交换的论证分别核对。David Théorème 2.1 与 Silverman AWS §7 的原文已回读；全部纸证，无数学程序。

O1 对冻结修订 9382a16311581f7014dfbf70698aec6aebd855d2 与旧稿逐段比对，独核 PASS：实臂 p 位经 π 的单位微分与原 [p+1]G_d 同深 s；全部差点在 p 和各例外 q 的权重同算，N 的 6pm_q 为偶，平方自由核只计奇 t_q、固定坏位和 p。去重后的新增范围与正文一致。
