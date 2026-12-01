# R1654　同一原分母根式整塔的自然模类群与指定 Mordell 字符

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1620、1631 的四域、充分大 $p$ 及全负同指标完幂分支 $\beta_F=0$。原曲线为 $E=A_d^{(D_F)}$，$V=E[p]$，$D=\mathbf Q(V)$，$\Delta=\mathrm{Gal}(D/\mathbf Q)$。令 $N=\{\ell\mid Z\}$，$m_\ell=v_\ell Z$，$0<m_\ell<p$；$B\subseteq N$ 是 $\eta$ 的实际奇异集。对任一非空 $S\subseteq N$ 定义
$$
 Z_S=\prod_{\ell\in S}\ell^{m_\ell},\quad
 L_S=\mathbf Q(\sqrt[p]{Z_S}),\quad T_S=D(\sqrt[p]{Z_S}),\quad
 G_S=\mathrm{Gal}(T_S/\mathbf Q),\quad J=\mathrm{Gal}(T_S/D).
$$
取正实根。$S=N$ 时是 R1631 的同一个根式。下述等式适用于 $s=3,4$ 和全部 $s\ge5$，不对实际 Robert 角色的剩余值作非零假设。

## 1. 同一根域给出的精确 Selmer 结构

用 $H_f(q)$ 表示 $E(\mathbf Q_q)/p$ 的 Kummer 像。令
$$
 \mathcal F_S=\{x\in H^1(\mathbf Q,V):x_p=0,\
                  x_q\in H_f(q)\ (q\notin S\cup\{p\})\}.
$$
在 $S$ 处没有限制。以 $\mathcal F_S^*$ 表示原主极化对偶的全球 Selmer 群，在 $p$ 放宽、在 $S$ 全零，其余仍为 $H_f$。存在自然同构及维数等式
$$
 \mathcal F_S\simeq{\rm Hom}_{G_S}\!\left({\rm Cl}(T_S)/p,V\right),
 \qquad g_S:=\dim\mathcal F_S=|S|-1+\dim\mathcal F_S^*.                 \tag{1654.1}
$$
右侧 $V$ 经由 $G_S\twoheadrightarrow\Delta$ 作用。等变性同时约束 $J$，不是仅在选根的 $\Delta$ 上等变。

$D$ 包含 $\mu_p$，在每个 $\ell\in N$ 未分歧；对 $\ell\in S$ 的任一上位，$v_w(Z_S)=m_\ell$ 素于 $p$。故 $[L_S:\mathbf Q]=p$、$[T_S:D]=p$，在这些原位完全分歧。$J=\mu_p$ 带行列式共轭作用。$|\Delta|$ 素于 $p$，$V$ 绝对不可约、维二。Hochschild–Serre 给 $H^i(G_S,V)=H^i(J,V)^\Delta$（$i=1,2$）。$H^1(J,V)={\rm Hom}(J,V)$，而平凡模上的 Bockstein $H^1(C_p,\mathbf F_p)\to H^2(C_p,\mathbf F_p)$ 是自然同构：$H^1(C_p,\mathbf Z/p^2)\to H^1(C_p,\mathbf F_p)$ 的像为零，两边所接的 $\mathbf F_p$ 群均一维。张量 $V$ 后保留全部 $\Delta$ 作用。两个群都没有 $\Delta$ 不变量，因为 $V$ 无一维子模。故限制为同构
$$
                 H^1(\mathbf Q,V)\xrightarrow{\sim}
                       {\rm Hom}_{G_S}(G_{T_S},V).                        \tag{1654.2}
$$
右侧只取连续同态，域上的共轭作用在同态因子化的阿贝尔化上有定义。

逐位判定 $(1654.2)$ 中处处未分歧同态的有理原像。

* 若 $\ell\in S$，实际好 $E$ 的 Frobenius 在 $V$ 有相异特征值 $1,-1$，惯性平凡，而 $\omega(\mathrm{Fr}_\ell)=-1$，从而 $V=\mathbf F_p\oplus\mu_p$ 为局部模。$H^1(\mathbf Q_\ell,\mathbf F_p)$ 恰为未分歧一线（$\ell-1$ 素于 $p$）；$H^1(\mathbf Q_\ell,\mu_p)=\mathbf Q_\ell^\times/(\cdot)^p$ 由 $[Z_S]$ 生成，全部单位可取 $p$ 次根。第一线限制到 $T_S$ 或 $L_S$ 仍未分歧，第二线在两域都全零。此论涵盖原非分裂 Tate 位、分裂零标签及所有活跃 $B$ 位。$\ell\in S\cap B$ 的原 $\eta$ 具体为 $3a_\ell i_{\ell,*}[Z_S]$，因为 $Z/Z_S$ 是 $\mathbf Q_\ell$ 中的单位。
* 若 $q\notin S\cup\{p\}$，$T_S/D$ 在 $q$ 上未分歧：$Z_S$ 是单位，$X^p-Z_S$ 的根和导数均为当地单位，所得有限根环是 étale。$j(E)$ 是 CM 整数，$E$ 在 $D_w$ 的每个非 $p$ 位有好约化，因为原有限惯性在 $1+pM_2(\mathbf Z_p)$ 中平凡（R1631 §2）。故 $(1654.2)$ 在 $T_S$ 处未分歧，当且仅当在 $D_w$ 已未分歧，亦当且仅当在 $D_w$ 上有限。局部 Weil–Châtelet 群上限制再核限制乘 $[D_w:\mathbf Q_q]$，它素于 $p$，所以这等价于原 $E/\mathbf Q_q$ 的局部有限。此条包括 $2,3,d$、$D_F$ 的新增分歧坏位以及 $N\setminus S$。无限位对奇 $p$ 不加条件。
* 原 $p$ 惯性在 $V$ 上仍为满非裂 Cartan，不可约且无固定向量（R1631 §2。惰性良曲线的 niveau 二角色在分歧二扭时其指数 $1+(p^2-1)/2$ 仍与 $p^2-1$ 互素）。若有理局部类非零，限制至 $D_w$ 仍非零。若其惯性像为零，则该未分歧同态的 Frobenius 值是 $I_p$ 不变量，必须为零。所以惯性像非零且为 $I_p$ 子模，等于 $V$。增添次数至多 $p$ 的局部根式不能杀一个满 $p^2$ 的惯性像。故 $T_S$ 在 $p$ 未分歧的同态恰对应 $x_p=0$，并自动在所有 $p$ 位全裂。

处处未分歧阿贝尔类域论现在给出 $(1654.1)$ 的同构。对任一 $\ell\in S$，$\mathcal F_S$ 中的类限制至 $L_S$ 在该位仍有原 $\mathbf F_p$ 分量的未分歧坐标（剩余次数一）；根式只消另一个惯性分量，故此处为好 $E/L_S$ 的有限类。其余位有限或严格均由点的限制保持。在非 Galois 域 $L_S$ 的限制同样单射，因为再限制至 $T_S$ 为 $(1654.2)$。

维数等式由全局 Euler 特征给出。全处普通 Selmer 自对偶，维数差为零。现在在 $p$ 将有限一线改为零，每个 $\ell\in S$ 将有限一线改为二维全 $H^1$，其余地方未动，故差为 $|S|-1$。这里 $E(\mathbf Q_p)[p]=0$ 且 $E(\mathbf Q_p)$ 是一维紧 $p$ 进 Lie 群，原有限维数一对所有 $s$ 均成立。[Mazur–Rubin，*Kolyvagin Systems*，§2.3，印刷 p.17，Proposition 2.3.5](https://doi.org/10.1090/memo/0799)。


## 2. 同一分母域的总量与单个原素数的检验

$S=N$ 时 $(1654.1)$ 及 R1620.4 给 $g_N\ge |N|-1\gg_d p^{2/5}$。$g_N$ 个线性独立的同态共同给 $G_N$ 等变类群商 $V^{g_N}$：$\operatorname{End}_{G_N}V=\mathbf F_p$，若联合像是 $V^{g_N}$ 的真子模，则半单模 $V^{g_N}$ 的一个非零 $V$ 商会给这些同态一个线性关系。它们在 $T_N$ 的 $p$ 位皆全裂，故 $v_p h(T_N)\ge2g_N$。在非 Galois 原 $L_N$ 上，§1 已给同一 $g_N$ 维空间嵌入 $\operatorname{Sel}_{p=0}(E/L_N)$。特别 $E(L_N)[p]=0$（$D\cap L_N=\mathbf Q$），全局 Kummer 正合列给
$$
       {\rm rank}\,E(L_N)+\dim_{\mathbf F_p}\Sha(E/L_N)[p]\ \ge g_N .
$$
这里不需 $\Sha$ 有限性。该总量允许由秩或由 $\Sha[p]$ 承担。

在 R1649 的 $s=4$ 秩一分支，$c=0,t=1$ 使在 $p$ 放宽且其它位有限的有理 Selmer 恰等于 $\mathbf F_p\,\delta_pW$。原 $p$ 位有限线已经由 $W$ 占满，局部自对偶与全局互反迫任何 $p$-relaxed 类的 $p$ 位还在该线。因此每个非空 $S\subseteq N$ 的 $(1654.1)$ 细化为
$$
 \boxed{\quad g_S=|S|-1+
              {\bf1}_{\,W\in pE(\mathbf Q_\ell)\ {\rm for\ all}\ \ell\in S}. \quad} \tag{1654.3}
$$
特别 $T_{\{\ell\}}=D(\sqrt[p]{\ell^{m_\ell}})=D(\sqrt[p]\ell)$ 是指定原素数的域。它的普通类群有 $G_{\{\ell\}}$ 等变 $V$ 商，当且仅当 $[(\ell+1)/p]\bar W_\ell=O$，即 R1649.3 的实际有限读数为零。若在 $B$ 中一个这样的单素根域没有 $V$ 商，则原 $W$ 在 $B$ 的有限行非零；R1620.6 迫至少另一个单素根域也没有 $V$ 商。若全部单素根域都有 $V$ 商，则 $g_B=|B|$，且 R1649 所给 $\eta-\lambda\delta_pW$ 在 $T_B$ 的所有 $B$ 位全裂（原 $\eta$ 已由当地根式全杀，而此时 $\delta_pW$ 的未分歧值亦零）。$(1654.3)$ 给同一 $W$ 的全局等价测试。这里没有根据一个高度界或局部允许性判定某个特定单素根域的自然类群必消。


## 3. 同一个根式的全部整挠层

对 $n\ge1$ 令 $M_n=E[p^n],\ D_n=\mathbf Q(M_n),\
 L_{n,S}=\mathbf Q(Z_S^{1/p^n}),\ T_{n,S}=D_nL_{n,S},\
 G_{n,S}=\mathrm{Gal}(T_{n,S}/\mathbf Q)$，仍取同一正实根的相容各层。在 $S$ 的任一素数处 $D_n/\mathbf Q$ 未分歧、$m_\ell$ 素于 $p$，所以 $T_{n,S}/D_n$ 循环全度 $p^n$（$D_n$ 含 $\mu_{p^n}$），且 $L_{n,S}/\mathbf Q$ 也是 $p^n$ 次。$D_n$ 与 $L_{n,S}$ 在 $\mathbf Q$ 线性无交（由 $[D_nL_{n,S}:D_n]=[L_{n,S}:\mathbf Q]=p^n$）；固定实根给
$$
 G_{n,S}=\mu_{p^n}\rtimes\mathrm{Gal}(D_n/\mathbf Q),
$$
其中作用是 $M_n$ 的行列式。原 $p$ 惯性在每层都含 $-I$：在剩余层取像 $-I$ 的一个惯性元，$-1$ 乘其整矩阵属于主同余子群，再升足够高的奇数 $p$ 幂即得该层字面的 $-I$。固定根的提升 $(1,-I)$ 因行列式为一，在 $G_{n,S}$ 中仍中央。它在 $M_n$ 及 $V$ 上均为负恒等。对任一这样的模 $M$ 有 $H^i(G_{n,S},M)=0$ 对 $i>0$：中央元共轭在群上是恒等、在模上为 $-1$，从而整群上同调同时受恒等和 $-1$ 作用，二又是单位。这个理由也适用于 $\mathrm{Gal}(D_{n,w}/\mathbf Q_p)$。此处 $[D_n:\mathbf Q]$ 可含 $p$ 因子。

把 $\mathcal F_S,\mathcal F_S^*$ 的所有地方条件换成 $M_n$ 的相应条件，所得两个全球群记 $\mathcal F_{n,S},\mathcal F_{n,S}^*$（在 $p$ 仍分别全零、全放宽）。膨胀–限制和上述中央元给所有 $n$ 下的全局同构
$$
 \mathcal F_{n,S}\ \simeq\ {\rm Hom}_{G_{n,S}}({\rm Cl}(T_{n,S}),M_n).
                                                                         \tag{1654.4}
$$
为核局部条件，$q\notin S\cup\{p\}$ 时，先到 $D_1$。$E$ 在该位已经好约化，$D_n/D_1$ 在此未分歧，增添单位的 $p^n$ 次根仍未分歧。因此 $T_{n,S}$ 未分歧的同态反降到 $D_1$ 时惯性仍为零（两个惯性群相同），等价于原 $M_n$ 在 $D_1$ 的有限条件。此后到 $\mathbf Q_q$ 只用 $[D_{1,w}:\mathbf Q_q]$ 素于 $p$ 的核限制。这涵盖 $2,3,d$、新二扭坏位以及 $N\setminus S$，并适用于各整层。

在 $\ell\in S$，$M_n$ 未分歧，$H^1$ 类在惯性上的限制是同态，因而经驯惯性的 pro-$p$ 循环商分解。$D_n/\mathbf Q$ 当地未分歧，$T_{n,S}/D_n$ 当地驯全分歧 $p^n$ 次；惯性上限制将这个循环生成元乘 $p^n$，故任一 $M_n$ 值的惯性同态在其上均为零。同理在 $L_{n,S}$ 也未分歧；可先在严格 Hensel 化上取一致均匀元的 $p^n$ 根，因为单位及 $\mu_{p^n}$ 已在该底中。这里 $n>v_p(\ell+1)$ 时照样成立；没有把整层 Frobenius 特征根误认成 $\ell$。

在 $p$ 的局部类若限制至 $T_{n,S}$ 未分歧，取其至 $D_{n,w}$ 的同态。该同态的惯性像须经 $I_{D_{n,w}}/I_{T_{n,S,w'}}$ 分解，而这个群是循环 $p$ 群的子群。另一方面此像为 $I_p$ 稳定的 $M_n$ 子群；若非零，它的被 $p$ 杀子群是 $V$ 的非零稳定子群，故含整个二维 $V$，与循环性相反。惯性像于是为零；未分歧同态的 Frobenius 值属 $M_n^{I_p}=0$。所以类在 $D_{n,w}$ 的整个绝对 Galois 群上为零。当地 $\mathrm{Gal}(D_{n,w}/\mathbf Q_p)$ 的中央 $-I$ 消去膨胀核，证明原类在 $p$ 严格。反向当然成立。至此 $(1654.4)$ 包括所有有限和无限地方；所有同态在 $p$ 的素理想上都为零。与 §1 一样，$\mathcal F_{n,S}$ 单射至同一纯根域 $L_{n,S}$ 上的 $p$-strict $p^n$-Selmer 群。

置 $t_{\ell,n}=\min(n,j_\ell)$，$j_\ell=v_p(\ell+1)$。R1649 §2 中关于每个 $\ell\in N$ 的整 Frobenius 证明只使用其真实好约化及负同余，故也适用于本篇所有 $s$。于是 $E(\mathbf Q_\ell)/p^n$ 在 $\ell\in S$ 处为阶 $p^{t_{\ell,n}}$ 的循环群，而 $E(\mathbf Q_p)/p^n$ 长度恰 $n$。全位 Wiles 长度公式按 §1 同一基线给
$$
 \mathrm{length}\,\mathcal F_{n,S}
   =\sum_{\ell\in S}t_{\ell,n}-n+\mathrm{length}\,\mathcal F_{n,S}^* .    \tag{1654.5}
$$

## 4. 秩一时的整局部点商及原字符的升层

在 R1649 的秩一分支，记 $W$ 为原有理生成元，$b_\ell=\sup\{j:W\in p^jE(\mathbf Q_\ell)\}$，可为 $\infty$。固定主极化、原算术 Artin 与局部 Tate 对偶。若 $U^\vee={\rm Hom}(U,\mathbf Q_p/\mathbf Z_p)$，则直接有有限群的同构
$$
 {\rm Hom}_{G_{n,S}}\big({\rm Cl}(T_{n,S}),M_n\big)
 \ \simeq\
 \left(\left(\bigoplus_{\ell\in S}E(\mathbf Q_\ell)/p^n\right)
                /\langle (\mathrm{loc}_\ell W)_{\ell\in S}\rangle\right)^\vee.       \tag{1654.6}
$$

确实把处处有限结构仅在 $S$ 放宽。Mazur–Rubin Theorem 2.3.4 及 $\Sha(E/\mathbf Q)[p^\infty]=0$ 说明奇异坐标像恰是全体局部特征中对 $(\mathrm{loc}_\ell W)_\ell$ 求和为零者。每个这样的元组可来自唯一一条 $p$-strict 的全球类：任一原像可差普通 Selmer，且后者至 $p$ 处有限群是同构（R1652.6）。于是得到 $(1654.6)$。从而长度等于
$$
 \sum_{\ell\in S}t_{\ell,n}-
           \max_{\ell\in S}(t_{\ell,n}-b_\ell)_+ .
$$
对单个原素数，它是 $\min(n,j_\ell,b_\ell)$，并且整个 Hom 群是该长度的循环群。若 $n\ge j_\ell$，长度小于 $j_\ell$ 时给出有限整数 $b_\ell$ 本身，长度等于 $j_\ell$ 时说明 $W$ 的当地 $p$ 主分量为零，此时 $b_\ell=\infty$。这个全局读取允许所有 $v_p(\ell+1)$。

取 $S=B$。令 $z=\lambda\delta_{p,E}W$ 为 R1649 在 $p$ 对齐 $\eta_p$ 的普通类，$\chi_1$ 是 $(1654.4)$ 中对应于 $\eta-z$ 的同一具体类群特征。记 $\pi_n=[p^{n-1}]:M_n\to V$。下列条件等价：
$$
 \begin{split}
 &\exists\chi_n\in{\rm Hom}_{G_{n,B}}({\rm Cl}(T_{n,B}),M_n):
 \quad \pi_n\chi_n=\chi_1\circ {\rm N}_{T_{n,B}/T_{1,B}} ,\\
 & n\le j_* \quad\hbox{且}\quad
       (\,n\le b\ \text{或}\ C_b(W)=0\,),
 \end{split}                                                           \tag{1654.7}
$$
第二行的 $b,j_*,C_b$ 全用 R1652 的约定，只在 $b<n\le j_*$ 时读取当地除点行。等式第一行两边的定义域均为 $\mathrm{Cl}(T_{n,B})$；所用的是实际理想范数。证明取 $\lambda$ 的一个整提升，令 $z_n=\delta_{p^n,E}(\lambda W)$。若 R1652.3 可升，按该篇 §3 规定本位为 $z_{n,p}$；减去 $z_n$ 的差正是 $\mathcal F_{n,B}$ 的元。限制至 $T_{n,B}$ 后，算术 Artin 的限制范数相容性给第一行。反之若存在 $\chi_n$，由 $(1654.4)$ 下降为 $x_n$；$\pi_n x_n$ 与 $\eta-z$ 在 $T_{n,B}$ 上相同，因 $H^1(G_{n,B},V)=0$ 故在 $\mathbf Q$ 上相同。于是 $x_n+z_n$ 正是指定支撑及本位的原 $\eta$ 提升。该判据不是仅比较类群大小；它要求原标记的单个全局字符沿固定域塔作相容提升。它同样保留 $C_b(W)=0$ 以及各处 $W$ 有高次局部可除的分支。

## 独立复核与结论范围

主会话与 global_route 分别全文复核，并各自亲读 Mazur–Rubin 原书 §2.3 印刷 p.17 的 Theorem 2.3.4、Proposition 2.3.5。无交直接由一个真实原 ℓ 的素于 p 赋值给全相对度 p^n，不靠半直积的预设；固定相容实根后中央 −I 的提升确实行列式一。局部 p 的循环商与 I_p 稳定像在同一个 M_n 中比较，其非零 p-torsion 必含整个二维 V；随后才用未分歧 Frobenius 值与当地膨胀核为零。非 p 位只在先到 D₁ 后用素于 p 次数的核限制，未把 D_n 的全部次数误当 p 单位。

式 (6) 的群同构保原主极化及真正有限局部点，先由对偶定奇异元组，再以唯一 p 位普通类校准；不仅是相同长度。式 (7) 使用同一塔的实际理想范数、算术 Artin 和 H¹(G_n,V)=0，逐向锁定原 η−z，不换为另一个同大小字符。原同 S 的其它 finite 条件、所有 n>j_ℓ、s=3/4/≥5 与 b_ℓ=∞ 分支均保留。本文不对这些变量类群给未证明的消失界，也不把其增长当成原完幂的矛盾。全文纸证；O0–O6 全部仍 OPEN。
