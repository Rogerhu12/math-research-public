# R2077：完整原三初旋转的深零物理线与统一导子窗

2026-12-07（台北），Astra-serre-272e3495-20261206。原非 CM \(E/\mathbf Q\)、原异常 \(p>37\) 和原全部有理分母始终固定为同一输入。

## 正式结论

沿用 [R2076](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md) 的真实数据：
\[
 K=k(E[2])=M=\mathbf Q(\sqrt{-3}),\quad L=3^{v_3(p+1)},\quad
 \Omega=\chi_2^a\chi_J^b\rho^j,\qquad a,b,j\in\{1,-1\}.
\]
其中 \(\rho\) 是原完整射影旋转群的满 \(L\) 阶角，\(\Omega\) 本身非平且满；\(f=f_\Omega\) 为乘积角在 \(3p\) 外的真实环类导子。原有向三标源上与低层角匹配的物理线记为 \(\kappa\)，其阶为 \(L\)。真实测试角
\[
 \beta=\Omega_p|_{\mathcal O_{M,p}^{\times}}
\]
与 \(\kappa\) 在同一个 \(\mathbf F_{p^2}^{\times}/\mathbf F_p^{\times}\) 标架中比较；允许的另一嵌入同时取逆。

若 \(\Omega_3\ne1\) 且
\[
                  \beta\notin\{\kappa,\kappa^{-1}\},
\]
则对每个固定 \(\varepsilon>0\)，全部充分大的原 \(p\) 满足
\[
 f>p^{1/3-\varepsilon},\qquad
 J\in\mathbf Z\ \Longrightarrow\ f>p^{1-\varepsilon}.
\]
阈值独立于可能增长的 \(L\)。这里 \(\Omega_2\) 任意，允许二、三两处都野。若 \(\Omega_3=1\)，R2076 已给更强的全有理四分之三窗；本条不重新计该范围。

这是首枚原异常素数的真实排除窗，而非仅高层限制。没有把低低角 \(\theta=\chi_2^a\chi_J^b\) 的导子改当 \(f_\Omega\)。当物理缺线条件不成立，或实际乘积导子超窗时，本条不删相应原输入。

## 原惯性给出的明确充分条件

若 \(\theta_p=1\)、\(9\mid p+1\) 且 \(3\nmid v_p(J)\)，则上述缺线条件成立。可直接从 R294 定理294.1的同一局部标架计算，不需要额外全局 CM 同构。

设 \(\delta\) 是原 \(p\) 处最小判别式赋值，\(T=p^2-1\)。R294（已核 blob **7c61522e67d84568afe1be9cce0581397af99a49**）给真实惯性特征
\[
 \omega_2^{B_\delta},\ \omega_2^{pB_\delta},\qquad
 B_\delta=1-\delta T/12,
 \qquad v_p(J)=3v_p(a)-\delta.
\]
选择物理 \(\mathbf F_{p^2}\) 标架后，\(\theta_p=1\) 给
\(\beta=\kappa^{\pm B_\delta}\)；第二嵌入所添的 \(p\) 次幂在 \(\mu_L\) 上也是取逆。令 \(e=v_3(p+1)\ge2\)。因 \(p-1\) 三素且 \(3\nmid\delta\)，
\[
 v_3(B_\delta-1)=e-1,\qquad B_\delta+1\equiv2\pmod3.
\]
所以 \(B_\delta\not\equiv\pm1\pmod{3^e}\)，即 \(\beta\ne\kappa^{\pm1}\)。该充分条件同时覆盖原惯性指数一与三；没有预设 \(I_p=C^3\)，也没有以任意抽象角色自同构改变物理取向。

## 证明中随角色阶增长的量

在 \(B_{p,\infty}\) 上，\(\beta=1\) 对应有限 Steinberg 型，其环面限制为 \(\operatorname{Reg}_C-1\)；\(\beta\ne1\) 对应深零 \(W_\beta\)，限制为
\(\operatorname{Reg}_C-\beta-\beta^{-1}\)。因而上述条件正好保证原物理线存在。真实三处野型与 \(2\)-old 源的额外 \(a_{n/4}\) 都保留，不能用抽象局部存在性替代源上的微分。

有限处先取所有同时共轭的 \((\Omega,\beta,\kappa)\) 及同一极点的独立 Hecke 行。代数整数首槽的全范数中，\(\varphi(L)\) 同时乘有效消失项数与总次数，故约去；得到
\[
 \log\operatorname{den}J\ll
              \frac{p^2\log p}{Rk},\qquad k\gg R/\log R.
\]
复处按联合系数域构造真实整对应，逐组移走已检出的好系统，再同时平均 Gram 行列式与物理首槽，选到同一嵌入、同一频率上的非零积分。仅在一个嵌入上作 Gram 范数估计会损失 \(L\)，这里没有这样做。R2076 的两个反射 Hecke 因子消原域全部挠，完整源的整周期下界支付增长的覆盖度。

全有理窗取 \(R=p^{1/3+\varepsilon/4}\)，先得分母对数 \(o(p^{4/3})\)，再用原三维及二维混合周期迫 \(\log^+|J|\gg p^2\)，与上述非零积分矛盾。整点窗取 \(R=p^{\varepsilon/4}\)，直接接同一原平方下界。不是由分母估计本身推整性。

## 冻结源和文献接口

完整冻结源 [物理缺线稿](../notes/2026-12-07-the-missing-physical-eigenlines-for-the-full-three-primary-rotation.md)，提交 **c17f8e8c4584e7196fd81f6ba6877680ca333254**，blob **c51307d46c363eee40793c8ee7bf03d094635613**。root 全文逐节核过，global 独立复核；上面的局部充分条件是对冻结稿第五节的直接 R294 证明，原稿一并保留如下。

[Nekovář，Theorems B、B′，p.4](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4) 已根直接重读：若出现 CM by \(M\) 的母形式，按两个真实诱导因子用 \(F=\mathbf Q\) 的 B′/B(a)，不错误地把它放进 A′ 的非 CM 条件。其余局部环面与净标签接口见 [R2067](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md)、[R2075](R2075-first-prime-exclusions-for-the-two-original-low-division-comparisons.md)、[R2076](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md)。

## 完整证明

### 原三初旋转在深零尖点型中留下的物理角

沿用[原满三初旋转及两个低层标记](../notes/2026-12-07-the-full-three-primary-rotation-in-the-two-low-division-comparisons.md)的原曲线 $E/\mathbf Q$、$J,p$、$K=k(E[2])=M=\mathbf Q(\sqrt{-3})$、$L=3^{v_3(p+1)}$ 及其实际满角 $\Omega=\chi_2^a\chi_J^b\rho^j$。小角指数 $a,b$ 和旋转指数 $j$ 为 $\pm1$，$H/M$ 是 $\Omega$ 切出的域，$f$ 是它的去 $3p$ 环类导子。有向模曲线上的原点 $P\in Y(H)$ 满足 $\sigma P=uP$，其中 $u$ 是真实 $p$ 端 deck 生成元。令 $\kappa$ 为该源上与两个小层三转角匹配的**物理** $C$ 角，阶为 $L$，允许把三个角同时取逆。令 $\beta=\Omega_p|_{\mathcal O_{M,p}^\times}$ 为环面积分的**测量角**。两者在 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 上按同一个代数标架比较；另一标架同时取逆，不改以下条件。

**定理。** 设 $\Omega_3\ne1$，并且
$$
                       \beta\notin\{\kappa,\kappa^{-1}\}.               \tag{1}
$$
则对每个固定 $\epsilon>0$ 和全部充分大的原 $p$，
$$
          f>p^{1/3-\epsilon},\qquad
          J\in\mathbf Z\ \Longrightarrow\ f>p^{1-\epsilon}.            \tag{2}
$$
$\Omega_2$ 可以任意，常数独立于 $L$。尤其在原低低角 $\theta=\chi_2^a\chi_J^b$ 满足 $\theta_p=1$ 时，若 $9\mid p+1$ 且 $3\nmid v_pJ$，满 $\rho$ 给 (1)。此例所限的仍是 $\theta\rho^j$ 的真实去 $3p$ 导子。若该乘积角在 $3$ 平，前一稿给更强的全分母界。与两个小处均野、角 $\theta$ 本身全可见谱根数负相容；本稿的实际点和实际谱使用三个标记。

## 1. 环面积分及干净的 Hecke 行

$M_p/\mathbf Q_p$ 未歧二次且反圆分角在有理均匀子平凡。在 $B_{p,\infty}$ 的 $p$ 处，若 $\beta=1$，取对 $M_p^\times$ 平凡的未歧角色经约化范数；split JL 的有限 Steinberg 型在 $C$ 上为正则表示减平角，故包含物理 $\kappa$。若 $\beta\ne1$，其阶为奇的三次幂，取由 $\beta$ 及其逆所定的除代数两维表示，在 $\beta^{\pm1}$ 相应权线上作原扭环面积分。JL 的有限型为深零 cuspidal $W_\beta$；其限制到非裂环面正是
$$
          \operatorname{Reg}_C-\beta-\beta^{-1},
$$
由正规椭圆元上的迹 $-(\beta(t)+\beta(t)^{-1})$ 和维数 $p-1$ 直接得到。于是 (1) 给恰一维的物理 $\kappa$ 线。这里不要求 $\beta,\kappa$ 相互独立，特别允许它们生成同一个高圆分域。

三处 $\Omega_3$ 在单位上为非平三角，用上稿精确 $3^c$（$c=1,2$）的格 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$ 及紧诱导中真正的 $\mathrm{Std}_3$。二处自守形式球形，而 $\Omega_2$ 若分歧，按其局部导子选顶点。测轨的全局乘子阶为 $\mathcal O_A$，$A=3^{c-1}f$。上稿已付 $\Omega$ 在三处惯性阶至多三。$\mathcal O_A^\times$ 的所有重复按主 idèle $\prod_v\Omega_v=1$ 相容；变动的 $\beta$ 不允许丢弃此单位相位。

取 $R$ 满足 $AR^2\le p^{1-\delta}$。由原 R2067 §一对同一个 $M=\mathbf Q(\sqrt{-3})$ 的四元数整自同态、Smith 内容及有向乘子阶计数，有 $k\gg_\delta R/\log R$ 枚 $R/2<r<3R/4$ 的惰素及标记 $\delta_r$，对真 Riesz 列 $w$ 有
$$
 \langle\delta_r,T_n w\rangle=0\quad(1\le n\le R,\ n\ne r,\ (n,3p)=1),
 \qquad \langle\delta_r,T_r w\rangle\in\mathcal O^\times_{(q)}
                  \quad(q>p+1).                                       \tag{3}
$$
计数针对全部同源核，母点为精确 $\mathcal O_A$，排除约化同靶后，唯一母标记上的值是同一 $\Omega$ 的单位根乘固定单位重数。新 $p$ 标记是 $\mathcal O_D^\times/(1+\mathfrak P_D)\mathbf Z_p^\times$ 的权纤维，不改变几何靶的唯一性；其值是 $\beta$ 的单位根。三处标架权向量可取非零坐标均为根单位。故干净标记及指标可同时用于所有 $(\Omega^h,\beta^h)$ 的系数共轭。这既没有把一列 $\alpha$ 的证明搬到另一列，又没有要求一个固定 $g$ 在所有 $\Omega^h$ 上同时秩零。原标量 Brandt 级数在每个 $q>p+1$ 整，如 [R2067 正文](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md)；提高有限角的阶只把权根单位扩至 $\mathbf Q(\zeta_L)$。

每个 $w$ 谱中的系统满足 $L(g_M,\Omega,1)\ne0$。对于非 $M$-CM 的 $g$，$H/\mathbf Q$ 二面体且唯一二次域为 $M$，用 Nekovář A′ 给所定的 $(g,\Omega^{\pm1})$ 两个槽。若 $g=\mathrm{AI}_M\psi$ 有该 CM 域，则两个中央因子为 $\psi\Omega$、$\bar\psi\Omega$ 的真 Hecke $L$ 值。对 $\psi\Omega,\psi\Omega^{-1}$ 分别向 $\mathbf Q$ 诱导，得中心平凡的权二 CM 形式；各自中央值非零，故由 Nekovář B′(a)（基础域为 $\mathbf Q$）或 Kato 的 CM 秩零定理得到其相应有理点槽为零。按 $\mathrm{Ind}_{G_M}^{G_\mathbf Q}$ 的分解与 Shapiro，正是原 $A_g(H)$ 在给定嵌入和 $\Omega^{\pm1}$ 上的两个槽。对这些已成立的有理 Hecke–Galois 联合槽才取全部同时共轭。[Nekovář，Theorems A′ and B′](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)；[原深零 JL 输入](https://doi.org/10.1016/j.jnt.2010.09.003)。

## 2. 同一个有限群系数与两个可同时变化的嵌入

写 $E_L=\mathbf Q(\zeta_L)$，固定非裂环面坐标和一个标准复尖。先设 $\beta\ne1$。在 $W_\beta$ 内，$e_s$ 是分裂对角环面的平线投影，$e_\kappa$ 是非裂环面的 $\kappa$ 权线投影；对 $b\in\mathbf F_p^\times$，$e_b=p^{-1}\sum_x\zeta_p^{-bx}[u(x)]$ 是幺幂频投影。三个投影都秩一；$W_\beta$ 在全部非平幺幂频率上各出现一次且无平频。$\operatorname{tr}(e_\kappa e_b)$ 在固定 $E_L$ 后对 $b$ 全为共轭，和为一，故全部非零；不需要它们数值相等。分裂对角单传递于非平频，所以 $\operatorname{tr}(e_s e_b)=1/(p-1)$。不可约性允许固定一个 $k_0\in\operatorname{PGL}_2(\mathbf F_p)$ 使 $e_\kappa[k_0]e_s\ne0$。令 $S_b$ 为
$$
        (p-1)\operatorname{tr}(e_s e_b e_\kappa[k_0]e_s)
$$
乘上清除三个投影分母的固定正整数 $p^{O(1)}$，其素支撑在 $p(p^2-1)$。三个秩一投影线的有关内积均非零，故 $S_b\ne0$。有限角色值为 $\mathbf Z[\zeta_L]$ 中的代数整数且各共轭 $\ll p$；由此
$$
 S=S_1\in\mathcal O_{E_L(\zeta_p)},\qquad
              \max_\iota|\iota S|\le p^C .                             \tag{4}
$$
若 $\beta=1$ 则用 R2067 Steinberg 的显式向量，$S_b=\sum_x\kappa([x+\tau])\zeta_p^{bx}$。非平 $\kappa$ 使系数不恒定，$\Phi_p$ 在 $E_L$ 上不可约，故同有 (4)。

在任一满标尖，Borel 把固定非裂环面送至实际非裂环面，且本原取向可由其正规化子中保无限远的反射校正；坐标一次平移及伸缩只添 $b$ 次单位根并以固定 $b\mapsto t b$ 换频。具体在 cuspidal 情形将参考线送以 $[h]e_\kappa[k_0]$，其中 $h$ 是该 Borel 标架变换；对角部固定分裂参考线，幺幂部在加性频上按标量作用。这与 R2067 的三投影公式相同。因 $\beta,\kappa$ 同在 $E_L$，同一 $k_0$ 同时适用于它们的一切共轭。各处 $h$ 所指的是有限群标架，不作用在 Tate 参数上。

真实源还要取二标 $\mathrm{Std}_2$ 的球形旧向量。按原三转有向线在三条实际二度退化线上的坐标 $1,\zeta_3,\zeta_3^2$；两条 étale 线的 Tate 参数相差负号，幺幂平移仅在 $2$ 处，$3,p$ 标架相同。余下乘法核在第 $4$ 次起。于是对所选 $n\equiv2\bmod3$, $n\le R<p$，规范式的真实系数为
$$
       b_n\,S_{tn}a_n(g)+\mathbf1_{4\mid n}b'_n a_{n/4}(g),            \tag{5}
$$
$b_n$ 的二小层因子是 $\zeta_3+(-1)^n\zeta_3^2$ 的单位根倍，在每个 $q>p+1$ 是单位，复范数与倒数至多 $p^C$。$b'_n$ 在上述 $q$ 整，于同一有限型内不随 $g$ 变。其余频率由三处投影消去。全部频率在好 $q$ 处的整性由标量 Brandt 级数的 $q$ 展开、各满标 Weil 分量的好约化 $q$ 展开原则，以及上述真正有限群投影取得；未除以 $S_b$ 或任一可变环类数。分别见[低低源的二旧首频及四倍项](../notes/2026-12-07-the-original-low-division-comparison-when-its-local-character-ramifies-at-p.md)和[R2067](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md)。

## 3. 全部分母的同步范数

固定 $h\in(\mathbf Z/L)^\times$ 且 $h\equiv1\bmod3$。在给定尖先将 $\Omega,\kappa,\beta$ 的取向同时调整至所选三频。此后这个 $h$ 保持小层三转角。对每个 $r$ 用 (3) 的标量组合：在 $n\le R$ 中仅 $r$ 次系数可能非零，而 (5) 中 $4\mid n$ 的项也由 $n/4<r$ 消失。前稿 §三对真实 $\sigma P=uP$ 的联合投影使该积分为零。$\sigma$ 的相应角为 $\Omega^h$，来源是同一个点与同一个归一化参数。极点素 $q$ 在本窗满足 $q>p+1>f$ 且 $s_q=v_q(\operatorname{den}J)/(6p)\ge1$。逐次积分及 $v_q(n)\le(n-R)s_q$ 给
$$
         (R-r)s_q\le v_q(S_{h,t_qr}).
$$
这里第二下标的 $t_q$ 仅记一个 $\mathbf F_p^\times$ 标量；$S_{h,n}$ 是 (4) 留下的整数在 $\zeta_L\mapsto\zeta_L^h,\ \zeta_p\mapsto\zeta_p^n$ 下的值，至多差 $q$ 单位。两个圆分域线性无交，故对每个 $q$，$\varphi(L)/2$ 个 $h$ 与 $k$ 个不同的 $r$ 组成不同的嵌入标签，即使若干标签对应同一素理想也按剩余次数正确重计。相反取向整组改 $h\mapsto-h$。对全部极点素取同一 $S$ 的范数，因 $R-r\ge R/4$，有
$$
       \log\operatorname{den}J\ll\frac{p^2\log p}{Rk}.                 \tag{6}
$$
这里 $[E_L(\zeta_p):\mathbf Q]=\varphi(L)(p-1)$；$\varphi(L)$ 同时出现在左边的有效嵌入数和右边的总度。单独用一份 $h$ 的消失不能推出 (6)。

## 4. 复积分在一对同时选定的嵌入和频率上非零

先假设 $L_\infty=\log^+|J|\ge c p^2$，在最后验证。物理尖参数 $z$ 遂满足 $|z|\le \exp(-c' p)$。每固定的 $(\beta,\{\kappa,\kappa^{-1}\})$ 中有 $m\ll p$ 份不同本原系统：在满标盖的上同调中，一个固定的 $2,3$ 有限型和 $p$ 型的重数 $\ll\dim W_\beta$，由去三点球面两环图提升的上链估计；球形 $2$ 旧型的三份及三处标记均为绝对有界的重数。Steinberg 时同理。真实 (3) 给至少 $k$ 个不同系统，因其上有 $k$ 个独立好 Hecke 行。

用前稿 §五的 $E_\beta B_\kappa$ 和联合系数域 $F=\mathbf Q(\zeta_L)^+$。$E_\beta$ 用 $W_\beta$ 的正规角色中心和（Steinberg 用其有理角色）；$\beta$ 阶整除 $L$，无第二个无关的系数域。$B_\kappa$ 将全部同时共轭槽精确按 $\kappa^{\pm h}$ 划分。固定联合槽内有 $s$ 个对 $\operatorname{Gal}(\overline{\mathbf Q}/F)$ 稳定的好系统时，存在支持于该子集及其所有同时共轭的非零有理整对应，其范数对数 $\ll(p/s)\log p$。这是前稿的 $md$ 对 $d(m-s)$ 整迹论证，$d=\varphi(L)/2$。补乘二反射 $U_{r_1}U_{r_2}$，在所得原源上杀 $H\mathbf Q(\zeta_{6p})$ 中的挠，同时增加的范数对数只有 $O(\log p)$。当 $s>C_0\log p$ 时，源路径向量范数 $\ll |z|$，最短源整周期 $\ge p^{-C}$。故其像作为 Lie 向量为零，在该对应存活的全部同时共轭中都得到真实原积分为零。逐次取走成组共轭，最后每个联合槽至多有 $C_0\log p$ 个好系统未检出。记余下的**已检出**系统为 $\mathcal G_h$，各 $h$ 互为系数共轭。

依序看 $n\le R,\ n\equiv2\bmod3$ 的行 $(a_n(g))_{g\in\mathcal G_h}$。由 (3) 去掉至多 $C_0\log p$ 个坐标后，行秩仍至少 $k-C_0\log p$。取每个首次增加秩的指标 $n_j$，对全部 $h$ 相同。令 $\Delta_j$ 是前 $j$ 个相应行的实 Gram 行列式。因 $\mathcal G_1$ 在固定 $F$ 后稳定，
$$
       0\ne\Delta_j\in\mathcal O_F,\qquad
                0<\iota_h(\Delta_j)\le\exp(C R\log p).
$$
非零代数整数的范数至少一，故对每个 $j$ 欠缺 $\iota_h(\Delta_j)\ge e^{-p^{1-\eta}}$ 的 $h$ 至多 $O(dR\log p/p^{1-\eta})$。另一方面，(4) 及同一正整范数给所有 $(h,n)$ 中欠缺 $|S_{h,tn}|\ge e^{-p^{1-\eta}}$ 的数目至多 $O(d p^\eta\log p)$，$1\le n<p$；这里 $t$ 是**固定实际复尖**的频率乘数。取 $\eta>0$ 使 $p^\eta\log p=o(k)$ 及 $R\log p=o(p^{1-\eta})$，则至少一对 $(h,n_j)$ 同时满足两界。若只在一个嵌入上用 Gram 范数，会损失随 $L$ 增长的因子，因而不能代替这个双计数。

在该 $h$ 及 $n_j$，单位正交组合消去此前的所有可见 Hecke 行；首系数的通常 Hecke 因子的模是该行到前面空间的距离，平方为 $\iota_h(\Delta_j/\Delta_{j-1})$。因 $4\equiv1\bmod3$，每个 $n/4$ 项仍属已消前槽。(5) 给首非零项积分系数模至少 $\exp(-C p^{1-\eta}-C R\log p)$。所用至多 $O(p)$ 个规范微分的 Petersson 范数各 $\le p^C$：从规范首一 $g(z/(3p))$ 出发，满标有限群施以上述未除 $S$ 的投影，群阶、清分母、参考向量范数和固定二旧映射均受 $p^C$ 控制。原尖上 Cauchy 的尾积分除以 $|z|^{n_j+1}$ 至多 $\exp(CR)p^C$。$|z|\le e^{-c' p}$ 遂令所选首项严格主导，与该组合已经检出的零积分矛盾。

在 $f\le p^{1/3-\epsilon}$ 时取 $R=\lfloor p^{1/3+\epsilon/4}\rfloor$，(6) 给 $\log\operatorname{den}J=o(p^{4/3})$。由原 $K=M$ 的三周期下界 $h(J)\gg p^{4/3}$，得 $h(J)\sim L_\infty$；同一二维混合周期式 $p\sqrt{1+L_\infty}\ll 1+h(J)+\log p$ 遂给 $L_\infty\gg p^2$。两者见 [R2063](../notes/2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)。已整时直接用二维式，$f\le p^{1-\epsilon}$ 可取 $R=\lfloor p^{\epsilon/4}\rfloor$。两段均有 $AR^2\le p^{1-\delta}$，所需 $k$ 及 $\eta$ 可依次选取。由前段矛盾即得 (2)。

## 5. 真实 $p$ 处取向何时避开两条缺线

原 $K=k(E[2])=M$ 上，取 R2052 与后续有理 CM 同构的同一特征线。经一个不改射影像的有理二扭，原 $p$-挠与 $A_\gamma:y^2=x^3+\gamma^4$ 的 $p$-挠沿同一标架相合；对本节只需要三初射影比较，故任何尚保留的四次标量亦消。令 $A_1:y^2=x^3+1$。在 $p>3$ 它具有好 CM 约化；CM 互反对 $M_p^\times$ 的单位给其 $p$-挠特征为该单位或其逆，另一 CM 嵌入取共轭，射影上也只取逆。在残余环面上，这使 $A_1$ 的满三初旋转角为物理 $\kappa_0^{\pm1}$，其中 $\kappa_0$ 是 $\rho$ 的原标记角。由同一 $M$-标架比较 $A_\gamma/A_1$，惯性比值为 $\mu_3$ 的立方 Kummer 角；取射影商或取逆保持其非平性。其非平条件为 $3\nmid v_p\gamma$。原 R294 的同一权型比较给 $v_p\gamma\equiv v_pJ\bmod3$（若反向选择则同换号，非平条件不变）。因此若 $9\mid p+1$ 且 $3\nmid v_pJ$，$\rho_p$ 等于 $\kappa_0^{\pm1}$ 乘一个真实非平三角。$\rho$ 为满三初，故在残余 $\mu_3$ 上仍忠实。对于 $\theta_p=1$ 的低低角，$\Omega_p=\rho_p^j$，而物理 $\kappa=\kappa_0^j$ 至同时取逆。两者不能相等或相反：同向之差非平三角，反向若相等则原 $\kappa_0^2$ 阶 $L\ge9$ 必至多为三。此为 (1)，没有用 $\rho$ 的任意抽象自同构重定测角。若 $\theta_p\ne1$ 或 $3\mid v_pJ$，须直接依 (1) 检验，不能从本例推断。
