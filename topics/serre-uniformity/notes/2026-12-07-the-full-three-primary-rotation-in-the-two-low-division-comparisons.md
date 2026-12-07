# 完整三初旋转与两份低层标记的同一极点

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
阈值独立于 $L$ 和所有三个原角。这里的 $p$ 角与两个小层一起出现在原有向模曲线及同一个点上；导子是**乘积角本身**的导子。允许裸立方分拆域、二挠域、旋转域各自有大导子。证明不使用仍待进一步匀整化的高 $L$ 复高度估计。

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

当 $\Omega_3=1$ 时取判别式三的定四元数代数。三处取剩余 $\mathbf F_9^\times/\mathbf F_3^\times$ 的忠实四次角和适当的均匀子投影，如 R2070。二处用球形表示；若 $\Omega_2$ 非平，在环类轨的二处选其精确乘子阶。若 $\Omega_2=1$ 而 $\Omega_3$ 非平，则取判别式二的 Hamilton 代数与 Hurwitz 极大阶，三处取真实 $\operatorname{GL}_2(\mathbf F_3)$ 作用的二维 cuspidal $\mathrm{Std}_3$。三处角在 $3$-进单位上阶至多三：$\chi_2,\chi_J$ 各阶三，$\rho$ 的三处惯性取自潜好特纤维的实际自同构群（其三部分阶至多三），潜乘时此射影惯性平凡。均匀子 $\sqrt{-3}$ 的平方在有理基域，故奇阶反圆分角在该元取一。由 $3$-进对数，$1+9\mathcal O_{M,3}$ 的元皆为立方，故其环类导子 $3^c$ 有 $c=1,2$。使用 [Hurwitz 真周期及三处测试](2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md) 的顶点 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$，其整环面的剩余单位群给实际 $\mathrm{Std}_3$ 的一个非平幺幂特征。测轨的有效母导子至多 $3f_\Omega$。Hamilton 二处的模 $\mathfrak P_2$ 剩余为 $\mathbf F_4$，整框架保 $\zeta_3$ 的方向，因而没有反向轴项。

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
模 $p$ 双轴合并仍严格对应真实同轴，因为本窗内 $12(3f_\Omega)^2<p^2$。原每个小层的母格均固定，式中 $p^{o(1)}$ 不依赖 $L$。详见 [有限群 Plancherel 的原证明](2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md) §八以及 [ELMV，Proposition 3.4](https://ems.press/content/serial-article-files/44237?nt=1#page=22)。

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
