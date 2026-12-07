# R2076：完整三初旋转与两个原低阶标记的一致导子窗

2026-12-07（台北），Astra-serre-272e3495-20261206。所有量词始终指同一个原非 CM \(E/\mathbf Q\) 与实际异常 \(p>37\)，没有另选曲线或另选一个小导子替代域。

## 正式结论

设原 \(p\)-正规化子二次域与原二挠符号域均为 \(M=\mathbf Q(\sqrt{-3})\)。记 \(\chi_2,\chi_J\) 为两个实际低阶三次角，允许平凡；\(C\) 为原 \(p\) 射影旋转群。由原满正规化子化约，\(C\) 的阶为 \(p+1\)。置
\[
 L=3^{v_3(p+1)},\qquad
 \rho:C\twoheadrightarrow\mu_L,\qquad
 \Omega=\chi_2^a\chi_J^b\rho^j,\quad a,b,j\in\{1,-1\}.
\]
沿原 \(G_M\) 的表示拉回上述角色。要求 \(\Omega\) 非平凡且像为 \(\mu_L\)；当 \(L>3\) 时它自动满，当 \(L=3\) 时这等价于非平凡。令 \(f_\Omega\) 是乘积角本身在 \(3p\) 外的真实环类导子。

若 \(\Omega_2=1\) 或 \(\Omega_3=1\)，则对每个固定 \(\varepsilon>0\)，全部充分大的原 \(p\) 有下列一致结论；阈值不依赖可能增长的 \(L\)、各个角的导子和原分母。

| 原真实导子条件 | 结论 |
| --- | --- |
| \(f_\Omega\le p^{3/4-\varepsilon}\)，任意原有理分母 | \(J=j(E)\) 为整数，继而该原输入不存在 |
| \(f_\Omega\le p^{1-\varepsilon}\)，不预设整性 | \(\log^+|J|\ll_\varepsilon p^{2-\varepsilon/4}(\log p)^2\) |
| 已知 \(J\in\mathbf Z\) | \(f_\Omega\ge p^{1-o(1)}\) |
| 任意原有理 \(J\) | \(f_\Omega\ge p^{3/4-o(1)}\) |

第二行只界定无穷处大小，**不是**完整有理高度或全部分母的上界。第一行把同一原分母的整性与 R2061 的原 \(M\)-CM 平方下界结合，确实排首枚原异常素数。这里不把 \(f_\Omega\) 与原低低角 \(\chi_2^a\chi_J^b\) 的导子互换。

当原低低角在二、三处都非平凡而在 \(p\) 处平凡时，原来的可见因子具有负根数；该事实不自动给秩一。完整 \(\rho\) 在实际三阶惯性上保持非平凡，即使 \(9\mid p+1\) 而三阶商已经杀掉该惯性。因此，当实际局部角色允许选 \(j\) 清掉二处或三处时，本文处理的是新的实际乘积角。在二处，\(v_2J>0\)、\(3\nmid v_2J\) 与非平凡低低二角就提供这个真实选择。三处必须另核两角处于同一局部线，不能只凭它们阶为三。

## 增长角色阶的完整支付

有限处的论证只在同一个原极点、同一个剩余域和同一个根单位嵌入进行。原有向三标源的 \(L\) 阶 deck 与真实 Galois 作用满足 \(\sigma P=uP\)，对指定的联合 Hecke 与角色槽应用 Nekovář。物理 \(p\) 角色保留为完整 \(\kappa=\rho^{\pm j}\)。R2071 的两矩阵 Hadamard 论证适用于任意该 \(\kappa\)，给 \(\gg\sqrt p\) 的支撑下界；固定格的真实环面列坏型数仍为 \(p^{o(1)}(1+f_\Omega^2/p)\)。

复高度另使用真实联合整格。准确主系列型域 \(F_D\) 与 \(F_L=\mathbf Q(\zeta_L)^+\) 无交；在 \(F_DF_L\) 上的 \(md\) 个整对应，对 \(d(m-k)\) 个坏联合槽取评价，\(d\) 在变量与约束两边同时出现。不能先固定一个母形式，再假设其全部本原 \(\Omega^b\) 槽都秩零。整迹中的两个角始终一起共轭。

原点与尖差的挠由两枚 \(r\equiv-1\pmod{6p}\) 的真实 Hecke 因子
\[
                         T_r^2-(r+1)^2
\]
消去。在原二面体域中的 Frobenius 是反射，平方一，不随 \(L\) 增长；两枚素数在模 \(12p\) 的两个互素剩余类分别由 Linnik 取得，大小为 \(p^{O(1)}\)。两个因子的对数范数只付 \(O(\log p)\)。源 Belyi 度为 \(O(p^3)\)，按 R1928 的全源整周期下界支付增长的源，不向单独等源因子借一个未证明的周期界。

## 冻结证明与原文核查

完整冻结源为 [完整三初旋转稿](../notes/2026-12-07-the-full-three-primary-rotation-in-the-two-low-division-comparisons.md)，提交 **947f96a1e643d45b5a8a9ac3fdda33bbae9deb31**、blob **a645839a0c8fb4be03b8c4505041f3f0ebf13652**。root 全文及第五节联合整数格、两反射消挠和源周期接口已核。此前提交 452004ad 单独证明整性，本条包含后续完整高度证明。

[Cai–Shu–Tian，刊本 §§2、3A Lemma 3.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=35) 的真实局部 Hom 与根数关系已根直接核读。[Xylouris，Acta Arithmetica 150 (2011), pp.65–66, Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/83078#page=2) 已直接核读；这里只使用绝对多项式的最小素数界，不依赖最新数值常数。Nekovář 的 A′ 按原 \(H/M\)、指定系数嵌入及 CM 域条件使用，见下文。

依赖：[R2070](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md)、[R2071](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)、[R2075](R2075-first-prime-exclusions-for-the-two-original-low-division-comparisons.md)、[R2062](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md)、[R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)。原题的变化大导子、其它原二次域和孤立首素数仍开放。

## 完整证明

### 完整三初旋转与两份低层标记的同一极点

令 $E/\mathbf Q$ 为原非 CM 曲线，$p>37$ 为其一枚原非裂 Cartan 正规化子异常素数。假设原二次商和原二挠判别式域都等于 $M=\mathbf Q(\sqrt{-3})$。于是 $p$ 在 $M$ 惰。以 $J=j(E)$，以 $\chi_2,\chi_J$ 分别表示 $G_M$ 在实际二挠三条线以及实际三挠四条线的三种二二分划上的有向角。允许其中一角平凡。令 $C$ 是真实 $p$ 射影像的旋转群，取
$$
 L=3^{v_3(p+1)},\quad \rho:C\longrightarrow\mu_L
$$
为满射，并沿实际 $G_M\to C$ 拉回。这里使用 Furio–Lombardo 的原满正规化子定理；即使原 $p$ 惯性只有旋转群的三分之一，$G_M$ 的旋转像仍满。对 $a,b=\pm1$, $j=\pm1$ 固定
$$
               \Omega=\chi_2^a\chi_J^b\rho^j .
$$
记 $f_\Omega$ 为它在 $3p$ 外的环类导子。它是反圆分角，因各二面体表示的 transfer，在有理 idèle 上平凡。令 $H/M$ 是 $\Omega$ 的切出域。以下先要求 $\Omega$ 非平且满 $\mu_L$；$L>3$ 时自动，$L=3$ 时即非平。

**定理。** 若 $\Omega_2=1$ 或 $\Omega_3=1$，则对每个固定 $\epsilon>0$ 及所有充分大的 $p$，
$$
                   f_\Omega\le p^{3/4-\epsilon}
                   \quad\Longrightarrow\quad J\in\mathbf Z.          \tag{1}
$$
阈值独立于 $L$ 和所有三个原角。这里的 $p$ 角与两个小层一起出现在原有向模曲线及同一个点上；导子是**乘积角本身**的导子。允许裸立方分拆域、二挠域、旋转域各自有大导子。前三节独立证明整性，第五节另付完整联合系数域上的复高度。

## 1. 真有向源

以齐次三个标记分别记录二挠三点（$S_3$）、三挠四线的三个分划（$S_4/V_4=S_3$）、原非裂 Cartan 方向（$C\rtimes\{1,c\}$）。选同一个复共轭作反射基线；$c$ 在每个有向循环上取逆。在三个正部分 $A_3\times A_3\times C$ 上取核
$$
      G^0=\ker\big[(z_2,z_3,t)\longmapsto z_2^a z_3^b\rho(t)^j\big].
$$
在 $3$ 处的几何群取上述群在实际满标群内的完整反像，故保留 $V_4$。在 $p$ 处保留所有标量。该源在 $M$ 上有定向定义，$c$ 同时反转三个标签；局部 $p$ 行列式仍满，因为 $C^{L/3}$ 中有行列式非平方的元（$L/3$ 是奇数），再乘标量取得全部平方。满标 Weil 配对分量按通常行列式作用下降。取 $G^0$ 在满标上的商，原三个标记合成给 $P\in Y(H)$。剩余 deck $B=(A_3\times A_3\times C)/G^0$ 为 $L$ 阶；可在 $M$ 上取一个 $p$ 端平移 $u$ 代表生成元，且 $u^c=u^{-1}$。固定生成元及符号后
$$
                   \sigma P=uP,\quad \Omega(\sigma)=\zeta_L
$$
对 $H/M$ 的某生成元 $\sigma$ 成立。此处用整个 $C$ 的平移，二标记自身的 deck 只有三阶。原尖宽 $6p$：$p$ 端非平幺幂不在 $C$，$2$ 端奇换位不在有向群；$2p$ 的倍数若非三的倍数，其 $p,2$ 端已经恒等，余下三分划上的非平三转不能入核。此论证在任一满标尖共轭后相同。

若 $q$ 是 $J$ 的极点，则原 Tate 条件给 $q>p+1$ 且 $p\mid v_q(\operatorname{den}J)$。$k(E[2])=M$ 使极点赋值为偶，故二标在此未歧。原 $p$ 射影像在极点惯性平凡。若 $f_\Omega<p$，则 $\Omega$ 在 $q$ 未歧，随之 $\chi_J$ 亦未歧，故极点赋值被 $3$ 整除。实际参数 $t_q$ 的深度为 $v_q(\operatorname{den}J)/(6p)\ge1$。不论 $H/M$ 的剩余次数多大，均在同一个 $q$ 处选择满标尖与真实 Tate 参数。

## 2. 两种小局部角下的真环面周期

当 $\Omega_3=1$ 时取判别式三的定四元数代数。三处取剩余 $\mathbf F_9^\times/\mathbf F_3^\times$ 的忠实四次角和适当的均匀子投影，如 R2070。二处用球形表示；若 $\Omega_2$ 非平，在环类轨的二处选其精确乘子阶。若 $\Omega_2=1$ 而 $\Omega_3$ 非平，则取判别式二的 Hamilton 代数与 Hurwitz 极大阶，三处取真实 $\operatorname{GL}_2(\mathbf F_3)$ 作用的二维 cuspidal $\mathrm{Std}_3$。三处角在 $3$-进单位上阶至多三：$\chi_2,\chi_J$ 各阶三，$\rho$ 的三处惯性取自潜好特纤维的实际自同构群（其三部分阶至多三），潜乘时此射影惯性平凡。均匀子 $\sqrt{-3}$ 的平方在有理基域，故奇阶反圆分角在该元取一。由 $3$-进对数，$1+9\mathcal O_{M,3}$ 的元皆为立方，故其环类导子 $3^c$ 有 $c=1,2$。使用 [Hurwitz 真周期及三处测试](../notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md) 的顶点 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$，其整环面的剩余单位群给实际 $\mathrm{Std}_3$ 的一个非平幺幂特征。测轨的有效母导子至多 $3f_\Omega$。Hamilton 二处的模 $\mathfrak P_2$ 剩余为 $\mathbf F_4$，整框架保 $\zeta_3$ 的方向，因而没有反向轴项。

上述两种代数均在 $p$ 分裂。对每个 $\alpha:\mathbf F_p^\times\to\mathbf C^\times$，$\alpha^2\ne1$，在 $p$ 用有限主系列 $\pi_\alpha$。$M_p^\times$ 的单位角 $\upsilon=\Omega_p|_{\mathcal O_{M,p}^\times}$ 保留原值，包括可能增长的阶。非裂测环面 $C$ 自由传递于 $\mathbf P^1(\mathbf F_p)$，故每个 $\upsilon$ 均有一维测试线。环类 Riesz 向量非零时，其真自守谱支撑上至少有一个 $g$ 满足 $L(g_M,\Omega,1)\ne0$。两种小局部模型给原所需的二维 $\mathrm{Std}_3$；二处由 Steinberg 或球形的三条旧退化线给所需的 $\mathrm{Std}_2$。这是全 Hecke 周期的非零性，不要求原点具有额外的 $M$-CM 结构。

以下给对全部 $\alpha$ 的坏型数界，常数与 $L$ 无关。在 R2070 §八不加 $T_r$，以实际环类有向点及至多固定数个小层标架作一列和，权 $c_i$ 是 $\Omega$ 的真环类相位，模恒一。若全局单位有稳子，则 $\prod_v\Omega_v(\zeta_3)=1$ 给出相容性；原始 $p$ 端即保留了 $\upsilon$。三处非平时的标架内积乘入群代数元 $X$，取值模至多一，与 $\alpha$ 无关。判别式三代数中反向若 $\upsilon\ne1$ 则因奇阶 $\upsilon\ne\upsilon^{-1}$ 正交；若 $\upsilon=1$，全角为 $\operatorname{Pic}(\mathcal O_{f_\Omega})$ 上的非平满角，反向伙伴 $z\mapsto z_0/z$ 的相位比为
$$
           \alpha(-1)\xi\, \Omega(z)^2/\Omega(z_0),
                        \qquad \xi^4=1 .
$$
一正比例的 $z$ 满足 $|(\Omega(z)^2/\Omega(z_0))^4-1|\ge1$，这由奇数 $L\ge3$ 次根的均匀分布直接得到。对这些点，$|1+\alpha(-1)\xi\Omega(z)^2/\Omega(z_0)|\ge1/4$。因此每个奇偶类的归一同轴主项有绝对正下界。若有额外单位的 $f_\Omega=1$，当 $\upsilon=1$ 且 $\Omega_3=1$ 因 $h_M=1$ 根本不会有非平 $\Omega$；其余情形按原单位作用和相应测试线成轨，相同的论证适用。

异轴项仍在同一个 $e_\upsilon X e_\upsilon$ 内，其中 $e_\upsilon=|C|^{-1}\sum\overline{\upsilon(c)}[c]$。任一异轴双陪集有 $\gg p^2$ 个元。定四元数格的 ELMV 整迹计数给 $\sum_D m_D^2\ll p^{o(1)}(f_\Omega^2+f_\Omega^4/p)$，和角的阶无关。将有限群 Plancherel 对全部 $\pi_\alpha$ 求和，而非归一到某个准确阶；除以环类数平方并用 $\dim\pi_\alpha=p+1$，可得
$$
 \#\{\alpha:\alpha^2\ne1,\ w^\alpha_\Omega=0\}
              \ll p^{o(1)}(1+f_\Omega^2/p).                           \tag{2}
$$
模 $p$ 双轴合并仍严格对应真实同轴，因为本窗内 $12(3f_\Omega)^2<p^2$。原每个小层的母格均固定，式中 $p^{o(1)}$ 不依赖 $L$。详见 [有限群 Plancherel 的原证明](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md) §八以及 [ELMV，Proposition 3.4](https://ems.press/content/serial-article-files/44237?nt=1#page=22)。

## 3. 固定一个系数嵌入的极点

非零周期给的 $g$ 在 $p$ 为主系列，因 $p$ 惰于 $M$ 它不可能 CM 于 $M$（从未歧二次域诱导出可约主系列时两个惯性角相等，与 $\alpha^2\ne1$ 冲突）。$H/\mathbf Q$ 是奇阶旋转的二面体域，其唯一二次域为 $M$，故即使 $g$ 有其它 CM 域也满足 [Nekovář，Theorem A′ 及 §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4) 的 CM 域条件；选其定理所给容许辅助素数。$\Omega,\Omega^{-1}$ 两个**指定**系数嵌入上的相对 Mordell–Weil 分量为零。$F_g\cap\mathbf Q(\zeta_L)^+$ 可以非平。以下不将这一结论提升为 $A_g(H)$ 的所有本原分量秩零。

具体取 $Z=[dP-D]$，$D=j^*(\infty), d=\deg D$，于是 $\sigma^t Z=u^t Z$。选一个定义于 $M$ 的 Eichler–Shimura 同态到 $A_g$，并选其固定 Hecke 系数嵌入给的微分。所有所需有限局部向量用这些同态线性张成：满 $6p$ 层上给两条横截线，先取一条对偶再取另一条，可得真循环 $(6p)^2$ 同源；遗忘多余标记、各满标平移和子群迹均为算术对应。固定配对分量后按有向群下降至 $M$，选择 $M$ 上的 $p$-deck 特征可在微分系数域中完成。把 $Z$ 送入 $A_g(H)\otimes_{F_g}\overline{\mathbf Q}$ 的记法，意指先将点群有理化再按选定 $F_g$-嵌入扩标量。由上面的秩零，应用
$$
       L^{-1}\sum_{t\bmod L}\zeta_L^{-t}\sigma^t
$$
的像为零（逆向约定用倒角）。对任一固定 $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_q$ 应用相应归一化微分的阿贝尔对数。其在同一 $g$-微分上的 Hecke 作用是该固定嵌入的标量。因为 $u^t D=D$，在每个移后的相应尖以真参数取对数，Manin–Drinfeld 消掉 $[d\,u^t c-D]$ 的尖常数。得到**物理** $p$-角 $\kappa=\rho^{\pm j}$、两个匹配的三转角上的局部原积分为零。只需这一个嵌入及它的同时共轭；所写 $L^{-1}$ 是 $q$-单位。整个论证对所有 $g,\alpha$ 固定同一个 $q$、满标、$\zeta_p$ 及根单位嵌入，未作用于 Tate 参数本身。

取真实三处幺幂首频可见的方向：对任一固定尖两非平三转线中恰一条有首频；若与所选取向相反，统一改所有角的逆，前述 Nekovář 结论同时给出。二处球形旧型在两个 étale 退化线首频符号相反、三转本征权不同，差是 $\zeta_3-\zeta_3^2$ 的单位根倍，$\mu_2$ 退化线从第四频起；Steinberg 的两个三转本征线首频亦均非零。不同 $\alpha$ 在同一尖有相同的 $\kappa$（或全部同时取逆）。在 $p$-主系列用分裂环面正规向量归一，其首频 Gauss 和是 $q$ 单位；移至真正非裂 Cartan 的 $\kappa$ 权线，首系数只差 $q$ 单位即
$$
 S_\alpha=\sum_{x\in\mathbf F_p}
     \alpha^{-1}(x^2-d)\kappa([x+\tau])\zeta_p^{tx},\qquad
     \tau^2=d,\quad (d/p)=-1,\quad t\ne0 .
$$
这些归一及全部后续系数在 $q$ 整，因为满标平移保整而投影仅除 $p(p^2-1)$、固定小型常数及 $L$。在 $v_q(t_q)\ge1$ 的闭盘，$(n-1)v_q(t_q)-v_q(n)\ge1$ 对所有 $n\ge2$ 成立。积分为零遂给 $S_\alpha\equiv0$。因此以下同一剩余函数的乘法 Fourier 支撑除至多两个低型，只有 (2) 计数中的坏型：
$$
          F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\zeta_p^{tx},
                           \qquad v\in\mathbf F_p^\times .
$$
此处数值归约于 $\overline{\mathbf F}_q$ 而 $x,v$ 的指标在 $\mathbf F_p$。

任取非平方 $\lambda\in\mathbf F_p^\times$，令 $T(u)=1+\lambda u$，$U$ 为 $u,T(u)$ 均非零平方的集合。二次字符和给 $4|U|=p-2+(-1/p)$。两矩阵 $F(-du/v),F(-dT(u)/T(v))$ 的秩均至多为 $s=|\mathrm{supp}\widehat F|$。非对角时两个根参数之比为 $\lambda v/T(v)$，恰非平方，故其 Hadamard 积为零；对角元为 $F(-d)^2=\kappa([\tau])^2\ne0$。于是 $s^2\ge |U|$。这同 (2) 在 $f_\Omega\le p^{3/4-\epsilon}$ 相矛盾，证成 (1)。

## 4. 三重野分支及实际适用的惯性

对原低低角 $\theta=\chi_2^a\chi_J^b$，若 $\theta_2,\theta_3\ne1$ 且 $\theta_p=1$，原低低源的所有可见相对因子确实具有全局根数 $-1$。二处球形或 Steinberg 的除代数侧无法给非平 $\theta_2$，三处深零 cuspidal 的除代数侧在分歧 $M_3$ 单位上平凡；$p$ 处原 Cartan 平线直接给 split toric Hom。其它位球形可选 split，实位权二须 division。由 Tunnell–Saito 的逐处判别及互反得到负号，[Cai–Shu–Tian，§3A Lemma 3.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=35)。这本身未给实际秩一。若 $9\mid p+1$，三阶商 $\Gamma$ 对所有非 $p$ 处实际三阶惯性平凡，不会清掉这两个野因子；若改用满 $\rho$，其在任一出现的真实三阶旋转惯性上非平。

具体在 $2$ 处，$M_2/\mathbf Q_2$ 未歧，反圆分奇阶且惯性阶至多三的角均由 $\mathbf F_4^\times/\mathbf F_2^\times$ 的三角给出，均匀子 $2\in\mathbf Q_2^\times$ 取一。若 $3\nmid v_2J$ 且 $v_2J>0$，潜在好约化所需真惯性含三阶（$12\mid e\,v_2\Delta$ 及 $3v_2 c_4=v_2J+v_2\Delta$）。原 $p$-挠忠实见到它，故 $\rho_2$ 是该线生成元。若 $\theta_2\ne1$，某一 $j=\pm1$ 因此使 $\Omega_2=1$，无须限制 $v_3(p+1)$。在 $3$ 处若 $\theta_3$ 与所观测的 $\rho_3$ 属同一非平线，可同样用选择 $j$ 清掉它；此处的假设须由实际局部角验证，不能仅凭两个角的阶都为三。尚未从一个已知 $\theta$ 的导子小推出某个 $f_\Omega$ 自动小，亦没有把同一点的 deck 共轭计作第二个独立的秩一参考周期。

## 5. 联合 Hecke 与 deck 的整对应

除去有限个 $p$，同一原点其实满足
$$
    f_\Omega\le p^{1-\epsilon}\ \Longrightarrow\
          \log^+|J|\ll_\epsilon p^{2-\epsilon/4}(\log p)^2 .          \tag{3}
$$
特别是每个已整原点有 $f_\Omega\ge p^{1-o(1)}$，而对**任意分母**有 $f_\Omega\ge p^{3/4-o(1)}$。以下证明不在 $F_g$ 固定之后独立移动 $\Omega$，也不需要 $d_\Omega=[\mathbf Q(\zeta_L)^+:\mathbf Q]$ 有界。

**同一对角的秩零系统。** 令 $R=p^{\epsilon/4}$，在 $(R/2,R)$ 取素于 $6pf_\Omega$ 且在 $M$ 惰的 $k\gg_\epsilon R/\log p$ 个素数。Hecke $T_r$ 把同一 $\Omega$ 的环面列变为乘子阶在 $r$ 下降一级的列的非零倍数：$M_r^\times$ 传递于全部 $r+1$ 条边，局部未歧角在有理均匀子上平凡。固定任一大准确阶 $D=p-1$ 或 $(p-1)/2$，在 $\operatorname{ord}\alpha=D$ 上用第二节的同轴正下界及 R2070 §八相同估计，得
$$
 \mathbb E_\alpha|G_{rs}^\alpha-c_r\mathbf1_{r=s}|^2
     \ll p^{o(1)}\bigl(p^{-1}+f_\Omega^2R^2p^{-2}\bigr).
$$
分母是两列真实环类数的乘积；无界的 $\upsilon$ 只改变 $e_\upsilon$ 的单位根系数，Hurwitz 三标记内积也不依赖 $\alpha$。另 $12(3f_\Omega)^2R^2<p^2$ 排除模 $p$ 偶然同轴。求和 $k^2$ 个矩阵元给 $o(k)$，遂有同一个 $\alpha$ 使至少 $k/2$ 个列独立。每个 $T_r$ 在单一本原系统的全部重数上为同一标量，故这个 $\alpha$ 型在**所指定 $\Omega$** 上支撑至少 $k/2$ 个不同的相对秩零系统。其它 $\alpha$ 只能通过保持联合特征对的 Galois 共轭使用。

**联合整格。** 令 $Y$ 为第一节真源的有理下降，$\mathscr J$ 为其 Jacobian；在 $M$ 上按已定标架辨认其几何分量。记
$$
   F_D=\mathbf Q(\zeta_D)^+,\quad F_L=\mathbf Q(\zeta_L)^+,\quad F=F_D F_L.
$$
因为 $p\equiv2\bmod3$，$(D,L)=1$，故两个实型域线性无交。对满标至原源的商映 $\pi$，用 R2062 §五的整 $p$ 型中心和
$$
  E_\alpha=\pi_*\sum_{g\in\operatorname{GL}_2(\mathbf F_p)}
                 \operatorname{tr}V_\alpha(g^{-1})[g]\,\pi^* .
$$
它在 $V_\alpha$ 上为非零公用标量，其余型上为零；系数在 $\mathcal O_{F_D}$。在有向源上另取
$$
       B_\kappa=\sum_{t\bmod L}(\zeta_L^t+\zeta_L^{-t})u^t.
$$
因 $u^c=u^{-1}$，每个 $u^t+u^{-t}$ 是有理整对应。$B_\kappa$ 在 $u=\zeta_L,\zeta_L^{-1}$ 两槽上皆等于 $L$，其余全为零；$u$ 的取向依第一节随物理 $\kappa$ 定标。满 Weil 分量上的远 Hecke 与标记变换可交换；若在一个几何分量上行列式返回时需经过反射，$u$ 与 $u^{-1}$ 互换，所以对称的 $B_\kappa$ 仍与全部远 Hecke 交换。中心 $E_\alpha$ 亦与这两个作用交换。两个整和及其全部共轭在 Hodge 范数下的算子范数为 $p^{O(1)}$，分别由拉回取迹度、有限群阶和 $2L$ 控制。

在指定的 $(V_\alpha,\{\kappa,\kappa^{-1}\})$ 对中，出现的不同远 Hecke 系统至多 $m\ll p$：逐一扭 $\alpha^{-1}$，在 $p$ 惯性变为 $1,\alpha^{-2}$，精确导指数一，皆来自固定 nebentype 的 $S_2(\Gamma_0(36p),\alpha^{-2})$。保留源上所有实际重数，合计时每个不同系统只占一个评价槽。如 R2062 §七，先逐坏素去 Euler 系数，用整重 Sturm 界和好 Hecke 代数的谱分离，选 $m$ 个素于 $6p$、大小 $\le p^{O(1)}$ 的 $t_i$，使 $a_{t_i}(g)$ 的评价矩阵可逆。这项在真 $(\alpha,\kappa)$ 槽内做，不遍历所有的 $\kappa^b$ 后再声称只有 $O(p)$ 个系统。

将上述至少 $k/2$ 份好系统及其在**两个标签同时固定**的 Galois 作用下的全闭包列为好。它们的全部同时共轭在固定的对应嵌入上仍为空的 Mordell–Weil 槽，因为这个零维结论是有理 Hecke 模与有理 Galois 模在联合分解后的结论。固定嵌入的坏槽至多 $m-k/2$。令 $d=[F:\mathbf Q]$，取两个实圆分域各自的基 $\zeta^i+\zeta^{-i}$（从 $i=0$ 到次数减一）再两两相乘得 $\beta_s$, $1\le s\le d$；所有嵌入绝对值至多四。构造 $md$ 个整对应
$$
        Z_{si}=\operatorname{Tr}_{F/\mathbf Q}
                       (\beta_s E_\alpha B_\kappa T_{t_i}).
$$
逐项的系数迹是有理整数，且 $\|Z_{si}\|\le p^{O(1)}$。每个 $(\alpha,\{\kappa,\kappa^{-1}\})$ 共轭槽上，迹中只有相应的一个域嵌入有贡献。可逆 Hecke 评价与基的独立性给这 $md$ 个对应的有理线性独立。任何整组合在坏槽上的全部 $d(m-k/2)$ 个共轭评价均为实代数整数；两组不同评价的最大距离至少一（取一非零差的全部共轭用范数）。令组合系数从 $0$ 到 $B$，把这些评价各分为长 $1/2$ 的区间。选择 $\log(2+B)\ll (m/k)\log p$，可使
$$
           (1+B)^{md}>(1+C p^C md B)^{d(m-k/2)} .
$$
得到一个非零整差 $T$，杀全部坏对且 $\log(2+\|T\|)\ll (p/k)\log p$。成倍的域次数 $d$ 在此被计算到变量和约束两侧，且 $\log d=O(\log p)$。这一步并无一个固定 $g$ 的全部本原 $\Omega^b$ 都好的前提。

**原点及尖挠。** $TZ$ 为挠。事实上对任一选定的 $g$-嵌入及 $H/M$ 角 $\lambda$，先在有理点上写 $\sigma^tZ=u^tZ$，再取 $\lambda$ 投影。$T$ 与 $H/M$ 的 Galois 作用交换，$B_\kappa$ 的每个共轭只保相应的一对 $\lambda,\lambda^{-1}$；另一方面 $T$ 在该联合槽若非零，该 $g$ 就是上述与这对 $\lambda$ 相容的好系统。把 $T Z$ 送到所有对应的简单因子及其重数上的 $M$-同态，第三节的 Nekovář 结论逐个使它的有理点模分量消失。因此 $T[P-c]$ 亦挠，其中 $c$ 是在该复尖所选的一个几何尖：$dT[P-c]=TZ-T[dc-D]$，后项由 Manin–Drinfeld 为挠；毋须逆转 $d$ 的二初部。点 $T[P-c]$ 定义于 $H\,\mathbf Q(\zeta_{6p})$。

可用两枚有控制大小的真实 Hecke 对应杀这个挠点，不损失 $L$ 的幂。令 $N=6p$，由 Linnik 在模 $2N$ 的两个互素剩余类 $N-1,2N-1$ 中各取一枚素数 $r_1,r_2\ll p^C$。二者互异且皆 $\equiv-1\bmod N$。在 $M$ 惰，故每个算术 Frobenius 提升在二面体 $\operatorname{Gal}(H/\mathbf Q)$ 均为反射，平方一；即使 $H/\mathbf Q$ 在 $r$ 分歧，剩余次数仍至多二。在 $\mathbf Q(\zeta_N)$ 中亦为平方一。原模曲线和其 Jacobian 在两处都有好约化。令
$$
                       U_r=T_r^2-(r+1)^2 .
$$
在保全部 Weil 配对分量的真 Jacobian 上 Eichler–Shimura 给 $T_r=\mathrm{Fr}_r+r\langle r\rangle\mathrm{Fr}_r^{-1}$；$\langle r\rangle=\langle-1\rangle=1$ 由标量作用。若第一次 $T_r$ 交换两个 $M$ 分量，二次已返回原几何分量，恒等式即 $T_r^2=\mathrm{Fr}_r^2+2r+r^2\mathrm{Fr}_r^{-2}$。原点和尖差在原剩余域上均被 $\mathrm{Fr}_r^2$ 固定，故 $U_r$ 杀其于 $r$ 以外的挠部分；此处用好约化的素于 $r$ 挠专化单射。两枚 $U_r$ 乘积杀整点的全部挠。对任一规范系统 Deligne 给 $|a_r|\le 2\sqrt r$，故 $|a_r^2-(r+1)^2|\ge(r-1)^2>0$，所有共轭算子范数均 $p^{O(1)}$。替换 $T$ 为 $U_{r_1}U_{r_2}T$ 后仍保同一好槽，且 $T[P-c]=0$。这里不将包含 $L$ 次环类扩张的挠指数直接取为 $2L$，无需预设全源在三处纯环面约化。

**复尖首项和完整周期。** 因 $(D,L)=1$，$F_D$ 的任意嵌入可在固定 $\kappa$ 的同时延至系数域；固定实际 $\zeta_p$ 和原尖不变。R2070 §四的准确阶二阶矩给某个共轭 $\alpha'$ 使 $|S_{\alpha'}|\gg\sqrt p$：对 $z\ne1$ 的圆锥 $x^2-d=z(y^2-d)$，$t(x-y)$ 在无穷处有简单极，非平 Artin–Schreier 层乘至多固定个点处驯分歧的 $\kappa$-Kummer 层，导子界不依赖 $\kappa$ 的阶。$z=1$ 同样给 $p+O(\sqrt p)$。$T$ 在每一个成对共轭槽非零，故在这个 $\alpha'$、同一个 $\kappa$ 中有一个真正存活的好系统。按 R2062 §四的满标首一向量与有限矩阵系数比较，其在原尖的首项模 $\gg p^{-C}$ 且整条微分的 Petersson 范数 $\ll p^C$。变大的 $\kappa$ 的模型坐标仍全是单位模，$2,3$ 端的有限型固定。若为二旧型，首项两个 étale 系数的差及 $\mu_2$ 起于四阶的事实同第三节；$3$ 端恰选定一个相反方向。Cauchy 估计于是使相应原积分在 $0<|t_\infty|<p^{-C'}$ 内非零。

另一方面令 $v=\int_c^P$ 为完整源 Jacobian 的路径对数。其 Hodge 对偶范数 $\ll |t_\infty|$，而 $Tv$ 为源上的真实整周期。源 Belyi 度 $\mu\le C|\operatorname{PGL}_2(\mathbf F_p)|\ll p^3$，分支在固定三个 $j$ 值。R1928 §五的穿三点球面图提升及嵌入管闭形式给任一非零整周期范数 $\ge c/\mu$，常数与原 $Y$ 无关。这支付了随 $L$ 增大的源，未给单独一个等源因子的周期套相同界。若 $-\log|t_\infty|>C(1+p/k)\log p$，得 $Tv=0$，与同一真尖的存活微分积分非零矛盾。宽 $6p$ 给 (3)。最后由 R2061 主类 CM 比较，整 $J$ 有 $1+\log^+|J|\gg p^2$。结合 (1) 即得所述两个排除范围。
