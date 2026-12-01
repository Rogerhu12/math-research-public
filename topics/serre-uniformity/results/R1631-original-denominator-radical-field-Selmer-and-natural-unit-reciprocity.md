# R1631：同一个原分母的 $p$ 次根域、真实 Selmer 类与类群商

2026-12-01，Astra-serre-24b8836b-20261126；o2_gaussian_resume，主代理独立审核。全文纸证。

**已证明所列根域、类群、范数及单位互反结论；O0–O6 仍 OPEN。** 沿 R1620 的原全负分支，充分大 $p$，$B_p=Z^p>1$，$\ell\mid Z\Rightarrow\ell\equiv-1\bmod p$，$\beta_0=\beta_F=0$。沿用其有理扭 $A_*=A^{D_F}$、$F_*=F^{D_F}$、原标记 $\phi_*$、唯一的 $P_F=pR$，以及
$$
V=A_*[p],\qquad \eta=\phi_*\delta_{p,F_*}(R)\in H^1(\mathbf Q,V),
\qquad \xi=\operatorname{im}(\eta)\in H^1(\mathbf Q,A_*)[p].
$$
$N=\{\ell:\ell\mid Z\}=N_{\rm sp}\sqcup N_{\rm ns}$ 按 $F_*$ 的真实 Tate 符号分，$B\subseteq N_{\rm sp}$ 是 R1620 的非零惯性集。$m_\ell=v_\ell Z$ 严格介于 $0,p$，$s$ 是同篇本位的实际深度，$\beta_0=0$ 已迫 $s\ge3$。以下取同一个正整数 $Z$ 的实 $p$ 次根，不逐位改根式或引入额外素因子。置
$$
 L=\mathbf Q(\sqrt[p]{Z}),\qquad k=\mathbf Q(\mu_p),\qquad
 J=k(\sqrt[p]{Z}),\qquad D=\mathbf Q(V),\qquad T=D(\sqrt[p]{Z}).
$$

## 1. 在有理根域将奇异集一次全部消去

任一 $\ell\mid Z$ 的归一赋值 $m_\ell$ 素于 $p$，任何 $\sqrt[p]{Z}$ 所在当地扩张的分歧指数都被 $p$ 整除。故 $[L:\mathbf Q]=p$，每个这样的 $\ell$ 在 $L$ 中只有一个位，完全分歧，剩余次数一。在 $\mathbf Q_\ell$ 上 $\ell\ne p$、$\ell-1$ 素于 $p$，全部单位是 $p$ 次幂；$[Z]$ 生成 $\mathbf Q_\ell^\times/\mathbf Q_\ell^{\times p}$。R1620.3 的精确 Tate 子群描述给
$$
  \eta_\ell=(\phi_*\circ\iota_{\mu_p})_*
                \big(3a_\ell[Z]\big)\qquad(\ell\in N_{\rm sp}).
$$
因此 $\eta$ 在 $L$ 的每个原分裂 Tate 位局部全零，包括原 $a_\ell=0$。非分裂 Tate 位原已是 $A_*$ 的好未分歧有限线；限制到这个全分歧扩域保持有限，且原非零未分歧值仍非零（剩余 Frobenius 不变，$V$ 在这里未分歧）。其它所有地方，包括 $p,2,3,d$，R1620 §2 的 $A_*$ 有限局部 Kummer 条件由点的限制保持。于是
$$
             \eta_L\in\operatorname{Sel}_p(A_*/L).
$$
$p$ 深度 $s\ge5$ 时该类在所有 $p$ 位局部为零。$B\ne\varnothing$ 及 $A_*$ 在 $B$ 的好未分歧有限线表明原 $\xi$ 在每个 $B$ 位的局部像非零，故在 $\mathbf Q$ 上阶恰 $p$；$\xi_L$ 属于 $\Sha(A_*/L)[p]$。

## 2. 同标记挠域上的两个扩张及其分歧

$D/\mathbf Q$ 的线性群 $\Delta$ 位于非分裂 Cartan 正规化子，阶素于 $p$；$V$ 不可约（原惰性 $p$ 的超奇惯性已不可约）。二次扭不改变正规化子。Weil 配对给 $k\subset D$。限制 $\eta$ 到 $D$ 得 $\Delta$ 等变的同态 $\eta_D:G_D\to V$；因为 $H^1(\Delta,V)=0$ 且 $\eta\ne0$，其像满 $V$。以 $M$ 为其核的固定域，$M/\mathbf Q$ 正规，$M/D$ 的标记群为 $V$。$M\cap T=D$：$T/D$ 为循环 $p$ 次（$D$ 在 $\ell\mid Z$ 未分歧，赋值仍素于 $p$），共轭模是 $\mu_p$。一个公共非平凡子扩张会给 $V$ 一个 $\Delta$ 稳定的一维商。因而
$$
        \operatorname{Gal}(MT/T)=V,\qquad
        \operatorname{Gal}(MT/D)=V\oplus\mu_p .
$$
两式为共轭模，$\operatorname{Gal}(T/D)$ 在第一群上作用平凡。这也证明 $\eta_L$、$\eta_J$ 是非零的 $V$-上同调类，因为其再限制至 $T$ 满射。

$D$ 上 $A_*$ 在每个 $q\ne p$ 有好约化：其 $j=j(A)$ 处处潜在好，在 $T_pA_*$ 上惯性像有限，有限像在模 $p$ 核 $1+pM_2(\mathbf Z_p)$ 中平凡（$p$ 奇，该群无挠）；用 Néron–Ogg–Shafarevich。故 $T$ 的每个非 $p$ 位都是好约化，局部有限 Kummer 类为未分歧。在 $\ell\in N_{\rm sp}$ 的每个位更是完全分裂，由 §1 的全零值即可。$\ell\in N_{\rm ns}$ 若原 $\eta_\ell\ne0$，则再限制到 $T$ 仍为非零未分歧：$D/\mathbf Q$ 的剩余次数素于 $p$，$T/D$ 依旧完全分歧 $p$；原 Frobenius 的 $+1$ 特征线在有限剩余扩张上的读取乘该素于 $p$ 的次数。其余 $\eta_\ell=0$ 的原非分裂位同样全分裂。

在真正本位，若 $s\ge5$，R1620.5 已给 $\eta_p=0$，故 $MT/T$ 在所有 $p$ 位完全分裂，处处未分歧。算术 Artin 便给实际的满射
$$
  \mathrm{Cl}(T)\big/\big\langle[\mathfrak w]:
    \mathfrak w\mid p\ \text{或}\ \mathfrak w\mid\ell\in N_{\rm sp}\
    \text{或}\ \mathfrak w\mid\ell\in N_{\rm ns},\ \eta_\ell=0
  \big\rangle\ \twoheadrightarrow\ V .
$$
以原固定实根把 $\Delta$ 提升为 $\operatorname{Gal}(T/L)$，右端沿该作用和相同 $\phi_*$ 运输；特别 $p^2\mid h(T)$。$T$ 含 $\mu_p$，无实位。若 $s=3,4$，R1620.5 给 $\eta_p\ne0$。原固定良好超奇模型在 $\mathbf Q_p$ 的惯性给 niveau 二基本特征及其 $p$ 次幂（R1424 §1、R1623 §1）；乘二扭的分歧二特征时，指数成为 $1+(p^2-1)/2$，与 $p^2-1$ 互素，未分歧二扭于惯性不变。故 $V|_{I_p}$ 仍不可约且无不变量。在 $D_w/\mathbf Q_p$ 限制的类非零（次数素于 $p$）。若在 $I_{D_w}$ 上为零，其同态由剩余 Frobenius 决定；原 $I_p$ 共轭在未分歧商上平凡，使该值在 $V^{I_p}$，矛盾。故其惯性像是非零 $I_p$ 稳定子空间，等于 $V$。加同一根式时，$I_{T_{w'}}$ 在 $I_{D_w}$ 中指数至多 $p$；其 $V$ 像仍 $I_p$ 稳定（原局部 $T$ 正规），若像零则 $I_{D_w}$ 上满 $p^2$ 的像经至多 $p$ 的商分解，矛盾。所以 $s=3,4$ 时 $MT/T$ 在每个 $p$ 位的惯性均满 $V$。此支给仅在 $p$ 可能分歧的 Artin 扩张，不能从本构造读出普通类群商。

## 3. 同一个 Weil–Châtelet 类的两种结果

$J/\mathbf Q$ 的群是 $\mathbf F_p\rtimes\mathbf F_p^\times$：$[L:\mathbf Q]=p$ 与 $[k:\mathbf Q]=p-1$ 互素，根的全体共轭为 $\mu_p\sqrt[p]{Z}$。记 $C=\operatorname{Gal}(J/k)$、$H=\operatorname{Gal}(J/L)$。由 $D/\mathbf Q$ 次数素于 $p$，$D\cap J=k$。所以
$$
                 A_*[p](J)=V^{\operatorname{Gal}(D/k)}=0 ;
$$
例如行列式一的惯性 Cartan 含 $-I$，它固定 $k$；亦可用辛行列式及原惰性惯性的满像。特别 $A_*(J)_{\rm tors}$ 的阶素于 $p$。

若 $\xi_L\ne0$，它是上文同一个非零的 $\Sha(A_*/L)[p]$ 元。若 $\xi_L=0$，则 $\xi_J=0$，而 $\xi_k\ne0$，因为 $[k:\mathbf Q]$ 素于 $p$。膨胀–限制把 $\xi_k$ 给为 $H^1(C,A_*(J))$ 的非零元素。若 $\operatorname{rank}A_*(J)=\operatorname{rank}A_*(k)$，则 $C$ 在自由 Mordell–Weil 格上平凡，有限无 $p$ 扭子群的全部高阶 $C$ 上同调为零，于是 $H^1(C,A_*(J))=\operatorname{Hom}(C,\mathbf Z^t)=0$，矛盾。非平凡的有理 $C_p$ 表示维至少 $p-1$。更确切地，令 $t$ 是 $A_*(J)\otimes\mathbf Q$ 中 $C$ 非平凡部分的有理标准表示重数。仿射群所有非平凡 $C$ 特征在 $\mathbf F_p^\times$ 下简传递，唯一这样的复不可约为维 $p-1$ 的置换增广表示，已在 $\mathbf Q$ 上实现；其 $H$ 不变量维一（$H$ 在 $p$ 个点上有两个轨）。余下各表示经 $G/C$ 分解，其 $H$ 不变量恰为原 $\mathbf Q$ 的不变量。因此
$$
\operatorname{rank} A_*(J)-\operatorname{rank}A_*(k)
=(p-1)\big(\operatorname{rank} A_*(L)-\operatorname{rank}A_*(\mathbf Q)\big)
=(p-1)t,\qquad t\ge1\quad\text{若 }\xi_L=0 .
$$
事实上 $\xi_J=0$ 与 $\xi_L=0$ 等价，因为 $[J:L]=p-1$。这给同一原 $Z$ 上的秩跳或指定 $\Sha$ 元；两种算术现象本身均未被原假设禁止。该普通 Selmer 类位于 $L$ 上；它在 $\mathbf Q$ 上仍有 R1620.6 的真实奇异坐标，不能据此直接给该有理行填写一个非零对偶值。

## 4. 去掉一个原素因子的局部范数与全球范数

对每个实际 $\ell_0\in B$，置 $Z_0=Z/\ell_0^{m_{\ell_0}}$、$L_0=\mathbf Q(\sqrt[p]{Z_0})$。由 R1620.4，充分大时 $B$ 至少有两个素数，其它 $q\in B$ 的 $m_q$ 素于 $p$，故 $[L_0:\mathbf Q]=p$，且在每个 $q\in B\setminus\{\ell_0\}$ 完全分歧、剩余次数一。$\ell_0$ 处 $Z_0$ 是单位 $p$ 次幂，$\operatorname{ord}_p(\ell_0)=2$ 给
$$
   L_0\otimes\mathbf Q_{\ell_0}
    \simeq\mathbf Q_{\ell_0}\times
       (\mathbf Q_{\ell_0^2}^{\rm unr})^{(p-1)/2}.
$$
因此 $\ell_0$ 处各分量的**局部**有限 Kummer 群的总核限制满到 $H_f^1(\mathbf Q_{\ell_0},V)$：第一分量即恒等映射。该目标是一维，因为 $A_*$ 是好约化、原 Frobenius 两特征值为 $1,-1$。

另一方面取任意 $y\in\mathrm{Sel}_p(A_*/L_0)$。由局部点范数和 Kummer 的函子性，$z=\operatorname{cor}_{L_0/\mathbf Q}y\in\mathrm{Sel}_p(A_*/\mathbf Q)$。在每个 $q\in B\setminus\{\ell_0\}$，好约化与全分歧 $p$ 使点范数在约化上为乘 $p$，$q\ne p$ 的形式核上乘 $p$ 可逆，故 $z_q=0$。R1620.6 同一自对偶行只剩 $3m_{\ell_0}a_{\ell_0} b_{\ell_0,z}=0$。前三因子均非零；好约化未分歧的 $+1$ 线到同一有理 Tate 商是同构，所以 $z_{\ell_0}=0$。得到对每个原 $\ell_0\in B$ 都成立的范数条件
$$
 \operatorname{loc}_B\operatorname{cor}_{L_0/\mathbf Q}
                  \mathrm{Sel}_p(A_*/L_0)=0.
$$
在去掉的素数处，这个全球有限范数像严格小于刚算的局部有限范数像。特别原 $A_*(\mathbf Q)$ 点若为该扩域中某点的迹，则其在全部 $B$ 地方皆可除以 $p$。尚未构造一个指定有理有限类在这些位非零。

## 5. 标记挠域的单位互反与自然表示分量

用算术 Artin（均匀元送算术 Frobenius）；群 $V$ 加法记号。$\ell\in B$ 时 $D_w/\mathbf Q_\ell$ 未分歧二次：原 Frobenius 迹零、行列式 $\ell\equiv-1\bmod p$，二特征值 $1,-1$ 各一次。给定原定向的 Tate 子线，记 $i_w:\mu_p\hookrightarrow V$ 为其在 $w$ 的运输，同一 $\ell$ 先选一个 Tate 同构，再到每个延拓；改整体号则 $i_w,a_\ell$ 一起翻号。$g\in\Delta$ 运输各 $w$ 时在源单位根和靶 $V$ 同时作用。对 $u\in\mathcal O_D[1/p]^\times$，令 $r_w(u)\in\mu_p$ 是 $\bar u_w^{(\ell^2-1)/p}$ 的唯一单位根提升。原实际同态 $\eta_D$ 与主理想互反给
$$
 \sum_{\ell\in B}3m_\ell a_\ell \sum_{w\mid\ell}i_w(r_w(u))
     =\sum_{w\mid p}\eta_D(\operatorname{Art}_w u)\quad\text{于 }V.
$$
逐位核号如下。设 $(a,b)=\operatorname{Art}_w(a)(\sqrt[p]b)/\sqrt[p]b$。单位 $\bar u$ 给未分歧根，因此 $(\ell,u)=r_w(u)$；Hilbert 交替性给 $(u,\ell)=r_w(u)^{-1}$。当地 $Z/\ell^{m_\ell}$ 是来自 $\mathbf Q_\ell$ 的 $p$ 次幂单位，所以 §1 的实际类给 $\eta_D(\operatorname{Art}_w u)=-3m_\ell a_\ell i_w(r_w(u))$。其它非 $p$ 位 $\eta_D$ 未分歧而 $u$ 为单位，主元的全 Artin 和为零，得式。在 $s\ge5$ 支右端全零；$s=3,4$ 保同一实际 $p$ 进 Artin 值。对有理单位输入，$\bar u_w\in\mathbf F_\ell^\times$ 且 $p\mid\ell+1$，左边逐位已零。

两个和都是 $\mathbf F_p[\Delta]$ 等变地从 $\mathcal O_D[1/p]^\times/(\cdot)^p$ 到 $V$。其中 $V$ 的等型分量恰有一份自然二维 $V$。确实 $\Delta$ 的阶素于 $p$，满非分裂 Cartan 和其非平凡共轭给 $V$ 绝对不可约且自同态环为 $\mathbf F_p$。Dirichlet 单位定理在有理特征零把自由单位给为 $\Delta/\langle c\rangle$ 置换表示去掉常数，其中 $c$ 为复共轭。$V$ 的素于 $p$ 特征提升在 $c$ 上有一个 $+1$ 特征值，故由 Frobenius 互反恰出现一次。有限群阶可逆，特征零格的各重数约模 $p$ 保持。$p$ 单位的附加赋值格在有理系数下是 $p$ 位的置换表示，由分解群含满惯性 Cartan，它不含 $V$；即使赋值格有有限指数，也不改变此重数。$p$ 幂挠单位的贡献至多一维圆分型，亦不是 $V$。因此任取全球单位并非都有信息，只需在这个同 $D$ 自然分量检验；任何给定 $\Delta$ 等变读取在这一分量上要么全零，要么同构。没有证成某个实际指定单位在支撑上的单项非零，也没有以别的二扭的 Robert 单位替换它。

## 来源及独立核验

- R1614、R1615、R1619、R1620：同一负分母、原实际局部标记、非零惯性系数与全部深度分支；本篇所有符号来自这些原对象。
- R1424、R1623：真实本位的 niveau 二惯性及同一不可约自然模；不把另一个二次扭的单位代入此模。
- J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), v4.03，V §5，Proposition 5.2、Theorem 5.3（印 pp.178–179）：当地 Artin 的全球拼合及主元互反。本文 §5 明定自己的 Hilbert 变量顺序并直接核负号；同书 VII §3（印 p.209）给单位对数的等变置换超平面。
- J. S. Milne, [Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf), v3.08，Theorems 5.9、5.11：单位对数满格与 S-unit 赋值格。自然模的重数由本文显示的 Frobenius 互反和素于 p 的整表示约化推出。
- J. S. Milne, [Complex Multiplication](https://www.jmilne.org/math/CourseNotes/CM.pdf), §6，Proposition 6.10、Theorem 6.12（印 pp.50–51）：好约化有限 Kummer 的剩余读取及 Néron–Ogg–Shafarevich；后者原归 Serre–Tate 1968, Theorem 1。

主代理逐式独核同一根式的全部当地分解、两扩张的不可约模无交、s=3/4 的满本位惯性、仿射群有理表示的秩恒等式、去一素因子的局部/全球范数差、单位式的 Artin 负号及唯一自然表示分量。原本位项、所有零支及不同扭字符保留。本文没有构造原有理普通 Selmer 行的指定非零值，也没有把秩增长或 Sha 元当矛盾。未执行数学程序、未重跑已登记探针。
