# 环面 Gram 矩阵的二阶矩与原三次导子的三分之二窗口

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原非裂 Cartan 正规化子异常素数，$J=j(E)$，$M=\mathbf Q(\sqrt{-3})$，**假设 $p$ 在 $M$ 惰**。取 R2057、R2064 两类原角色之一：裸情形 $\theta$ 是 $M(\sqrt[3]J)/M$ 的非平三次角色；相对情形原二次商 $K=M$，$\theta$ 是原旋转三角和裸三角在任一固定比较取向的非平商。设 $\theta_3=1$，令 $f$ 为 $\theta$ 的去 $3p$ 环类导子。保留实际 $p$ 端的单位角色 $\upsilon=\theta_p|_{\mathcal O_{M,p}^\times}$，允许它非平。  

**定理。** 对每个固定的 $0<\epsilon<2/3$，若 $f\le p^{2/3-\epsilon}$，则
$$
                  \log^+|J|\ll_\epsilon p^{2-\epsilon/8}(\log p)^2.       \tag{1}
$$
对已整 $J$，当原 $K$ 类数一时排除所有充分大 $p$，相对情形当然包括在内。在 R2057 确切阶筛的密度一素数集上，任意分母同样排除这些类数一原点，因为该筛在本窗口先给 $J$ 整。对任意原 $K$ 的裸角，(1) 本身仍成立。文末另给不靠整性的分母下界。此处不把不同 $\alpha$ 各自支撑的系统合成一个型的秩。

## 一、同一原环面积分的 Hecke 列

沿[两种比较与短整对应证明](2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md)，在判别式三的定四元数代数、类数一极大阶上取三处 $C_4$ 的忠实角。相对取奇主系列 $\alpha$，裸取偶主系列。具体在 $\mathbf F_p^\times$ 上平均的准确阶分别取 $D=p-1$、$D=(p-1)/2$。充分大时不含原型必须删去的低阶角。设 $R=p^{\epsilon/8}$，取 $R/2<r<R$ 内与 $6pf$ 互素、在 $M$ 惰的素数，个数 $k\gg_\epsilon R/\log p$。写 $h_u=|\operatorname {Pic}(\mathcal O_u)|$。局部惰素所有 $r+1$ 边是一个环面轨，故 $T_r w_f^\alpha$ 是同一 $\theta$ 的放大测试向量 $w_{fr}^\alpha$ 的非零倍数。将它按全部环类及极大阶左单位写为列和，省略整列共同非零 Haar 因子，每个 $r$ 有 $6h_{fr}$ 项，系数 $c_i$ 为与 $\alpha$ 无关的单位根。各项是长为一的有向环面权向量 $w_i^\alpha$。所有 $h_{fr}\asymp h_f R$，令 $n=6\max_r h_{fr}$，则 $n\ll_\epsilon fR\log\log(3pf)$。下文每次比较两列最多用 $2n$ 项。

每个无向轴是 $\mathbf F_p^2$ 中的非裂 Cartan。在本范围 $12 f^2 R^4<p^2$；故 $r\sqrt{-3}\,f$ 型的两条底层轴在模 $p$ 重合时，用 $sX_r\equiv\pm rX_s$ 并比较正定范数得到特征零同轴。最优乘子阶给 $r=s$。同列的定向重复只来自其最优阶单位，$fr>1$ 使模中心的单位平凡。若有反向，伙伴由一个固定 $b_0/b$ 确定。特别是任一底层无向轴计及全部六元群标记后的重数绝对有界。这里与下一节的广义特征值分别在四元数格及 $\mathbf F_p$ 上使用。

把每列除以 $\sqrt{h_{fr}}$ 得 $W_r^\alpha$。从 $\langle W_r^\alpha,W_s^\alpha\rangle$ 中先分出全部**同一无向轴**的贡献，它等于 $\mathbf1_{r=s}c_r$，$c_*<c_r<C_*$ 为绝对常数界，且 $c_r$ 不随所平均的 $\alpha$ 变化。逐项如下。

1. 未配对单项的自内积为一。有向重复若用整群轨计，中央稳子已消且系数相容；$fr>1$ 时没有非平有向单位。
2. $\upsilon\ne1$ 时，反向两线分别在同一个环面上有 $\upsilon,\upsilon^{-1}$，内积恒零。每个自内积仍是一。
3. $\upsilon=1$ 时，反向者共用同一单位向量，反射只乘固定奇偶的 $\alpha(-1)$；相对相位为三次类值 $\theta(b)^2/\theta(b_0)$ 乘四次根。此时 $\theta$ 的三处和 $p$ 处均平凡，故为 $\operatorname {Pic}(\mathcal O_f)$ 的非平三次角，在 $\operatorname {Pic}(\mathcal O_{fr})$ 上仍满。至少 $2h_{fr}/3$ 个类使该类值为非实三次根。若它有伙伴，该对贡献 $|1+\mu|^2\ge2-\sqrt3$；若无伙伴，贡献一。其余同轴组的总贡献非负。全部同轴组的相位只用到已固定的奇偶，不依赖本原 $\alpha$ 的选择。

这也说明为什么不能只留一对不同环类列的平均内积：以下要控制的是固定矩阵项误差的平均**模方**。  

## 二、两张二次映射

取一个非裂范数二次式 $Q$，以对称矩阵表示，$\det Q=\delta$，$-\delta$ 非平方。固定射影标架 $g_i$ 后令
$$
             Q_i(X)= Q(g_i^{-1}X)/\det(g_i^{-1}).
$$
各式的行列式均为 $\delta$，各向异，且 $Q_i$ 与 $-Q_i$ 代表同一无向轴。不同无向轴的两对几何根不交，因为每对是同一剩余 Frobenius 的共轭二元集。令 $\mathcal U_i(X)$ 表示该有向轴在 $\upsilon$ 下的单位角。在共同的射影坐标 $X\in\mathbf P^1(\mathbf F_p)$ 上，
$$
  \langle w_i^\alpha,w_j^\alpha\rangle=
  \frac1{p+1}\sum_X\alpha(F_{ij}(X))\,\mathcal U_i(X)\overline{\mathcal U_j(X)},
  \qquad F_{ij}=Q_i/Q_j,                                               \tag{2}
$$
可以把所有的 $\alpha$ 同时取逆。常数为单位根的有向标架改变已吸收入 $c_i$；归一式的行列式因子须在 $\alpha$ 内保留。若 $\upsilon$ 非平，把 $Q_i$ 在 $\mathbf F_{p^2}$ 写成 $L_i\bar L_i$ 乘常数；$\mathcal U_i$ 是范数一环面的三次角色沿 $L_i/\bar L_i$ 拉回（差常数角及统一取逆）。在两根处其几何局部指数为 $+1,-1\bmod3$。这是范数一环面上三乘法 étale 覆盖的本征层，奇偶标记均定义在原有限域上。

对不同轴 $i,j$，$F_{ij}$ 是一张可分二次映射。其两个支值是
$$
      \det(Q_i-tQ_j)=\delta(t^2-A_{ij}t+1)=0,\qquad
      A_{ij}=\operatorname{tr}(Q_j^{-1}Q_i).
$$
判据是纤维二次式有一个重根。零、无穷均非分支。两个支值互异：二次可分驯映射总有两个不同支值，亦可由下节无直线性质排 $Q_i-Q_j$ 或 $Q_i+Q_j$ 的秩一切向。于是有两张这样的映射 $F_{ij},F_{lm}$ 时，闭曲线
$$
       F_{ij}(X)=z F_{lm}(Y),\qquad z\in\mathbf F_p^\times             \tag{3}
$$
除非两组支值完全一致，均几何不可约。因为在代数闭包上两个不同的二次函数域扩张线性无交，而完全相同者必有相同分歧集。共有一个支值也允许在不可约情形中。不可约曲线双次数 $(2,2)$，算术亏格一，正规化亏格至多一；正规化、删去取重与零极点均只改 $O(1)$ 项。两组支值完全一致必要 $z^2=1$（两根乘积各是一）及 $A_{ij}^2=A_{lm}^2$。这些例外纤维的点数至多 $O(p)$。

对其余纤维，若 $\upsilon=1$，加权点数就是 $p+O(\sqrt p)$。若 $\upsilon\ne1$，(2) 与另一项的共轭的乘积在 (3) 上的加权点数是 $O(\sqrt p)$。具体地在 $F_{ij}=F_{lm}=0$ 的四个几何点中，取 $i$ 的正根及 $l$ 的负根。零值在两张映射上均不分歧，故该点光滑、两边的相应一次因子均为一阶。积层 $\mathcal U_i\overline{\mathcal U_j}\overline{\mathcal U_l}\mathcal U_m$ 的局部指数为 $1-(-1)=2\bmod3$。所以它几何非平，即使两对轴跨变量出现重复也如此。其几何亏格、穿孔数和 tame 导子均有绝对界，曲线迹公式给上述一致误差。共同变为相反的角色不改结论。[Deligne, La conjecture de Weil II, Théorème 3.3.1](https://www.numdam.org/item/PMIHES_1980__52__137_0/)

记均值核 $C_D(z)=\varphi(D)^{-1}\sum_{\operatorname{ord}\alpha=D}\alpha(z)$。有 $\sum_z C_D(z)=0,\ |C_D(z)|\le1$，并且 $\sum_z|C_D(z)|=(p-1)2^{\omega(D)}/D=p^{o(1)}$。将一项 (2) 与另一项共轭相乘并先平均 $\alpha$，所留条件正是 (3)。$\upsilon=1$ 时先对每个 $z$ 都减主项 $p$，不改变加权均值；异常纤维按 $O(p)$ 控制。于是任两个异轴交项的此积平均，其模至多
$$
     p^{-3/2+o(1)}+\frac Cp\mathbf1_{A_{ij}^2=A_{lm}^2}.             \tag{4}
$$

## 三、相等支值的重数和一个固定型

行列式的极化是三维对称矩阵空间上的非退化双线性型。对于固定中心 $Q_i$，$Q_j\mapsto A_{ij}$ 在 $\det Q_j=\delta$ 的集合上恰是该双线性型除以固定 $\delta$。归一非裂二次式的仿射二次曲面 $\det Q_j=\delta$ **不含 $\mathbf F_p$ 直线**。否则设其为 $Q+tB$，则 $B$ 非零秩一，写 $B=a vv^{\rm t}$；一次项为 $\delta a v^{\rm t}Q^{-1}v$，不能为零，因为 $Q^{-1}$ 亦各向异。

在两列涉及的至多 $2n$ 条轴上，令 $m_d$ 数有序异轴对满足 $A_{ij}^2=d$ 的项数，保留有界重数。对一个点 $Q_j$ 和两个不同无向中心 $Q_i,Q_k$，两项内积平方都等于 $d$ 时，在代数闭包上各选一个平方根号后是两个独立的仿射平面方程。若有 $\mathbf F_p$ 点，取的两值均在 $\mathbf F_p$；两平面的交线是 $\mathbf F_p$ 直线，至多给两个二次曲面点。共有至多八种点，计符号重数亦只改常数。按不同无向中心去重再恢复有界标记，用 Cauchy 及这条有界二重相交数得 $m_d^2\ll n(n^2+m_d)$，故
$$
           \max_d m_d\ll n^{3/2},\qquad
           \sum_d m_d^2\ll n^{7/2}.                                  \tag{5}
$$
最后一式用 $\sum_d m_d\ll n^2$。它计算的是四元组，不能仅以一对独立轴的 square-root 界替代。

令 $G^\alpha$ 是同一组 $k$ 列 $W_r^\alpha$ 的 Gram 矩阵。将第一节同轴项移出，对其余项的模方按 (4) 展开。四个环类相位的模为一，(5) 给
$$
 \mathbb E_{\operatorname{ord}\alpha=D}
       |G^\alpha_{rs}-\mathbf1_{r=s}c_r|^2
       \ll n^2p^{-3/2+o(1)}+n^{3/2}/p.                               \tag{6}
$$
此处分母为 $h_{fr}h_{fs}\asymp n^2$，来自四个列的归一。因 $f\le p^{2/3-\epsilon}$，有 $n\le p^{2/3-7\epsilon/8+o(1)}$ 和 $k\le p^{\epsilon/8}$。将 (6) 对 $k^2$ 项求和得 $o(1)$，故有**一个**准确阶 $D$ 的 $\alpha$ 使整个 Gram 矩阵与对角阵的 Frobenius 范数差为 $o(1)$。其最小特征值至少 $c_*/2$。在这个同一 $\alpha$ 中，$T_r w_f^\alpha$ 的 $k$ 列线性独立；每个远 Hecke 算子在每个特征系统的全部份数上只作同一标量，所以同一真实周期至少支撑 $k$ 个不同权二系统。由 R2064 已核的 Waldspurger 与 Nekovář A′，其 $H/M$ 两种非平相对有理表示部分秩零。这里 $H$ 为原 $\theta$ 切出的 $S_3$ 域。

## 四、同一原复尖的本原 Galois 轨

R2064 在尖上统一选择真正的三处首频与本原加性标记，故第一个系数只差 $p^{O(1)}$ 规范及单位相位即
$$
       S_\alpha=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d)\,
           \kappa([x+\tau])e_p(t x),\quad
       \tau^2=d\ {\rm nonsquare},\quad t\in\mathbf F_p^\times .
$$
裸支用 $\kappa=1$，相对支 $\kappa$ 为三阶。对 $u\mid D$ 用全部 $\alpha^u=1$ 的正交性。模方的两变量满足 $x^2-d=z(y^2-d)$，$z\in (\mathbf F_p^\times)^u$。对于 $z\ne1$ 是光滑圆锥。函数 $t(x-y)$ 在无穷几何点有简单极点：其两个渐近方向 $x/y=\pm\sqrt z$ 皆不同于 1。因此 Artin–Schreier 层几何非平，乘有界 tame 的两个 $\kappa$ 层也保持非平，复合迹和 $O(\sqrt p)$ 一致。$z=1$ 的 $x=y$ 给 $p$，另一条 $x=-y$ 有非零线性加性项 $2tx$，故仍为 $O(\sqrt p)$；交点只计一次。由此
$$
 \sum_{\alpha^u=1}|S_\alpha|^2
      =up+O(p^{3/2}),\qquad
 \sum_{\operatorname{ord}\alpha=D}|S_\alpha|^2
      =\varphi(D)p+O(\tau(D)p^{3/2}).
$$
因 $D\asymp p$，上述准确 Galois 轨上存在真正同一尖的 $|S_\alpha|\gg\sqrt p$，没有改变实际的 $t$。这是 [R1947 §一](../results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 的带三次物理角版本。

第三节的 $k$ 个秩零系统按其全部有理 Hecke 包取闭包。其局部 $\alpha$ 类型的共轭给全部准确阶 $D$ 的 $\alpha'$（对逆取同一主系列）。每个这样的母型上仍有至少 $k$ 个不同好系统：对同一系数自同构的作用在系统上为双射，且相对秩零是原 $A_g(H)$ 的有理性质。没有让中心值本身受未经证明的超越 Galois 作用。故可在第四节选出的同一物理首槽型上使用 [R2064 §§二、三](2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md) 的整对应结论：每型 $m\ll p$，存在非零 $T$ 只支撑于好包，其 $\log(2+\|T\|)\ll(p/k)\log p$；在每个所需角上 $6T(1-u^j)[x-c]=0$。若 $L=\log^+|J|$ 超过 $C p(1+p/k)\log p$，$\exp(-L/(3p))$ 给一个太小的真周期而迫积分为零，同时上述非零首项在同一尖主导尾级数。故 $L\ll p(1+p/k)\log p$，代入 $k\gg_\epsilon p^{\epsilon/8}/\log p$ 即 (1)。这个复估计不使用任何分母假设。

若已整，$h(J)=L$。原 $K$ 类数一时，R2061 的有界次线性 CM 比较及真混合周期给 $h(J)\gg p^2$，与 (1) 矛盾。若 R2057 确切阶的有限处筛先给整性，结论相同；该筛满足条件的原素数集为密度一。对任意分母和 $K=M$，甚至在该素数集外，(1) 的 $L=o(p^2)$ 和同一原二维混合式 $p\sqrt{1+L}\ll 1+h(J)+\log p$ 已给 $L\ll(\log b+\log p+1)^2/p^2$，$b=\operatorname{den}J$。再用 R2063 的三维式 $h(J)\gg p^{4/3}$，得到 $\log b\gg p^{4/3}$、$h(J)\sim\log b$：若 $\log b\not=o(p^2)$ 的子列则 $L=o(\log b)$ 已直接成立，余下子列用二次界吸收。对于 $f<p$，每个分母素 $q>p+1$ 不分歧于真实角色，所以 $3p\mid v_qb$（Tate 惯性在原旋转上平凡）。这仍允许单个大原 $p$ 的巨大非整分母。
