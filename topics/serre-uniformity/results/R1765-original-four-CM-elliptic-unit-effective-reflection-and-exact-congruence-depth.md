# R1765　四个固定 CM 剩余表示的真椭圆单位、有效反射类群消失和有理同余的最高整层

取 R1335–36 的四条固定参考曲线 $A=A_d$，$K=\mathbf Q(\sqrt{-d})$，$d=19,43,67,163$，$\alpha=\sqrt{-d}$。$A$ 有全环 $\mathcal O_K$ 复乘，原极小判别式 $-d^3$。取 $p>37$ 在 $K$ 惰性；仅在 $(d,p)=(163,181)$ 暂不作结论。在原 $p\equiv11\bmod12$ 支没有此例外。令 $F/\mathbf Q$ 为任意椭圆曲线，给定**全局** $G_{\mathbf Q}$-同构 $i:F[p]\simeq A[p]$；只在本位同型不够。设
$$
  s=\min_{q:\,v_q j(F)<0}v_p(-v_qj(F)),\qquad \min\varnothing=\infty .
$$
则 $s\ge1$，给定的 $i$ 可相容提升到模 $p^s$，且 $s<\infty$ 时不可提升到模 $p^{s+1}$。$s=\infty$ 时 $F$ 在 $\mathbf Q$ 上同构于 $A$ 或其 $-d$ 二次扭，二者均可发生。因此在原四个剩余标记中，整数 $j$ 的非 CM 分支全部排除；一般非整数 $j$ 的同余深度由最浅的实际 Tate 分母决定。R1426 已对充分大但剔除一个固定同余理想的未计算因子的 $p$，证明严格伴随互补为零。本篇给出固定、可算的椭圆单位、完整除法域上另一实际类群分量的消失、显式素数范围，及任意 $F$ 的整层双向结论。没有用该同余理想作输入。

## 1　同一个线性域与模型上的实际单位

写 $L=\mathbf Q(A[p])=\mathbf Q(F[p])$，$C=\operatorname{Gal}(L/K)=\mathbf F_{p^2}^{\times}$，$\Delta=\operatorname{Gal}(L/\mathbf Q)=C\rtimes\langle\tau\rangle$，$\tau$ 取复共轭。好超奇异 CM 的 $p$ 惯性满 $C$，剩余域 Frobenius 交换两个惯性角色；因此 $L$ 有唯一 $p$ 位，剩余域 $k=\mathbf F_{p^2}$，绝对分歧指数 $e=p^2-1$。这也从 Rubin Cor.5.20 和本位 LT 直接得到。令 $M=L^{\mathbf F_p^\times}$，$\mathcal G=\operatorname{Gal}(M/\mathbf Q)$。在 $\operatorname{ad}^0 A[p]$ 有
$$
 \operatorname{ad}^0=\mathbf F_p(\epsilon_K)\alpha\ \oplus\ W,\qquad
 W=\{z\mapsto b z^p:b\in k\},\qquad V=W^\vee(1).
$$
$W$ 的两个惯性角色是 $\gamma^{\pm(p-1)}$，$V$ 的是 $\gamma^2,\gamma^{2p}$；$\gamma$ 是 $C$ 在 CM 切向上固定的嵌入。$M$ 是射影域，$V$ 单位则在含 $\mu_p$ 的完整 $L$ 上取。

令
$$
 f_\alpha(X)=\prod_{0\ne T\in A[\alpha]/\{\pm1\}}(X-x(T)),\qquad
 U_d=\frac{1}{2d}\sum_{0\ne T\in A[\alpha]}x(T).
$$
乘积指标只取非零核点的正负对。核及原短式坐标在绝对 Galois 下稳定，所以 $f_\alpha\in\mathbf Q[X],U_d\in\mathbf Q$。选任一 $P\ne O\in A[p]$ 和标量 $c\in\mathbf F_p^\times$ 满足 $c^2\ne1$（可取 $c=2$），$\sigma_c P=[c]P$。以下是域中真正的一个元素：
$$
 u(P)=f_\alpha(x([c]P))/f_\alpha(x(P))\in\mathcal O_L^\times.                \tag{1}
$$
在任一 $q\ne p$ 上，$A$ 潜好，有限惯性作用在辅助 $T_p$ 上的阶素于 $p$，在 $L$ 上模 $p$ 平凡便已平凡；由 NOS 得好模型。也可再作有限底换使 $T$ 均有定义，检查赋值后反降。所用函数的水平除子只含 $\ker\alpha$ 与 $O$。$P,[c]P$ 均约化为精确 $p$ 阶，任一 $\alpha$ 核点约化后阶整除 $d$，所以两个评价都避开整个水平除子，**包括 $q=d$ 时核点可能约化到 $O$**。真好模型的特纤只有一个几何分量，原短式的任何垂直除子在两评价中贡献相同，故相除为单位。这同时处理 $2,3$ 及原短式的变换。唯一 $p$ 位被 $\sigma_c$ 保持，两赋值相同。两真值在特征零皆非零。

于 $p$ 用好短式 $\omega=dx/(2y)$，$v=x^{-1/2}$ 取在 $O$ 与 $\int\omega$ 同切向的根。它是整参数（在 $p>3$ 可由 $-x/y$ 开单位平方根）；形式上 $z(v)=\int\omega=v+O(v^5)$。在本位 CM 形式群取 $\mu_e\subset\mathcal O_{K_p}^\times$ 的真作用，置
$$
 T(v)=e^{-1}\sum_{a\in\mu_e}a^{-1}[a]^*v.
$$
这是整参数，$[a]^*T=aT$。特征零只比较至四次：$z([a]^*v)=az(v)$，得 $[a]^*v=av+O(v^5)$，所以 $T=v+O(v^5)$、$x=T^{-2}+O(T^2)$，余项整。$T(P)$ 是 $L_p$ 的一致化元：好超奇异的 $[p](v)/v$ 的首项 $p$，模 $p$ 在 $p^2-1$ 次始取单位；Weierstrass 准备得起点到底点的斜率 $-1/e$。此处没有把加性对数代到非零挠点。$c$ 在 $p$ 挠点的作用可用其 LT Teich 提升 $[c]_{\rm Teich}$，因为二者相差 $p\mathcal O_{K_p}$。于是
$$
 f_\alpha(x(T))=T^{1-d}(1-dU_d T^2+O(T^4)),\qquad
 \frac{u(P)}{[c]_{\rm Teich}^{\,1-d}}=
  1-d\bar U_d(c^2-1)T(P)^2\pmod {T(P)^3}.                               \tag{2}
$$

R1763 §4 在同一短式上证明 $U_d=-A_\Lambda$（$\zeta$ 准周期的复线性部分）。可给出精确例外：Bannai–Kobayashi §4 Fig.1 在 $y^2=4x^3-g_2x-g_3$ 上列四个 $A_\Lambda=e_2^*$ 为 $2v_0,12v_0,38v_0,724v_0$；此处 $v_0$ 表的有理缩放，与上段参数无关。$12g_2=c_4=-dt_0$，R1335 的 $t_0=-96,-960,-5280,-640320$；故 $g_2/d=8,80,440,53360$，逐行正好是表内 $v_0^2$ 的系数，得 $v_0^2=1$。$g_3$ 决定其号，以下只用单位性。因 $724=4\cdot181$，(2) 在本文范围全部非零。[Bannai–Kobayashi，Duke Math. J. 153 (2010)，Fig.1 与表下说明](https://arxiv.org/pdf/math/0610163#page=49)。

## 2　完整 $V$ 单位分量与真正浅坐标

设 $\mathcal U=\mathcal O_L^\times/(\mathcal O_L^\times)^p$，$U_j=1+\mathfrak p_L^j$ 指唯一 $p$ 位的局部高单位。将局部单位除去其剩余 Teich 值，不改 Kummer 类。此操作与 $\Delta$ 等变。$U_1^p\subset U_3$（二项展开，$p>37$），$U_1/U_2$ 的惯性角色是 $\gamma,\gamma^p$，不含 $V$。$V$ 的整个中央等型幂等元 $e_V$ 可在 $\mathbf F_p[\Delta]$ 取，因 $p\nmid|\Delta|$。故 $V$ 分量有典范的浅层映射至 $U_2/U_3$。该商为 $k$，惯性乘 $\gamma^2$，反射为 $z\mapsto b\bar z$，$b\bar b=1$（取阶二反射）。任意此种反射在 $k^\times$ 变量变换下彼此同构，由有限域 Hilbert 90；它确是 $V$，包括对偶时反射可能有的负号。因而 $e_V$ 在此商上恒等，(2) 给非零真类，其全轨张满。Dirichlet：$L$ 全虚，单位有理表示是在复共轭的二阶稳定子上的置换表示减去常数，$V^\tau$ 一维、$V$ 绝对不可约。使用 $\gamma\mapsto[\gamma]^2,\ \tau\mapsto$ 半线性反射的整提升，其特征值互异，$p\nmid|\Delta|$；整中央幂等元作用的自由格秩二（见 R1733 §6）。根单位的 $p$ 挠型是行列式 $\gamma^{p+1}$，不含 $V$，故
$$
            (e_V\mathcal U)\ \xrightarrow[\rm loc]{\sim}\ U_2/U_3.          \tag{3}
$$
特别这与 R1733 在同一全局 $L$、$n=1$、整数 $j(F)$、$p$ 至多二次好超奇异的两 Miller 单位推出的整个 $V$ 局部零直接矛盾。下面去掉首次层和本位附加假设。

## 3　用完整导子的 Euler 单位消去另一实际类群分量

在 $C$ 上记 $\chi$ 为 $\mathbf Z_p$ 不可约表示，绝对角色为 $[\gamma]^2,[\gamma]^{2p}$，系数环 $\mathcal O_{K_p}$。其中央等型投影与上段对 $V$ 的投影相同：两个角色不同且被反射交换，诱导的绝对不可约表示只有这一种。令 $\psi$ 为 $A/K$ 的原 CM Hecke 角色。外 $d$ 好，$\mathfrak d=(\alpha)$ 处在 $K$ 上的驯惯性为 $\{\pm1\}$ 且非平凡（R1426 §1 的原四阶惯性平方），故其完整有限导子为 $\mathfrak d$。$\psi$ 有限部分在 $(\mathcal O_K/\mathfrak d)^\times$ 上取 $\{\pm1\}$，在 $-1$ 的值为 $-1$，因 $\psi$ 是理想角色、在主元上的无限型为一次。$K$ 类数一。

Rubin §7.1 之 $\Theta_b$ 表示对理想 $(b)$ 平滑的原有理函数。$\Theta_\alpha(P)$ 为与 $P$ 无关的常数乘 $f_\alpha(x(P))^{-12}$，故 $\Theta_\alpha^{\sigma_c-1}(P)=u(P)^{-12}$。$\alpha$ 整除完整导子，不能把它直接当 Rubin §8 的许可平滑。选 $b\in\mathcal O_K$ 满足 $b\equiv\alpha\bmod p$、$b\equiv1\bmod 6\mathfrak d$，故 $(b,6p\mathfrak d)=1$。记 $[b]$、$[\alpha]$ 在偶函数的 $p$ 点评价中表示 $C$ 中以相同剩余标量乘点的群作用；不会因定义于坏素的 Frobenius 而未定义。按两端的除子比较，
$$
       (Nb-[b])\Theta_\alpha=(d-[\alpha])\Theta_b
$$
在配上 $\sigma_c-1$ 后成立；此处为乘法群的加法记号，常数量因子已消。具体在曲线上以 $\Theta_\alpha(z)^{Nb}/\Theta_\alpha(bz)$ 同 $\Theta_b(z)^d/\Theta_b(\alpha z)$ 比较，两除子相同。$\chi$ 两绝对角色在 $b,\alpha$ 的模 $p$ 值均为 $-d$；$Nb=d\bmod p$，故两群环因子在 $\chi$ 上都为单位。

现取 Rubin 原来 Def.8.1 的 $P=\xi(\Omega/\psi((p)))$、$S=\xi(\Omega/\alpha)$。换任一 $P\ne0$ 只取 $C$ 共轭。$S$ 的射线轨 $H=\{\psi(\mathfrak b)S:[\mathfrak b]\in\operatorname{Gal}(K(\mathfrak d)/K)\}$ 和 $-H$ 恰为全部非零 $\alpha$ 挠点的两半：模 $\alpha$ 的原单位乘其有限符号将 $(\mathcal O_K/\mathfrak d)^\times/\{\pm1\}$ 同构到符号的核，$-1$ 不在此核。完整原 $\eta=\eta_1^{(b)}(\mathcal O_K)=\prod_{R\in H}\Theta_b(P+R)$ 是 $L$ 中真单位。此函数关于 $P$ 定义于 $K$，故 $\eta^{[-1]}(P)=\eta(-P)$。$\Theta_b$ 为偶函数，Rubin Th.7.6 给
$$
          \eta(P)\eta(-P)=\prod_{R\in A[\alpha]\setminus0}\Theta_b(P+R)
                    =\Theta_b(\alpha P)/\Theta_b(P).                       \tag{4}
$$
投 $\chi$ 时 $[-1]+1=2$，$[\alpha]-1$ 的剩余为 $-d-1\ne0$（$p$ 惰使 $-d$ 为非平方），$\sigma_c-1$ 为 $c^2-1\ne0$。于是 (2) 及两平滑比较证明 $\eta^\chi$ 模根单位和 $p$ 次幂非零。所有连等若包含单个 $p$-单位，可在 $L^\times/L^{\times p}$ 中读；$\sigma_c-1$ 后是 (§1) 的实际单位。Rubin §9 原用 $F=K(A[p])=L$，$p\nmid6\mathfrak d$，$K$ 类数一、$\chi$ 非平凡且不为根单位角色。直接用 Cor.9.8（或 Cor.9.6 与 Dirichlet 的 $\mathcal O_\chi$ 秩一）得
$$
                  \mathrm{Cl}(L)[p^\infty]^\chi=0 .                     \tag{5}
$$
这里用完整 $\eta$，没有从全椭圆单位的有理总指数推单个 $\chi$。无须固定读不到的同余理想，也没有假设任意别的单位原始。[Rubin，1999 AWS CM 讲义，Th.7.6，Prop.7.8，Def.8.1，Cor.9.6–9.8](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)。

## 4　从线性域的虚单位回到射影域的伴随

若 $\mathrm{Cl}(M)/p$ 有 $\mathcal G$-商 $W$，类域论给 $H/M$ 的处处未分歧阿贝尔扩张；核等变，$H/\mathbf Q$ 为 Galois。唯一 $p$ 位在 $H/M$ 完全分裂：其理想由整 $\mathcal G$ 固定而 $W^\mathcal G=0$。$L/M$ 次数 $p-1$，故复合 $HL/L$ 群仍为 $W$，处处未分歧且唯一 $p$ 位完全分裂。$\mu_p\subset L$，Kummer radical 是 $\operatorname{Hom}(W,\mu_p)=V$，并落在虚单位群
$$
 0\longrightarrow\mathcal U\longrightarrow
 \{a\in L^\times/L^{\times p}:\ v_\mathfrak l(a)=0\bmod p\ (\text{全部有限位})\}
 \longrightarrow\mathrm{Cl}(L)[p]\longrightarrow0 .
$$
异于 $p$ 的未分歧 Kummer 类具有 $p$ 倍数赋值，在 $p$ 已是 $p$ 次幂。由 (5) 及 $p'$ 等型投影，这个 radical 必由 (3) 中的真单位给出，而它在 $p$ 的所有局部类为零，与 (3) 单射矛盾。故 $\mathrm{Cl}(M)/p$ 无 $W$ 商。另一伴随型 $\mathbf F_p(\epsilon_K)$ 在 $\operatorname{Gal}(M/K)$ 上平凡；该 $p'$ 群的不变类经范数/扩张来自类数一的 $K$，所以也无此商。这样
$$
             \operatorname{Hom}_{\mathcal G}
             (\mathrm{Cl}(M)/p,\operatorname{ad}^0 A[p])=0.             \tag{6}
$$
(5) 与 (6) 的域和角色不同，Kummer 对偶中的 $(1)$ 必须保留。

## 5　原标记在本位已迫真正好约化

若 $F$ 在 $p$ 潜乘法，其 Tate 扭模 $p$ 有有理直线，与 $A[p]$ 的完整非分裂 Cartan 惯性矛盾。故 $j(F)\in\mathbf Z_p$。在 $L'=\mathbf Q_p(\mu_{12},p^{1/12})$ 取 $F$ 的好模型：令 $v=v_p(\Delta_{\min}(F))$，对极小短式以 $(p^{1/12})^v$ 缩放；$j,j-1728$ 均整，给 $c_4,c_6$ 的两个整系数界和缩放后单位判别式。$L'/\mathbf Q_p$ Galois，绝对分歧指数至多 $12<p-1$。在 $L'$ 上，Raynaud 低分歧全忠实性把既定泛纤维标记唯一延拓为两好模型的有限平坦 $p$ 挠同构；因唯一性，同构与两侧真实 Galois 下降相容。在 $L'$ 剩余几何纤维上，惯性对来自 $\mathbf Z_p$ 的 $A[p]$ 恒等，所以也对 $F$ 好模型的整个特殊 $p$ 群概形恒等。$\operatorname{Lie}(\bar F[p])=\operatorname{Lie}(\bar F)$，而 $p>3$ 时固定原点的椭圆自同构对切向忠实（短式上的比例变换）。故惯性在整条 $\bar F$ 上为恒等；好模型的各 $\ell^j$ 挠专化，$\ell\ne p$，在此相容下降下是同构，遂有 $I_p$ 在 $T_\ell F$ 上恒等，NOS 给 $F/\mathbf Q_p$ 好。有限平坦同构的特殊纤维也给 $F$ 超奇异。这里先前未假设 $F$ 来自某个特定 Frey 族，也没有先给定二次好扭。[Conrad，*Finite group schemes over bases with low ramification*，Lemma 4.1（Raynaud，原文 Cor.3.3.6）](https://math.stanford.edu/~conrad/papers/gpscheme.pdf)。

两曲线均 $a_p=0$。R1424 §1 的局部有理晶体同构、稳定格唯一和指定模 $p$ 标记提升适用：取过滤线上的任一非零 $v$，以 $v,\varphi v$ 为基，$\varphi^2=-p$ 给同一过滤晶体。局部剩余绝对不可约使有理同构缩放后为整同构。更一般，任一给定局部模 $p^m$ 交织算子都能对齐：$\operatorname{End}_{G_p}(A[p^m])=\mathbf Z/p^m$，因为在 $m=1$ 由绝对不可约，逐次减去标量再除 $p$；因此原指定同构与某整同构仅差可提升的单位。没有假称所有超奇异曲线在 $\mathbf Q_p$ 上彼此同构。

## 6　实际 Tate 分母给定的双向整层

先看 $q\ne p$、$v_qj(F)<0$。其模 $p$ 的幂幺惯性若非平凡便为 $p$ 阶，但 $A$ 潜好且惯性为 $p'$ 群，所以 $p\mid -v_q j(F)$。在 $T_pF$ 的 Tate 基中惯性为 $\epsilon_q(g)(I+(-v_qj(F))t_p(g)N_q)$，其中 $\epsilon_q$ 是至多二次的乘法扭，$N_q$ 为本原秩一幂零，$t_p$ 为满驯 $p$ 参数（单位的所有 $p$ 次幂根可在最大未分歧域取）。$A$ 同一惯性的模 $p$ 已是标量 $\epsilon_q I$。其整惯性有限 $p'$，约化在有限 $p'$ 像上单射，故每个元素实际就是 $\epsilon_q I$：乘 $\epsilon_q$ 后是 $1+pM_2$ 中的有限 $p'$ 元。这些理由也容许 $q=2,3$ 的分歧二次扭。

由 $i$ 开始归纳，若已取模 $p^m$ 全球标记且 $m<s$，将其任意提升成底层自由格的同构，令
$$
 c_m(g)=\frac{\rho_F(g)\rho_A(g)^{-1}-I}{p^m}\pmod p .
$$
取同一坐标后这是 $\operatorname{ad}^0$ 值余循环（行列式同），改变格提升只加余边界。§5 给 $c_m|_{G_p}$ 为余边界。其它潜好位两条曲线的惯性像均有限 $p'$，二表示的联合惯性像亦 $p'$，上同调均值给 $c_m|_{I_q}$ 为余边界；两曲线在该位不必已有同一好模型。潜乘法位由 $p^{m+1}\mid-v_qj(F)$，两侧恰同标量模 $p^{m+1}$。在 $G_M$ 上伴随剩余作用已平凡；这些限制的上边界均成为字面零。因此 $c_m|_{G_M}$ 给 (6) 中的同态，必为零。$\mathcal G$ 阶 $2(p+1)$ 与 $p$ 互素，膨胀限制给原类为零。以恒等模 $p^m$ 的基变换除去此余边界，即将同一标记提升一层。归纳得到所有所称的相容提升。若 $s<\infty$，在达到最小值的真实 $q$，$F[p^{s+1}]$ 惯性含一个非标量项，而 $A$ 整惯性只有标量，所以 $s+1$ 层确不可能。特别所有两曲线好素 $q\ne p$ 的原迹差均被 $p^s$ 整除。原 R1336 的同指标实际 $-v_qj=6p\,v_q Z,\ 0<v_q Z<p$，故非空支上 $s=1$；未由此排除其非整数 $j$ 或假定某单个单位剩余有非零离散对数。

若 $s=\infty$，同一相容标记的极限给 $T_pF\simeq T_pA$，由 Faltings 同源定理得 $\mathbf Q$ 上同源。因此 $F$ 也有 $K$ 复乘；其有理 $j$ 使相应阶的类数为一。导子 $f$ 的类数为 $\prod_{q^a\Vert f} q^{a-1}(q-(\frac{-d}{q}))$，因 $K$ 类数一且所有阶单位群均为 $\{\pm1\}$（亦由去主理想的射线正合列）。$2$ 在四域均惰；每个 $q\mid f$ 因子至少二，故 $f=1$，$j(F)=j(A)$。此 $j$ 不等于 $0,1728$，$F$ 因此为二次扭 $A^{(b)}$。若扭字符在 $G_K$ 非平凡，则 $\operatorname{Hom}_{\overline{\mathbf Q}}(A,F)\otimes\mathbf Q$ 在 $G_K$ 下为仅按该符号作用的 $K$，不可能有非零有理同源。故扭字符为 $1$ 或 $\epsilon_K$；反向由恒等、或在复共轭下变号的 $[\alpha]$ 给有理同源，后者次数 $d$ 与 $p$ 互素。[Faltings，Invent. Math. 73 (1983)，Satz 4 后 Korollar 1–2，印 pp.361–362](https://math.uchicago.edu/~drinfeld/Deligne%27s_conjecture_Manin_conf/Faltings_argument/Faltings.pdf#page=13)。

本文只用同一全球剩余表示及原模型的固定数据，未运行数学程序。