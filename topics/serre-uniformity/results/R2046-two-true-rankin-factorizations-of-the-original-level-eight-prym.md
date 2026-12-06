# R2046：同一原八级Prym的两个Rankin分解与真实中央零析取

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。**已证明。** 对R2043的同一原对象，在原 $K=\mathbf Q(\sqrt{-2})$ 或本文指定的真实 $S_3$ 重合支，一个阶大于6的非挠原旋转分量迫两个明确Rankin中央值中至少一个消失。共同坏素2不妨碍这里的两类构造；局部零像和潜CM的代数对数给MW消费，不声称整个Selmer群为零。

完整来源：[推导稿](../notes/2026-12-07-two-rankin-factorizations-and-the-original-octahedral-prym-orbit.md)，94810c1f2fa8dba037380d6d906ec4b99c4eec81。与旧R172、R1935、R1946的非CM大像KLZ消费者不同；本条只新增以下两个原Prym分解。反向的两项同时非零仍须证明。

2026-12-07（台北）。沿用[原八级标记及八面体张量](../notes/2026-12-07-the-true-level-eight-prym-its-octahedral-tensor-and-the-dyadic-obstruction.md)的 $P_E$、$L=\mathbf Q(\sqrt{-2})$、$K$、$H$、$C=\operatorname{Gal}(H/K)$。上一稿说明在 $K=L$ 时直接使用三重积定理会遇到共同的坏素数2。这里把同一个真表示分成两个 Rankin–Selberg 卷积。在下列两种原分支上，一个真实旋转分量非挠，迫两项中至少一项中央值为零。文中不判定每一项的根号或给中央非零定理。

## 1. 两种分解

记 $h$ 为原八面体射影提升，$f=\operatorname{AI}_{L/\mathbf Q}(\psi\eta)$。上一稿给 $V(P_E)=V_f\otimes h$ 及 $\omega_f\det h=\chi_L$。实际 $\bar h$ 总有非循环像。事实上，它投到 $\mathrm{PGL}_2(\mathbf Z/2)=S_3$ 给原 $E[2]$ 的作用，因几何 $S_4=\mathrm{PSL}_2(\mathbf Z/4)$ 的共轭与原 $\rho_{E,4}$ 相同，差的中心化元模2平凡。Lemos 排除有理二同源，故原模二群在三点上传递，含三阶元。实际复共轭在 $\bar h$ 中为二阶元。$S_4$ 无阶六元素，所以 $\bar h$ 非循环。有限像可约的二维表示可对角化且射影循环，故 $h$ 不可约，其奇性和可解像给权一新形式。

取原旋转字符 $\xi:C\to\overline{\mathbf Q}^{\times}$，写 $D_\xi=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$，$\xi^c=\xi^{-1}$，行列式 $\epsilon_K$。对约定的两支取 $\operatorname{ord}\xi>6$，从而下文出现的全部权一二面体形式均尖。

* 若 $K=L$，令 $f_\pm=\operatorname{AI}_{L/\mathbf Q}(\psi\eta\,\xi^{\pm1})$。用诱导的张量恒等式即得
$$
               V(P_E)\otimes D_\xi
                   =(V_{f_+}\otimes h)\oplus(V_{f_-}\otimes h).
$$
$\xi$ 在转移上平凡（$g\mapsto gg^c$ 和 $c^2=1$），故两 $f_\pm$ 有原 nebentypus $\omega_f$，均自扭 $\chi_L$。

* 若 $\bar h$ 的像为 $S_3$ 且 $k=\mathbf Q(\sqrt{J-1728})=K$，选 $h=\operatorname{Std}(E[2])$。这是同一射影提升：$S_4$ 中的 $S_3$ 映到 $S_4/V_4$ 同构，任意八面体 $S_3$ 射影二维表示共轭于标准表示的射影化。此时 $h=\operatorname{Ind}_K\tau$，$\tau$ 是真实二挠三次角色。于是
$$
            V(P_E)\otimes D_\xi
               =(V_f\otimes D_{\tau\xi})\oplus(V_f\otimes D_{\tau\xi^{-1}}).
$$
原四层在 $N_{\rm ns}(4)$ 且 $E[2]$ 满 $S_3$ 是此 $S_3$ 图像的一个充分条件：非裂四 Cartan 正规化子射影为 $D_{12}$，其模二核为约化平凡、携带非平凡模四行列式的中心对合，即上一稿 $c_0$；除去它后所得恰为 $S_3$。对两个因子均有 $\omega_f\det D_{\tau\xi^{\pm1}}=\chi_L$。这里的 $\eta$ 按重新选定的真 $h$ 配对，并未假设它的导子固定。

记任一对为 $(F,g)$，$F$ 为 $L$-CM 的权二新形式，$g$ 为奇、不可约权一新形式。上述 nebentypus 公式和 $V_F\otimes\chi_L\simeq V_F$ 表明每个实用四维表示均同构于其 Tate 对偶。所以使用上同调式或 Tate 模式不会选到不同零点。

## 2. 两个局部奇商基不需互素导子

采用 Loeffler–Zerbes 的 *Rankin–Eisenstein classes in Coleman families*，§8.1、Proposition 8.1.3、Theorem 8.1.4(i),(iv),(v) 和 Theorem 8.2.1 证明后半的 Poitou–Tate 正交关系。[原刊全文](https://doi.org/10.1186/s40687-016-0077-6)

只用 §8.1 的构造。取其 $(k,k',j)=(0,-1,0)$，取下降素数 $\ell>5$ 避开两水平、原 $p$ 及有限域分歧，并使在 $L$ 和原有限像 $g$ 的联合域中 Frobenius 共轭于真实复共轭。Chebotarev 给无穷多个选择。$g$ 的两个根不同。$\ell$ 惰于 $L$，故 $a_\ell(F)=0$，两个根互反差号，斜率均为 $1/2<k+1=1$，两根不同。Definition 4.6.3 中的临界斜率附加条件不触发。§8.1 关于 $g$ 的两个 noble 稳定化的额外条件只对 $k'\ge0$ 提出；权一用其 Theorem 4.7.2 与 Remark 7.1.6。四个根乘积复绝对值均为 $\sqrt{\ell}$，故不为 $1$ 或 $\ell$。这里 $\ell$ 以外的公共水平素数不受限制。

这里使用同篇 **Addendum §9.3.2** 的无条件互反律版本，具体 $k=0,k'=-1,j=0$ 满足 $(k+k'+1)/2\le j\le k$；其证明令近超收敛微分次数 $t=k-j=0$ 固定，避开原Urban三变量构造当时未解决的技术问题。§9.1的 nebentypus 乘积假设在两支均是非平凡二次号 $\chi_L$，阶数素于下降素数 $\ell$。

同节还单列权一形式有实乘且 $\ell$ 在实二次域分裂的情形。它在这里不出现：有限不可约二维表示若有非平凡二次自扭，其射影像必为二面体；除射影四元群外，诱导二次域唯一。在第一支，$\bar h\subset S_4$ 含三阶元及复共轭二阶元，故为 $S_3,A_4$ 或 $S_4$。后两者非二面体，第一种的唯一诱导二次域由原 $h$ 的真实复共轭给虚域。在第二支，$\tau\xi^{\pm1}$ 的阶大于二，其唯一诱导二次域就是原虚 $K$。因而均无该实乘例外。

源定理的 $L(F,g,s)$ 可能用非本原归一化。令 $S$ 包含共同坏处；各真局部因子在 $s=1$ 有限且非零，来自 CM 椭圆曲线的次幂一 Weil 数和有限 Artin 根的权。用该文 Corollary 8.3.3 证明中的去因子等式和 Remark 8.3.4，本原中央非零 $\Rightarrow L_S(F,g,1)\ne0\Rightarrow L(F,g,1)\ne0$。在这里权重 $k+k'=-1$，所列可能的坏因子零值位置不含1。

若中央非零，Theorem 8.1.4 所给两个同调类在 $\ell$ 外均有限，在 $\ell$ 处的对偶指数像非零、分别占据两个不同特征线。Proposition 8.1.3 给二维奇商，所以两影是其一组基。Poitou–Tate 及局部 Tate 对偶推出
$$
 \operatorname{loc}_\ell H^1_f(\mathbf Q,M(F\otimes g)(1))=0 .
$$
原文 Theorem 8.2.1 为进一步杀掉严格 Selmer 核而另加 big image，本处只用了其证明的正交关系。因而没有从此推断整个 Selmer 群为零。

## 3. 从局部化到原 Mordell–Weil 轨

在一个有限 Galois 域 $F_0$ 上分裂全部有限表示、有限角色、CM 端环及 $P_E\sim E_L^2$ 的同源，取 $F_0$ 包含 $H$。原点的 $\xi$-分量可由 $\operatorname{Hom}_{G_{\mathbf Q}}(D_\xi,P_E(F_0)\otimes\overline{\mathbf Q})$ 检测。§1 的两个代数投影在选择同一 CM 嵌入后只是有限角色和有限群代数的矩阵，系数代数；限制到 $G_{F_0}$ 是若干 $E_L$ 的一维 CM Tate 分量。与 Kummer 映射相容（有理同源及有限域限制后可逐个椭圆因子看）。

若一个这样的非零代数系数向量存在，取它的一个非零坐标，在对应 CM 嵌入上写成 $L$-线性独立的 $P_1,\ldots,P_s\in E_L(F_0)\otimes\mathbf Q$ 的代数系数组合。清分母并同时乘正整数进入形式对数定义域。保留所有 $F_{0,w}\otimes_{\mathbf Q_\ell}E_\ell$ 的分量，而非在一个标量嵌入中丢掉另一CM分量。对当前 $\iota:L\hookrightarrow\overline{\mathbf Q}_\ell$，选择在 $L$ 上限制为 $\iota$ 的局部域嵌入坐标；在这一坐标上取上述 $L$-独立点的 $\iota$-对数。因为 $\ell$ 惰于 $L$，各相关完成包含两个CM嵌入的共轭坐标；全局零局部化限制到 $G_{F_{0,w}}$ 后，在这些坐标逐一仍为零。这里没有断言固定的单一切向嵌入对整个 $\overline{\mathbf Q}$-系数MW空间注入，只在匹配的 $\iota$-分量上使用对数。若该坐标局部 Kummer 像为零，就给 $(\log P_i)_i$ 一条非平凡的代数线性关系。Fuchs–Pham, *The $p$-adic analytic subgroup theorem revisited*, Theorem 2.2，给 $E_L^s$ 的真代数子群包含该点。另一方面 $P_i$ 独立于 $\operatorname{End}^0(E_L)=L$，故所生成循环群的 Zariski 闭包是整个 $E_L^s$：若闭包真，Poincaré 完全可约性使其连通部分被至 $E_L$ 的非零态射杀掉，再清有限分量得到非零 $L$-关系。矛盾。对一个极化/复共轭复制的分量，可作相应的共轭嵌入；全局零局部化经所有共轭限制仍为零。[Fuchs–Pham 定理原文](https://arxiv.org/pdf/1502.00768#page=2)

因此若指定 $\xi$ 的两个真实 Rankin 中央值均非零，实际 $\xi$ 的代数 Mordell–Weil 分量为零；等价地，有原非挠分量即迫至少一个真实中央值消失。Galois 系数轨若需整体比较，可用 Shimura 对临界 Rankin 值的代数性，周期非零，不改变消失性。原八级轨忠实只给出现阶的最小公倍数，不能据此给任意指定的 $\xi$ 强加零点；若有 R2021 的真满阶首槽，可指定该全阶轨。本判据未证明任何一对中央值同时非零。

## 4. 变化商域与纯三次固定域的边界

另一条全域输入用三分划 $x^3=J$。固定非立方类 $a$ 时，$K_0=\mathbf Q(\sqrt{-3})$ 上的三次角色与任意 $K\ne K_0$ 的二次角色独立；$K=K_0$ 时这个独立性不存在。确切地，每个 $a$ 已由有理 CM 曲线 $A_a:y^2=x^3-a/4$ 的项目三挠实现同一纯三次域：一条线有 $x=0$，其余三条 $x^3=a$。在 $K_0$ 惰的 Frobenius 的三分划仅是换位，必须读取原 $S_4$ 相对该域的 $V_4$，才能区别原三模迹的零与非零。

这项局部相容性可由非 CM 有理曲线同时逼近。令 $R=1-au^3/1728$，曲线
$$
 E_u:\quad y^2=x^3+\frac{au}{16R}x-\frac a{4R}
$$
的 $j$ 为 $au^3$，因为 $4A^3+27B^2=27a^2/(16R^3)$。在 $u=0$ 源为 $A_a$。给定有限有理处集、每处指定一个有限挠阶，取 $u\in\mathbf Q$ 在各处充分接近0，可令所有这些局部挠模与 Weil 配对同 $A_a$：这是特征零局部域上有限平展辛标记覆盖的局部平凡性，亦可用 Hensel 引理沿给定标记逐点提升。避开有限有理 CM $j$ 即给非 CM 原有理曲线。此处没有给这些曲线一个全局异常素数；它说明有限局部条件与真实纯三次商相容，识别缺少的全局条件时不能把这点算作矛盾。
