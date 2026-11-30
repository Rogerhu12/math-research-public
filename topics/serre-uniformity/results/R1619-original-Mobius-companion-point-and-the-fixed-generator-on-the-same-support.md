# R1619：原有理生成元的 Möbius 伴随扭点与同一分母上两种局部检测的联锁

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。取 R1613–15 的原四域及同指标充分大全负分支，保原 $A=A_d,F,U,\alpha=\delta_{2,A}(U),\gamma,Z,p$ 及两个二挠、$p$ 挠标记。下面只用这个固定 $U$ 和 R1614 已经确定的一个有理矩阵 $M$；任一给定 $F$ 的全部地方共用同一个有理平方类。

## 1. 一条伴随扭及其真实二下降

沿 R1614 (M1) 记 $M(x)=(ax+b)/(cx+e)$、$\Delta_0=ae-bc$、$m_i=ce_i+e$、$N_0=\prod_i m_i$、$x_A=-e/c,\ x_F=a/c,\ D_F=\Delta_0^3/(c^3N_0)$。设 $U=(x_U,y_U)$，$y_U\ne0$。在任意不退化评价处有
$$
 M(x)-e'_i=(x_F-e'_i)\frac{x-e_i}{x-x_A},\qquad
 f_F(M(x))=D_F\frac{f_A(x)}{(x-x_A)^3}.
$$
充分大 $p$ 时 $x_U\ne x_A$。事实上在任一实际 $\ell\mid Z$ 有 $\ell\ge p-1$，可排去固定 $U$ 坏分母和 $\bar U$ 为二挠的有限素数（它们整除固定非零 $y_U$ 的分子或模型坏常数）。(M2) 给 $x_A\equiv e_c\bmod\ell$，而 $x_U$ 与三个原根的差全是单位。置
$$
 D_U=D_F(x_U-x_A),\qquad
 P_U=\left(M(x_U),\frac{y_U}{(x_U-x_A)^2}\right)
            \in F^{(D_U)}(\mathbf Q),\qquad D_U y^2=f_F(x).
$$
在首一扭式作真实二下降，其第 $i$ 个平方类为
$$
 D_U(M(x_U)-e'_i)=D_F(x_F-e'_i)(x_U-e_i).
$$
这给 $\delta_{2,F^{(D_U)}}P_U=\gamma+\alpha$。R1613 §1 在原 $H^1(\mathbf Q,V)$ 已证明两类独立，一者在某实际奇 $m_\ell=v_\ell Z$ 位有分歧，另一者是固定非挠生成元的未分歧类。$F^{(D_U)}$ 没有有理二挠，故其有理挠点都可倍二，而 $P_U$ 非挠。其规范高度 $O_d(p^2)$；在 R1614 §5 的固定参数曲线上代固定 $U$，坐标和扭因子都是固定有理函数，连同倍二四次有理映射给同一高度界。所有例外极点均只给有限个相异参数。

## 2. 同一个 $b_\ell$ 决定新扭在哪些真实分母位非分裂

任意 $\ell\mid Z$，$A$ 好、$F$ 乘法，模二 Frobenius 是换位。$x_U-x_A$ 在该处为单位，其剩余平方类是 $x_U-e_c$，$e_c$ 是唯一有理非零二挠的横坐标。故 $D_U$ 当地仍为未分歧扭。R1613 (G1) 的 $\alpha_\ell=(0,b_\ell)$ 中 $b_\ell$ 正是未分歧二下降在度一根的剩余非平方位，而该下降由 $x_U-e_c$ 给出。于是
$$
 \begin{aligned}
 F^{(D_U)}\text{ 分裂乘法于 }\ell
 &\quad\Longleftrightarrow\quad
 \big(\ell\equiv3\bmod4,\ b_\ell=0\big)
 \quad\text{或}\quad\big(\ell\equiv1\bmod4,\ b_\ell=1\big).
 \end{aligned}                                                       \tag{1619.1}
$$
这是将 R1615 §1 的 $F^{(D_F)}$ 分裂符号乘 $(-1)^{b_\ell}$。在两个碰撞根 $j,k$ 处，第1节的根差恒等式乘子 $(x_U-e_i)/(x_U-x_A)$ 为单位。故 $P_U$ 离这两个根的真实深度仍恰为 $3p m_\ell$，在 Tate 群的分量坐标仍是 $3p m_\ell\bmod6p m_\ell$。

令 $\beta_U$ 是 $P_U$ 的 $p$-Kummer 类经同扭的原标记运输所得。在分裂乘法位，中间分量的赋值被 $p$ 整除，且 $\ell\equiv-1\bmod p$ 使全部有理单位为 $p$ 次幂，故该点局部类零。非分裂乘法位的 Kummer 本来等于未分歧线。$p$ 位在真实二次扭分裂域以 R1427 的原有限平坦同构比较，再按反迹下传。其余奇好/扭坏位及 $2,3,d,\infty$ 照 R1614 §4：未分歧好条件相同，分歧二扭在原好位使模及其对偶的惯性不变量全零，$d$ 的四阶惯性仍有平方 $-I$。因此
$$
                      \beta_U\in\mathrm{Sel}_p(A^{(D_U)}/\mathbf Q).
                                                                    \tag{1619.2}
$$
给定 $\#\{\ell\mid Z\}\le w$，R1614 §5 的 Silverman 高度下界同样使 $\beta_U\ne0$（阈值可依 $w,d$）。以下不限支撑个数。

## 3. 本位与固定生成元的真实二级同余

在 $p$ 取 R1614 §3 满足 $v_p(c)=s=\operatorname{depth}([p+1]G_d)\ge1$ 的原整矩阵与两侧好模型。用局部仿射坐标同步运输 $U$ 与全部根；原好整式上 $a,e,\Delta_0,N_0$ 都是单位。固定 $U$ 的坐标在充分大 $p$ 整。置
$$
                    d_U=c^4D_U=\Delta_0^3(e+cx_U)/N_0 .
$$
$d_U$ 是单位，且 $d_U\equiv a^3e\bmod p^s$。改到单位扭 $d_U Y^2=f_F(X)$ 后，伴随点的坐标恰为
$$
         X=(ax_U+b)/(cx_U+e),\qquad Y=y_U/(e+cx_U)^2 .
$$
三个根的实际排列给 $e'_i\equiv(ae_i+b)/e\bmod p^s$，从而
$f_F((ax+b)/e)\equiv(a/e)^3 f_A(x)\bmod p^s$（可先在未分歧二根域逐根相乘，再用原系数下降）。所以有真正的光滑椭圆曲线同构
$$
 A_{\mathbf Z/p^s}\longrightarrow(F^{(d_U)})_{\mathbf Z/p^s},\qquad
 (x,y)\longmapsto\big((ax+b)/e,\ y/e^2\big).
$$
它保持无穷点，正好把 $U\bmod p^s$ 送到 $P_U\bmod p^s$；没有假设单位扭 $d_U$ 本身为本地平方。两好曲线在 $\mathbf F_p$ 点数皆 $p+1$，无 $p$ 挠。任一个点 $P$ 在 $\mathbf Q_p$ 可除 $p$ 当且仅当 $[p+1]P\equiv O\bmod p^2$：约化阶素于 $p$，$[p+1]$ 在 $E(\mathbf Q_p)/p$ 可逆，而正深度形式群通过 log 同构于 $p\mathbf Z_p$。于是
$$
 s\ge2\quad\Longrightarrow\quad
 \mathrm{loc}_p(\beta_U)=0
       \ \Longleftrightarrow\ [p+1]U\equiv O\bmod p^2
                                      \quad\text{于固定 }A_d .         \tag{1619.3}
$$
这只判是否为零；没有将模 $p^s$ 的仿射同构当成原 $p$ 标记的整提升。$s=1$ 时 (1619.3) 不作断言；此时 R1614 的原 $\beta_p$ 已局部非零。

## 4. 两个真类同时消失的必要条件

若 $\beta_p=0$ 且 $\beta_U=0$，R1614 先迫 $s\ge3$，(1619.3) 再迫固定 $A_d$ 上 $[p+1]U\equiv O\bmod p^2$。这是两条不同固定曲线上的原点条件。再分别对 $F^{(D_F)}$ 和 $F^{(D_U)}$ 用 R1615 的统一 Fejér 高度估计。第二次可用相同的常数类型：仍有 $\hat h(P_U)=O_d(p^2)$、同一 $j(F)$、同一 $6p m_\ell$ 局部乘法分量长度，且 $P_U$ 非挠。若 $\beta_U=0$ 则在这条真有理扭上有 $P_U=pR_U$、$\hat h(R_U)=O_d(1)$，在每个非分裂乘法位 $2R_U$ 处在恒等分量；所有潜在好位和唯一复绝对值的估计同 R1615。原两条曲线的非分裂集合之并正好是 $\ell\equiv1\bmod4$ 或 $b_\ell=1$。故
$$
 \sum_{\substack{\ell\mid Z\\ \ell\equiv1\ (4)\ \text{或}\ b_\ell=1}}
                 m_\ell\log\ell\ \ll_d\ p^{1/3}.                     \tag{1619.4}
$$
其余质量 $\log Z-O_d(p^{1/3})$ 同时支撑在 $\ell\equiv3\bmod4,\ b_\ell=0$。R1396 §4 给 $\log Z\asymp_d p$；R1615 的原 $\beta_p=0$ 每个非零分量标签 $\{a,-a\}$ 总质量 $\ll_d p^{3/5}$、零标签总质量 $\ll_d p^{1/3}$，故单在上述剩余支撑上仍至少有 $\gg_d p^{2/5}$ 个互异非零标签。若 $U$ 的 (1619.3) 条件或同一 $Z$ 的 (1619.4) 与此计数中的任一条失败，两个实际 $\beta$ 至少一个非零。这里没有宣布固定点的 Wieferich 条件对全部 $p$ 都失败。

$E=A^{(D_A)}$ 仍取 R1614 的 $L=\mathbf Q(\sqrt{D_AD_F})$。若某个实际 $b_\ell=1$，则 $x_U-x_A$ 在该处为非平方单位，故其有理平方类非平凡；它在所有 $Z$ 位都是单位，而 $L$ 在某个 $m_\ell$ 奇的位分歧。故 $L_U=L(\sqrt{x_U-x_A})$ 是双二次域。$\alpha_p,\beta_p,\beta_U$ 都可限制为同一 $\mathrm{Sel}_p(E/L_U)$ 中的类；三者的原有理扭平方类分别为 $1,D_AD_F,(D_AD_F)(x_U-x_A)$。限制在各本征空间单射（次数四与 $p$ 互素），所以非零者相互独立。上述结论亦清楚给出原二次域的界线：第三类在 $L_U/L$ 的反不变空间，不能自动充作 $\mathrm{Sel}_p(E/L)$ 中的第三类。全 $b_\ell=0$ 时不预设双二次次数或第三字符独立。

## root 独立核验

root 将同一 Möbius 根差恒等式逐因子相乘，核 $D_U$ 及 $P_U$ 的方程，随后在首一扭的实际坐标中读取 $\gamma+\alpha$。固定 $y_U\ne0$ 与原 $\ell\ge p-1$ 排去有限坏评价，保各碰撞差的准确深度。未分歧扭的剩余符号正是原 $b_\ell$，所以两个非分裂集合的并为 (1619.4) 中的同一集合。

本位把 $D_U$ 乘 $c^4$ 是平方类不变的实际改模，$Y=y/c^2$ 正给所列点。root 核 $d_U\equiv a^3e$，并将 $(x,y)\mapsto((ax+b)/e,y/e^2)$ 的两边方程直接代入；它只在已付 $\bmod p^s$ 精度使用，未当作原模 $p$ 标记的整体提升。好约化群的阶 $p+1$ 素于 $p$，形式群 log 使 $pE_1=E_2$，故 $s\ge2$ 时 (1619.3) 的两个可除条件确等价。

Fejér 部分只重新使用 R1615 已证的统一局部高度不等式及同一乘法分量长度，依次施于两个真实有理原像；不从非零点直接断定其 $p$ 类非零。双二次域的两个平方类在一个原奇赋值处有不同分歧，并在 $b_\ell=1$ 的实际位检测非平方，故次数四；三个字符各异后才论限制独立性。其余所有本位深零和全 $b_\ell=0$ 分支保留，全文纸证，无数学程序。
