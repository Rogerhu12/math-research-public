# R2070：原三次导子的近线性窗口、全有理高度与变化域阈值

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

## 0. 最终定理与适用的原对象

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Q$，$p>37$ 是同一原曲线的非裂 Cartan 正规化子异常素数，$K$ 为其真实二次商域，$M=\mathbf Q(\sqrt{-3})$。以下任选一类实际非平三次角色 $\theta$：

- **裸角：** $\theta$ 切出 $M(\sqrt[3]J)/M$，$J$ 不是有理立方；此处允许任意变化的原 $K$ 和两种 $p\bmod3$。
- **相对角：** 原 $K=M$，$\theta$ 是真实原旋转三角与裸三角在一个固定比较取向的非平商；两种取向分别使用自己的原角色，不能自由替换导子。

要求 $\theta_3=1$，以 $f$ 记其真实去 $3p$ 环类导子；$p$ 处实际单位角色可非平，按正文保留。对每个固定 $0<\epsilon<1$，若 $f\le p^{1-\epsilon}$，则**全部原素数、全部有理分母**满足
\[
             h(J)\ll_\epsilon p^{2-\epsilon/4}(\log p)^2.       \tag{A}
\]
这里 $h(J)=\log\operatorname{den}(J)+\log^+|J|$ 为绝对对数高度，并非仅在选定复嵌入的大小。

在同一窗口内，充分大的原 $p$ 只有真实首层，且同一 $E$ 没有另一枚 $\ell\ge p$ 的大异常素数；这使用 (A) 和 R1838 的同一原曲线两层周期界，两个二次商合成次数至多四，允许二次商不同。

对于**已经为整数**的 $J$，更精细的复高度估计给
\[
          |\operatorname{disc}K|^{3/4}f\ge p^{1-o(1)}.          \tag{B}
\]
明确地，对每个 $\delta>0$，有常数使全部此类整数点在大 $p$ 时满足左边 $\gg_\delta p^{1-\delta}$。因此固定任一原 $K$ 后，(A) 的导子窗口内没有充分大的原整数异常点。对九个类数一域可取共同的绝对阈值。若 R2057 的确切阶有限处整性条件已成立，也可据此排除原有理点；该条件在密度一素数上覆盖本窗口，但本结果没有把它当成所有素数均成立。

对尚未由整性消去的原 $K=M$ 非整数点，令 $b=\operatorname{den}J$，则
\[
                \log b\gg p^{4/3},\qquad h(J)\sim\log b.       \tag{C}
\]
每个 $q\mid b$ 还满足 $q>p+1$、$3p\mid v_qb$。式 (A)、(C) 仍可同时成立，故没有排掉这一孤立大分母首层。

## 证明的组织与审核

以下完整保留从同一实际环面向量出发的证明。第1–4节建立二阶矩、同一准确阶 Hecke 型的多份秩零系统和同一物理尖的首槽；第5节支付 $p$ 在 $M$ 分裂；第6节支付所有原分母与全共轭范数。第7节使用真实四元数整格的表示数，第8节以有限群 Plancherel 取代逐项平方根误差，得最终近线性窗口。前面的三分之二、四分之三窗口是证明中的中间估计，不是最终定理的限制。

最关键的新估计为同一 $r,s$ 列的
\[
 \mathbb E_{\operatorname{ord}\alpha=D}
 |G^\alpha_{rs}-c_r\mathbf1_{r=s}|^2
       \ll p^{o(1)}\left(p^{-1}+f^2R^2p^{-2}\right).             \tag{P}
\]
实际 $\theta$ 的全部环类相位放在一个与 $\alpha$ 无关的群代数元中。每个异轴双陪集有 $\gg p^2$ 个元素，整迹表示数为 $p^{o(1)}(T+T^2/p)$，群正则表示的 Plancherel 恒等式和准确阶型的数目依次支付 (P)。不把不同型各自的非零系统拼成单个型的秩。

有限处的 Gram 伴随矩阵构造给整系数组合，主系数为型域中的 $\Delta_j$，不是一个未控制分母的 Hecke 幂等元。对每个原分母素先在真实有限标架中选择首频，再按所有型及不同首频嵌入取范数。物理和 $S$ 的全部嵌入只使用一次；$\Delta_j$ 的范数在不含 $\zeta_p$ 的实型域中计算，不重复乘 $p-1$。这给
\[
 \log b\ll p^2\log p/k+pR\log p,
 \qquad \log^+|J|\ll p(1+p/k)\log p .
\]
取 $R=p^{\epsilon/4}$、$k\gg R/\log p$ 即 (A)。取较大的 $R=p^{-\eta}(p/f)^{2/3}$ 并只要求 Gram 核为 $o(k)$，则
$\log^+|J|\ll_\eta p^{4/3+\eta}f^{2/3}\log^2p$；与 R2065 的变化原域整数下界给 (B)。

完整冻结源为 e1c4827e85ed31248dabfc07cb3fade0b6f62b99，blob b19f2516bbe08699c1c07d86c54511d196f4778f，[原稿](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md)。root 全文逐节核过；global、kummer 独立核第7–8节。root 直接核 ELMV 刊本 Proposition 3.4（纸页270）及作者版同一命题：允许任意非退化整二元式，以 $\gcd(a,b,c)$ 的最大公共平方因子的平方根为损失，不需本原或基本判别式。引用原文的该界及其应用完整写在第7节。本条没有更改总课题的完成状态。

---

## 证明正文的初始窗口

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原非裂 Cartan 正规化子异常素数，$J=j(E)$，$M=\mathbf Q(\sqrt{-3})$，**假设 $p$ 在 $M$ 惰**。取 R2057、R2064 两类原角色之一：裸情形 $\theta$ 是 $M(\sqrt[3]J)/M$ 的非平三次角色；相对情形原二次商 $K=M$，$\theta$ 是原旋转三角和裸三角在任一固定比较取向的非平商。设 $\theta_3=1$，令 $f$ 为 $\theta$ 的去 $3p$ 环类导子。保留实际 $p$ 端的单位角色 $\upsilon=\theta_p|_{\mathcal O_{M,p}^\times}$，允许它非平。  

**定理。** 对每个固定的 $0<\epsilon<2/3$，若 $f\le p^{2/3-\epsilon}$，则
$$
                  \log^+|J|\ll_\epsilon p^{2-\epsilon/8}(\log p)^2.       \tag{1}
$$
对已整 $J$，当原 $K$ 类数一时排除所有充分大 $p$，相对情形当然包括在内。在 R2057 确切阶筛的密度一素数集上，任意分母同样排除这些类数一原点，因为该筛在本窗口先给 $J$ 整。对任意原 $K$ 的裸角，(1) 本身仍成立。文末另给不靠整性的分母下界。此处不把不同 $\alpha$ 各自支撑的系统合成一个型的秩。

## 一、同一原环面积分的 Hecke 列

沿[两种比较与短整对应证明](../notes/2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md)，在判别式三的定四元数代数、类数一极大阶上取三处 $C_4$ 的忠实角。相对取奇主系列 $\alpha$，裸取偶主系列。具体在 $\mathbf F_p^\times$ 上平均的准确阶分别取 $D=p-1$、$D=(p-1)/2$。充分大时不含原型必须删去的低阶角。设 $R=p^{\epsilon/8}$，取 $R/2<r<R$ 内与 $6pf$ 互素、在 $M$ 惰的素数，个数 $k\gg_\epsilon R/\log p$。写 $h_u=|\operatorname {Pic}(\mathcal O_u)|$。局部惰素所有 $r+1$ 边是一个环面轨，故 $T_r w_f^\alpha$ 是同一 $\theta$ 的放大测试向量 $w_{fr}^\alpha$ 的非零倍数。将它按全部环类及极大阶左单位写为列和，省略整列共同非零 Haar 因子，每个 $r$ 有 $6h_{fr}$ 项，系数 $c_i$ 为与 $\alpha$ 无关的单位根。各项是长为一的有向环面权向量 $w_i^\alpha$。所有 $h_{fr}\asymp h_f R$，令 $n=6\max_r h_{fr}$，则 $n\ll_\epsilon fR\log\log(3pf)$。下文每次比较两列最多用 $2n$ 项。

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
因 $D\asymp p$，上述准确 Galois 轨上存在真正同一尖的 $|S_\alpha|\gg\sqrt p$，没有改变实际的 $t$。这是 [R1947 §一](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 的带三次物理角版本。

第三节的 $k$ 个秩零系统按其全部有理 Hecke 包取闭包。其局部 $\alpha$ 类型的共轭给全部准确阶 $D$ 的 $\alpha'$（对逆取同一主系列）。每个这样的母型上仍有至少 $k$ 个不同好系统：对同一系数自同构的作用在系统上为双射，且相对秩零是原 $A_g(H)$ 的有理性质。没有让中心值本身受未经证明的超越 Galois 作用。故可在第四节选出的同一物理首槽型上使用 [R2064 §§二、三](../notes/2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md) 的整对应结论：每型 $m\ll p$，存在非零 $T$ 只支撑于好包，其 $\log(2+\|T\|)\ll(p/k)\log p$；在每个所需角上 $6T(1-u^j)[x-c]=0$。若 $L=\log^+|J|$ 超过 $C p(1+p/k)\log p$，$\exp(-L/(3p))$ 给一个太小的真周期而迫积分为零，同时上述非零首项在同一尖主导尾级数。故 $L\ll p(1+p/k)\log p$，代入 $k\gg_\epsilon p^{\epsilon/8}/\log p$ 即 (1)。这个复估计不使用任何分母假设。

若已整，$h(J)=L$。原 $K$ 类数一时，R2061 的有界次线性 CM 比较及真混合周期给 $h(J)\gg p^2$，与 (1) 矛盾。若 R2057 确切阶的有限处筛先给整性，结论相同；该筛满足条件的原素数集为密度一。对任意分母和 $K=M$，甚至在该素数集外，(1) 的 $L=o(p^2)$ 和同一原二维混合式 $p\sqrt{1+L}\ll 1+h(J)+\log p$ 已给 $L\ll(\log b+\log p+1)^2/p^2$，$b=\operatorname{den}J$。再用 R2063 的三维式 $h(J)\gg p^{4/3}$，得到 $\log b\gg p^{4/3}$、$h(J)\sim\log b$：若 $\log b\not=o(p^2)$ 的子列则 $L=o(\log b)$ 已直接成立，余下子列用二次界吸收。对于 $f<p$，每个分母素 $q>p+1$ 不分歧于真实角色，所以 $3p\mid v_qb$（Tate 惯性在原旋转上平凡）。这仍允许单个大原 $p$ 的巨大非整分母。

## 五、裸三分拆在 $p$ 分裂于 $M$ 时的补充

裸角的结论 (1)、已整的类数一排除及密度一全分母排除，**同样适用于 $p\equiv1\bmod3$**，故定理的裸情形最终没有 $p\bmod3$ 的限制。相对情形按原假设 $K=M$ 自然是惰素。保留上面的非裂证明，以下给出所需的替换。

R294 的实际原惯性结论 (294.8) 给 $v_pJ>0\Longrightarrow p\equiv2\bmod3$，且原 $p$ 不是极点。故 $p$ 裂于 $M$ 时 $J$ 为 $p$ 进单位，Kummer 扩张在 $p$ 未歧，测试环面单位角 $\upsilon=1$。未歧 Frobenius 可取非平三次值，它仍在原环类权 $\theta(b)$ 中；这里仅去掉有限单位角。R2057 裸分拆的实际分裂环面测试向量取开轨（长度 $p-1$），两个固定根处坐标为零；大准确阶 $\alpha$ 不会与固定根的环面角相合。反向支的 $\alpha(-1)$ 及第一节的同轴权均保持。若原 $\theta$ 在 $p$ 未歧，它仍是 $\operatorname{Pic}(\mathcal O_f)$ 的三次角色；若 $f=1$，$M$ 类数一使这种非平角色不存在。上面 $12f^2R^4<p^2$ 的双轴比较不依赖 $p$ 局部裂性。

现在 $\det Q_i=\delta$ 为同一固定值而 $-\delta$ 是平方。不同轴若共一个射影根，约分后的 $Q_i/Q_j$ 为**一次**映射。每个含一次映射的 (3) 都是几何不可约的有理曲线，点数 $p+O(1)$。原测试排去的射影端点在固定纤维只影响绝对有界多个点。因为 $\upsilon=1$，主项按 $\sum C_D=0$ 消去；这些对没有 (4) 的第二项。对两张二次映射，支值、正规化及无权点数论证照旧。它们一律满足 $d=A_{ij}^2\ne4$。确实，若迹为 $\pm2$ 且轴不同，令 $A=Q_j$，以 $Q_i$ 或 $-Q_i$ 选取符号使 $B= \pm Q_i-A$ 为秩一对称矩阵。$\det(A+tB)$ 为常数，由 $B=a vv^{\rm t}$ 得 $v^{\rm t}A^{-1}v=0$。令 $v^\perp=(-v_2,v_1)^{\rm t}$，即 $A(v^\perp)=0$ 且 $B(v^\perp)=0$，故 $Q_i,Q_j$ 有公共根，比值实际为一次。反之同根时选基使二者右下项为零，相等行列式使非对角元相等或互负，直接给迹平方为四。

第三节的射影有界相交数只需要用于 $d\ne4$。若两个不同无向中心 $A,C$ 的两独立平面截交线完全在 $\det Q=\delta$ 上，写此线为 $Q_0+tB$，则 $B=a vv^{\rm t}$，$v^{\rm t}Q_0^{-1}v=0$。因 $\operatorname{tr}(A^{-1}(Q_0+tB))$ 与 $\operatorname{tr}(C^{-1}(Q_0+tB))$ 在直线上恒定，又有 $v^{\rm t}A^{-1}v=v^{\rm t}C^{-1}v=0$。所以 $v^\perp$ 是每个 $Q$ 和中心 $A,C$ 的公共根，其内积平方为四，矛盾。由此 $d\ne4$ 的共同截点数仍至多八个，(4) 仅对这部分须取第二项，(5)、(6) 的预算不变。

复尖首槽使用的是原几何层 $X_{\rm ns}^+(p)$ 的**非裂** Cartan，和本节测环面 $M_p^\times$ 的裂性是两个不同的数据；裸物理角一直为 $\kappa=1$。R2057 裸情形已支付 $p$ 裂且母 $g$ 可能 CM 于 $M$ 的情形：其基变与 $\theta$ 的两个权二 CM 因子同时非零，以原 Nekovář 定理 B(a) 得 $\theta,\theta^{-1}$ 两相对部分秩零。因而第四节的整对应及物理首槽给同一个 (1)。对类数非一的 $K$，原高度上界仍成立，绝对排除需另付下界。

## 六、有限处以相对迹 Gram 行列式计全部共轭

在同样 $f\le p^{2/3-\epsilon}$ 的范围，(1) 还能改成**对任意原有理 $J$ 的绝对对数高度**
$$
                 h(J)\ll_\epsilon p^{2-\epsilon/8}(\log p)^2 .        \tag{7}
$$
不要求 $p$ 在 R2057 的密度一集中。该集合仍用于无条件先给整性后排除大 $p$ 的命题。现证明 (7) 的分母部分。

固定上节的准确阶轨，取一代表 $\alpha$，$F=\mathbf Q(\alpha+\alpha^{-1})$ 表示该有限主系列的实型域，即 $\mathbf Q(\zeta_D+\zeta_D^{-1})$。以 $\mathcal G_\alpha$ 表示该型中由第一至三节 $k$ 个秩零系统的有理系数闭包所给的全部好系统；可取更大的全好集。各 $g$ 是其平凡中央特征的规范新形式，在每个复嵌入的系数为实代数整数，$\#\mathcal G_\alpha\ll p$。固定 $F$ 的 Galois 作用保留这组系统。对另一型嵌入使用其整组共轭；真实相对有理秩零在同一简单包上保持。取 $n\le R$ 中 $n\equiv2\bmod3$ 的行 $v_n=(a_n(g))_{g\in\mathcal G_\alpha}$。第三节的 $k$ 个 $T_r w_f^\alpha$ 独立给这些行的秩至少 $k$，因为 $r\equiv2\bmod3$，且 $T_r$ 在每个系统的全部份数上只作标量。依自然顺序取头 $k$ 个新增独立行，指标记为 $n_1<\cdots<n_k$。换一个型域嵌入使所有非零子式同时被共轭，故指标可以对整个准确阶轨固定。

以通常实内积写
$$
        \Delta_j=\det\big(\langle v_{n_u},v_{n_v}\rangle\big)_
                          {1\le u,v\le j}\in\mathcal O_F,\qquad \Delta_0=1 .
$$
每个条目是完整 $\mathcal G_\alpha$ 上的迹，故确在所述域且整。每个 $\Delta_j$ 非零，全部复共轭由 Deligne 及 Hadamard 界至多 $\exp(CR\log p)$。用前 $j-1$ 行的 Gram 阵伴随矩阵，作出向量
$$
    d_j=\Delta_{j-1}v_{n_j}-
         \sum_{u,v<j}\langle v_{n_j},v_{n_u}\rangle
        \operatorname {adj}(G_{j-1})_{uv}v_{n_v}.
$$
$j=1$ 取第一项。于是 $\langle d_j,v_n\rangle=0$ 对所有可见的 $n<n_j$ 成立，且 $\langle d_j,v_{n_j}\rangle=\Delta_j$。这些线性组合的系数逐个是代数整数，规范级数 $\sum_g d_{j,g} g$ 的所有系数均整。构造没有取 Hecke 幂等元的分母，也不需界定各 $g$ 的系数域合成的次数。

取任一分母素 $q$。由原 Tate 条件 $q>p+1$，且 $3p\mid v_q b$ 如第四节所述。统一用真尖参数 $t_q$，$s_q=v_q(t_q)=v_q(b)/(3p)\ge1$。在该极点和该 $\alpha$ 型上取三频使 $n\equiv2\bmod3$ 可见。所有其它三频系数或被投出或本为零。原源上的纯角微分从 $g(z/(3p))$ 的满标标准向量经有限群代数得到；投影用 $1-u,1-u^2$ 的有界组合。需说明其对 $\sum d_{j,g}g$ 的整性及真 $p$ 首槽。有限 $p$ 主系列的分裂环面标准线在开轨坐标为 $\alpha(x)^{\pm1}$，两端为零。在每个非平幺幂频率 $n$ 上，其系数等于一枚根单位乘同一个经典 Gauss 和；该和与其复共轭的积是 $p$。移到真实原非裂 Cartan 的 $\kappa$ 权线后，相应系数即第四节的 $S_\alpha(n)$。因而两物理向量的同一频率之比只将 $S_\alpha(n)$ 乘一个 $q$ 单位，此比对该型的所有 $g$ 共用。这里 $1\le n\le R<p$；三处的比较也只乘固定 $q$ 单位。在其它频率上所需的是整性：标准满标平移保持所有好 $q$ 处整性（全标记固定配对分量的几何特纤维不可约并用尖展开原则）。Schur 群代数可用参考向量的矩阵系数，并仅除以局部有限群阶及参考向量的平方范数 $p-1$ 和固定三型常数。有效投影的目标坐标为单位根。故转换后整个微分在 $q$ 整。这是 [原单 Steinberg 稿 §§三、四](../notes/2026-12-07-multiple-frequencies-of-the-single-steinberg-type-in-the-wild-cubic-relative-window.md) 的同一全标记论证；本处参考 Gauss 和与秩一向量来自实际主系列。

所有这些 $g$ 的局部纯角积分皆为零：$x$ 与 $ux$ 的差在好商上为挠，消去几何尖的常数项后对该差取阿贝尔对数，如 R2064 §二。上述积分的第一项位于 $n_j$，系数为 $\Delta_j S_\alpha(n_j)$ 乘 $q$ 单位（若后者局部为零仍视作代数整数）。对任意 $l>n_j$，整系数项除以 $l$ 只损失 $v_q(l)$；因 $s_q\ge1,\ q>p+1>n_j+1$，有 $(l-n_j)s_q-v_q(l)\ge s_q$。而 $n_j$ 是 $q$ 单位。于是
$$
     s_q\le v_q\big(\Delta_j\big)+v_q\big(S_\alpha(n_j)\big).          \tag{8}
$$
本式也适用于所有准确阶 $\alpha'$ 的共轭轨；所取 $d_j$ 对应其自己的整组系数共轭。

固定一个非平方 $d_*$、其平方根 $\tau$、三次角 $\kappa$ 和 $p$ 次本原根 $\zeta$，令
$$
      S=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_*)\,
                        \kappa([x+\tau])\,\zeta^x
          \in\mathbf Z[\zeta_{3D},\zeta_p].
$$
此整数非零，因为 $\Phi_p$ 在 $\mathbf Q(\zeta_{3D})$ 上不可约，而系数不恒定。若 $\kappa=1$，$x^2-d_*$ 的值至少 $(p+1)/2$ 个，准确阶 $\alpha$ 的核至多二个元素；若 $\kappa\ne1$，比较 $x$ 和 $-x$，其三次角互逆，且必有非平角（射影坐标遍历非裂环面）。各共轭模至多 $p$。对每个 $q$，在原 Cartan 有限标架中将二次式平移至零中心，再调整 $x\mapsto l_q x$ 使其非平方常数为 $d_*$ 的同一平方类。所有频率统一乘某个 $a_q\in\mathbf F_p^\times$，平移与归一只乘单位根，三次角取逆时可统一选定 $\zeta_3$ 嵌入或改 $x\mapsto-x$。这些都是**有限局部标架**与代数整数的嵌入；整个论证不对 Tate 参数作非连续自同构。

固定该 $q$ 与选定的三次角，取至少 $\varphi(D)/2$ 个不同的 $\zeta_D$ 嵌入，同时令 $\zeta_p\mapsto\zeta_p^{a_q n_j}$。$p\nmid3D$，故与 $\zeta_p$ 的选择线性无交；若 $3\mid D$，固定 $\zeta_3$ 至多损失因子二。$n_j$ 两两不同且小于 $p$。这些 $(\alpha',j)$ 给 $S$ 两两不同的嵌入标签；其值即 (8) 的 $S_{\alpha'}(n_j)$ 乘单位根。对于固定 $j$，在这些 $\alpha'$ 中只看 $F$，单个 $F$ 嵌入至多重现常数次（$\alpha,\alpha^{-1}$ 代表同一实型）。$q$ 在各圆分域未歧；按全部嵌入求和时，同一素理想的重复正是剩余度。于是 (8) 经取对数、对所有 $q,j,\alpha'$ 求和后给
$$
 \frac{\varphi(D)}2\, k\sum_{q\mid b}s_q\log q
 \le \log |N_{\mathbf Q(\zeta_{3D},\zeta_p)/\mathbf Q} S|
       + 2\sum_{j=1}^k \log|N_{F/\mathbf Q}\Delta_j|
 \ll p\varphi(D)\log p+k\varphi(D)R\log p .
$$
特别是 $\Delta_j$ 按其**不含 $\zeta_p$ 的域**计范数，而非在复合域重复 $p-1$ 次。由此
$$
     \log b\ll p^2\log p/k+pR\log p\ll_\epsilon
                    p^{2-\epsilon/8}(\log p)^2 .
$$
配第四节的 (1) 即得 (7)。R1838 还给该原 $p$ 的最高实际正规化子深度为一，同一原曲线没有第二枚 $\ell\ge p$ 的此类异常素数（只取这两层，商域合成次数至多四）。这是全 $p$、全分母的深度结论；单枚充分大的异常素数仍需前述整性或其它原输入才能排除。

最后，若只求 $h(J)\ll p^2\log(2p)$，则对任意原分母和所有 $p$ 还可放宽到
$$
       12 f^2<p^2,\qquad 300 h_f\,2^{\omega(D)}<D,                    \tag{9}
$$
特别涵盖每个固定 $\eta>0$ 的 $f\le p^{1-\eta}$。此时直接用[准确阶均值的环面部分](../notes/2026-12-07-exact-character-order-trace-and-the-nearly-linear-original-cubic-conductor-window.md)得到某个 $\alpha$ 的一个实际好系统；它的非零性只需 (9)，该文另一个稀疏平移不等式仅用于从同一极点推出整性。仍取完整有理系数包，故每个准确阶型至少一个好系统。有限处选择物理三角使频率 $1$ 可见，用 $a_1(g)=1$，无须行列式；(8) 的全共轭求和给 $\log b\ll p^2\log p$。复处用第四节的本原轨首项以及 $k=1$ 的短整对应，得 $L\ll p^2\log p$。本处没有声称这个较宽范围的非整点已被排除。


## 七、保留真实四元数整轴后的四分之三窗口

以下补强第三节的重数估计。裸角允许所有原 $K$ 及两种 $p\bmod 3$，相对角仍取 $K=M$；两者都要求真实 $\theta_3=1$，其余假设同前。对任何固定 $\epsilon>0$，$f\le p^{3/4-\epsilon}$ 时，所有原分母均满足
$$
 h(J)\ll_\epsilon p^{2-\epsilon/4}(\log p)^2.                         \tag{10}
$$
对于已整 $J$，保留原 $K$ 的判别式还能得到
$$
               |\Delta_K|\, f\ \ge p^{3/4-o(1)}.                       \tag{11}
$$
这使每个固定 $K$ 的整点在上述导子窗口内只剩有界的 $p$。若 R2057 的准确阶整性条件已经成立，则任意分母亦可用此排除。式 (10) 本身不要求预先给出整性。

**迹的整提升。** 固定判别式三的定四元数代数 $B$、类数一极大阶 $\mathcal O$ 及正定整三元格 $(\mathcal O^0,\operatorname{Nrd})$，其中 $\mathcal O^0=\ker\operatorname{Trd}|_{\mathcal O}$。第一节每个被 $\mathcal O^\times$ 左平移的有向标记，都是整环类轨上一个最优嵌入 $\iota_i:\mathcal O_{fr}\to\mathcal O$。因此
$$
 X_i=fr\,\iota_i(\sqrt{-3})\in\mathcal O^0,\qquad
 \operatorname{Nrd}(X_i)=3f^2r^2
$$
（$\iota_i$ 在分式域上延拓）。同一个有向 $X_i$ 的原项重数有绝对上界，正是第一节已计的单位稳子和标记数。两列的下标 $r,s$ 固定。用模 $p$ 的同一代数基 $(1,\sqrt{-3})$，把测环面写成范数型 $Q=\operatorname{diag}(1,3)$。令 $J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$；则 $J_0Q$ 是乘 $\sqrt{-3}$ 的矩阵。第二节包含行列式的归一化给出 $J_0Q_i=g_i(J_0Q)g_i^{-1}$。所以
$$
 A_{ij}=\operatorname{tr}(Q_j^{-1}Q_i)
       \equiv\frac{\operatorname{Trd}(\bar X_jX_i)}{3f^2rs}\pmod p.     \tag{12}
$$
任一有向代表的换号只改变迹的正负。即使 $p$ 在 $M$ 分裂，$\mathcal O_M\otimes\mathbf Z_p$ 仍有上述秩二的正则表示；式 (12) 直接保留在第五节的二次映射之间。

**每个整迹的表示数。** 写 $a=3f^2r^2,\ c=3f^2s^2,\ T=f^2rs$。有序对 $(X_i,X_j)$ 对应固定正定三元格对
$$
                  ax^2+txy+cy^2,\qquad t=\operatorname{Trd}(\bar X_jX_i)
$$
的一种整表示。正定柯西给 $|t|\le 2\sqrt{ac}=6T$。若二元式退化，两整轴在特征零共线，也必在模 $p$ 同轴；这种项在第一节已完全列入对角主项。因此对第二、五节所需的每个异轴对，二元式非退化。Einsiedler、Lindenstrauss、Michel、Venkatesh 的命题 3.4 对任一非退化整二元式及固定非退化整三元式成立，不要求系数本原或判别式基本。它计算模 $\operatorname{SO}(\mathcal O^0,\operatorname{Nrd})(\mathbf Z)$ 的嵌入。此群因格正定而阶数固定，故有序带标记项数亦至多为
$$
       O_\nu\!\left((fR)^\nu
         \max\{v\ge1:v^2\mid\gcd(a,t,c)\}\right).
$$
这里的 $\nu>0$ 任意。命题及其附录证明见 [ELMV，Proposition 3.4，纸页270；Appendix A，纸页292–305](https://ems.press/content/serial-article-files/44237?nt=1#page=22)。

**余类合并。** 令 $g^2$ 为 $\gcd(a,c)$ 的最大平方因子。固定模 $p$ 的迹 $v$，以 $M_v$ 计相应的有序异轴对；另以 $N_{u,v}$ 计 $|t|\le6T$ 中的整数满足 $t\equiv v\bmod p$、$u^2\mid t$。前面的表示界给
$$
              M_v\ll p^{o(1)}\sum_{u\mid g}uN_{u,v}.
$$
因 $p\nmid g$，有 $\max_v N_{u,v}\ll1+T/(pu^2)$，而 $\sum_vN_{u,v}\ll1+T/u^2$。再以除数个数界对 $u$ 作柯西，利用 $g^2\le\sqrt{ac}=3T$，
$$
 \sum_v M_v^2
 \ll p^{o(1)}\sum_{u\mid g}u^2(1+T/(pu^2))(1+T/u^2)
 \ll p^{o(1)}(T+T^2/p).                                               \tag{13}
$$
将迹换成迹平方，每槽至多合并两个余类，只损绝对常数。模方也可能比较 $(r,r),(s,s)$ 等列型；对于单一 $G_{rs}$ 的模方，四元组是同一固定 $(r,s)$ 型的两对。若把两列先合并计，按四种列型分开再用柯西即可。第五节的一次映射没有异常项，计数中可删。

**同一原 Hecke 型的高度。** 环类数公式给 $h_{fr}h_{fs}=T p^{o(1)}$（两边都成立），且每列项数为 $(fR)p^{o(1)}$。用 (13) 代入式 (4)，得到
$$
 \mathbb E_{\mathrm{ord}\,\alpha=D}
 |G_{rs}^{\alpha}-\mathbf1_{r=s}c_r|^2
 \ll p^{o(1)}\big((fR)^2p^{-3/2}+p^{-1}+(fR)^2p^{-2}\big).            \tag{14}
$$
在 $f\le p^{3/4-\epsilon}$ 取 $R=p^{\epsilon/4}$，惰素数目 $k\gg_\epsilon R/\log p$。$12f^2R^4<p^2$，且 $k^2$ 乘 (14) 趋零。于是同一准确阶 $\alpha$ 至少支撑 $k$ 个不同的原秩零谱系统。第四、六节的同一物理尖和全范数论证给 (10)，并保留第六节 $K=M$ 时的真分母下界。

为证明 (11)，固定小 $\eta>0$，可先设 $f\le p^{3/4-4\eta}$，否则结论损 $4\eta$ 已成立。取 $R=p^{3/8-\eta}f^{-1/2}\ge p^\eta$。此时 $R^2(fR)^2p^{-3/2}=p^{-4\eta}$，且 $R^2/p=o(1)$；$12f^2R^4=12p^{3/2-4\eta}<p^2$。按 (14) 及第四、六节得到 $h(J)\ll_\eta p^2R^{-1}(\log p)^2$。对整 $J$，原 $K$ 主类 CM 周期比较给 $p^2\ll (1+h(J))\sqrt{|\Delta_K|}(\log(2|\Delta_K|))^2$。若 $|\Delta_K|>p^2$ 则 (11) 已成立；其余取对数因子为 $p^{o(1)}$，得 $|\Delta_K|\gg_\eta R^2p^{-o(1)}$。代入 $R$ 后 $|\Delta_K|f\gg_\eta p^{3/4-2\eta-o(1)}$，令 $\eta$ 任意即 (11)。这里的有效幂余量排除固定 $K$ 的整点；它没有将所有变化 $K$ 或所有非整点排除。


## 八、有限群 Plancherel 和全部素数的近线性窗口

在第七节的相同原量词下，对每个固定 $\epsilon>0$ 及 $f\le p^{1-\epsilon}$，所有原分母、所有原素数满足
$$
             h(J)\ll_\epsilon p^{\,2-\epsilon/4}(\log p)^2.            \tag{15}
$$
原裸整点满足 $|\Delta_K|^{3/4} f\ge p^{1-o(1)}$。特别是对每个固定 $K$，原整点的实际裸导子须为 $p^{1-o(1)}$ 或更大；相对情形相应结论用于 $K=M$。若 R2057 的确切阶整性条件已成立，则这排除该窗口中的固定 $K$ 原有理点。对于其余非整点，(15) 仍约束完整的有理高度；在 $K=M$ 上，第六节的 $\log b\gg p^{4/3}$ 和 $h(J)\sim\log b$ 在整段近线性窗口成立。

沿用上一节的整迹表示数 (13)。固定一个 Gram 元的两列 $r,s$，令 $G=\operatorname{PGL}_2(\mathbf F_p)$。令 $C\subset G$ 是 $M_p^\times$ 约化所得的完整测环面，$|C|=p-1$ 或 $p+1$。固定其单位角 $\upsilon$ 及对应的自伴幂等
$$
               e=\frac1{|C|}\sum_{c\in C}\overline{\upsilon(c)}\, [c]
                   \in\mathbf C[G].
$$
非平 $\upsilon$ 的取逆约定同时改变 $e$ 与参考单位向量。第一节的列向量是实际环面权单位向量 $w_\alpha$ 的平移 $\pi_\alpha(g_i)w_\alpha$，乘与 $\alpha$ 无关的 $c_i$。测环面非裂时它在 $\mathbf P^1(\mathbf F_p)$ 上作用自由且传递。测环面裂时取第五节的开轨向量，丢掉两个固定端点；大准确阶的 $\alpha^{\pm1}$ 与端点所需的固定单位角不同。两种情况下都有 $\pi_\alpha(e) w_\alpha=w_\alpha$。这里使用原四元数整轨在 $3$ 的相位、$\theta$ 的环类权和真实 $p$ 端作用，三个均已在第一节固定，$\alpha$ 在归一范数式上产生的因子保留于 $\pi_\alpha(g_i)$ 本身。

删去第一节已算入 $c_r\mathbf1_{r=s}$ 的同一无向轴对。其余项定义一个对全部 $\alpha$ **共同** 的群代数元
$$
                 X_{rs}=\sum_{i,j}^{*}\bar c_i c_j[g_i^{-1}g_j].
$$
异轴内积的未归一和就是 $\langle w_\alpha,\pi_\alpha(eX_{rs}e)w_\alpha\rangle$。以下 $\|y\|_2^2=\sum_{g\in G}|y_g|^2$ 用群代数逐个系数的计数测度。对任一异轴元 $g=g_i^{-1}g_j$，$C$ 和 $gCg^{-1}$ 是不同的完整环面，交群阶至多二。确实，公共非标量正则元有固定的两个几何本征点；阶大于二时其交换子群是相应环面，阶二时潜在的外交换子均为反射。特别是两个不同的大循环环面不会有大于二的交。故 $D_g=CgC$ 的大小为 $\gg p^2$，且 $e[g]e$ 的每个系数模至多 $1/|D_g|$。若 $m_D$ 是落入同一双陪集 $D$ 的带标记异轴项数，得到
$$
                    \|eX_{rs}e\|_2^2\ll p^{-2}\sum_D m_D^2.
$$
同一双陪集给定同一 $A_{ij}$：$C$ 在含行列式的归一化下固定基本范数式，$A_{ij}=\operatorname{tr}(Q_j^{-1}Q_i)$ 在两端分别乘 $C$ 不变；交换有向符号时至多并入 $A_{ij}^2$ 的同一槽。由 (12)、(13)，$\sum_D m_D^2\ll p^{o(1)}(T+T^2/p)$。这一步没有对不同双陪集施加任何抵消假设。

有限群 Plancherel 恒等式
$$
                \sum_{\pi\in\widehat G}\dim(\pi)\|\pi(y)\|_{\rm HS}^2
                         =|G|\|y\|_2^2
$$
直接来自左正则表示的两种 Hilbert–Schmidt 范数计算。每个使用的主系列维数 $p+1$，同一不可约表示由 $\alpha,\alpha^{-1}$ 至多重复两次；准确阶 $D$ 的角有 $\varphi(D)=p^{1-o(1)}$ 个。故在**同一指定** $r,s$ 上除以 $h_{fr}h_{fs}=T p^{o(1)}$ 后，
$$
 \mathbb E_{\operatorname{ord}\alpha=D}
      |G_{rs}^\alpha-\mathbf1_{r=s}c_r|^2
       \ll p^{o(1)}\big(p^{-1}+f^2R^2p^{-2}\big).                     \tag{16}
$$
这用到的正性是整个有限群正则表示的平方范数。各真实环类权仍在同一群代数元之中，任意一列都没有拆到不同 $\alpha$ 的秩零谱中。

为扩大同时使用的列数，还需原整轴的同余标定。若 $r,s$ 两个标记在模 $p$ 同一无向轴，则 $sX_i\equiv\pm rX_j\bmod p\mathcal O$。其范数
$$
          \operatorname{Nrd}(sX_i\mp rX_j)=rs(6f^2rs\mp t)
$$
被 $p^2$ 整除。因 $p\nmid rs$ 且 $|6f^2rs\mp t|\le12 f^2rs$，只要 $12 f^2R^2<p^2$ 即可推出该范数为零。正定性给特征零同轴，随后精确乘子阶及单位如第一节处理。这个因子 $rs$ 在模 $p^2$ 可逆，不必为同时放大 $r,s$ 再损一个 $R^2$。

取任意充分小的固定 $\eta>0$。对 $f\le p^{1-3\eta}$ 可令
$$
                         R=p^{-\eta}(p/f)^{2/3} .
$$
此时 $R\ge p^\eta$，$12f^2R^2<p^2$；留下的惰素数目 $k\asymp_\eta R/\log p$。对 $k^2$ 个矩阵元逐一用 (16)，得到
$$
 \mathbb E_{\alpha}\|G^\alpha-\operatorname{diag}(c_r)\|_{\rm HS}^2
             \ll k^2 p^{o(1)}(p^{-1}+f^2R^2p^{-2})=o(k)
$$
因为 $R=o(p)$ 且 $f^2R^3/p^2=p^{-3\eta}$。故存在**一个**实际准确阶的 $\alpha$，其 $G^\alpha$ 的核维数为 $o(k)$：在该核任一标准正交基上，差矩阵的像范数至少为 $c_*$。保留一组 $k'\ge k/2$ 个独立列即可。第一、四节给实际秩零系统至少 $k'$ 个，故复高度满足对所有分母均有的细式
$$
 \log^+|J|\ll_\eta p^{4/3+\eta} f^{2/3}(\log p)^2.                   \tag{17}
$$
第六节的有限处用 $k'$ 个 $n_j\le R$ 枢轴，得 $\log b\ll p^2(\log p)^2/R+pR\log p$。若只求 (15)，可在 $f\le p^{1-\epsilon}$ 取较小的 $R=p^{\epsilon/4}$；两项预算及 $12f^2R^2<p^2$ 仍满足，$pR\log p$ 也被 (15) 控制。

最后若 $J$ 整，$h(J)=\log^+|J|$，(17) 与第七节原主类 CM 周期式合给 $|\Delta_K|\gg_\eta (p/f)^{4/3}p^{-2\eta-o(1)}$，其中 $|\Delta_K|>p^2$ 时结论显然。若 $f>p^{1-3\eta}$，则 $|\Delta_K|^{3/4} f\ge p^{1-3\eta}$ 已成立；令 $\eta$ 任意即得本节开头的判别式–导子界。式 (9) 较宽范围的无幂节省上界另行保留。
