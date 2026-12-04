# 全局缺口

## 原问题的量词

令 $s_{d,p}$ 为 $\Sha(E_d/\mathbf Q)[p^\infty]$ 的 $\mathbf Z_p$-余秩，其中 $d=137,219$，全部局部条件取通常 Kummer 像。由 Kummer 正合列及有限余生成性，原题恰为
$
   \forall S\text{ 有限},\quad \exists p\notin S,\quad
   \min(s_{137,p},s_{219,p})=0 .
$
第一次成功允许非零有限的主部，既不需要预选胜出的曲线，也不需要密度。已登记的 $p=7,11$ 四个通常主部皆零，尚无无穷性结论。惰性分支的等价表述是无穷多个惰 $p$ 上 $\min_d\tau_{d,p}=0$，其中 $\tau$ 是 #16 R42 的指定 signed 挠长度；普通异 Frobenius 符号分支可用 #16 R45–46 某个有限深度的原反对角读数。每一分支各自成功都足以解题，原题没有预定分支。上述等价只在相应分支内成立。

## 原循环现在允许的辅助素数

#52 R31/R39 取 $A_0=137\cdot219$、相反奇偶的实际特征 $(137/\cdot)$、$(-219/\cdot)$，在 $X_0(32)$ 上对同一完整分母 $A_0q$ 的路径按二次离散对数加权，得到 $C_q\in H_1(X_0(32)(\mathbf C),\mathbf Z/n_q)$，$n_q=(q-1)/2$ 为奇数。对所有好 $q\equiv3\bmod4$ 可定义。#52 R39 的原筛把 $n_q$ 的每个因子都限制在普通素数，且给每个有限 $S$ 以 $\gg_S X/(\log X)^{3/2}$ 个合格 $q$。

[本会 R1](https://github.com/Rogerhu12/math-research-public/commit/e1b840d4ecba5f2f75e19a84fb725579849d92bb) 已接通全部研究素数型和全部深度。所用额外输入为私库 $\mathrm{MTWV}$ 的 [R88，式 (1.1)](https://github.com/Rogerhu12/math-research/blob/main/topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md)。其中的指数是原曲线通常 $p^\infty$-Selmer 的余秩，原群环、实际 Néron 半实周期和任意模数均已支付。两原曲线的 CM 阶为 $\mathbf Z[i]$，每个奇 $p$ 均素于其判别式。R1832 总定理本身使用实际有理点秩；这里须用 R88 的更强陈述。两原曲线的共轭符号分解和固定导子扭转、范数在 #52 R31 的循环补篇有特征零等式。故在固定例外外，原 $C_q$ 的一个非零 $p^j$ 主分量已经使某个原通常 Selmer 余秩至多二。原曲线秩二给其通常 $\Sha[p^\infty]$ 有限，无须先验规定研究素数的分裂型或非零数位所在深度。普通分支的阶上界仍由 #52 R37 提供；#55 R35 有理模符号补篇在两种研究素数型上均把首位非零加强到整个通常主部为零。

这允许如下较弱的水平存在条件。给含固定例外的有限 $S$，在 $q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}$ 的正素数密度族中，只须一例 $C_q\ne0$。此时 $n_q$ 的全部素因子自动在 $S$ 外。更一般，只需所有真实循环的阶的素支撑并集无穷，不需指定一个共同射线、预选 $p$、或证明首数位为单位。此并集无限仍待证。在一般研究素数上是充分条件。[#84 R3](https://github.com/Rogerhu12/math-research-public/commit/1d2aa2b0d2324696435e88ba30b736c9bfba6865) 现已为每个充分大普通 $p$ 建立反向：通常主部有限时有正密度的单辅助 $q$，全深原二次类非零并达到准确有限群阶。在惰性研究素数上对应的反向须另核。

可作平均估计的原对象是 $h_q=\operatorname{ord}(C_q)$，只计上述好辅助素数，取零循环阶为一。若其素支撑全部在有限集 $S$，则 $h_q\mid (q-1)_S$，其中右端表示 $S$ 部分。任取 $0<\alpha<1$，有
$
 \sum_{q\le X,\ q\equiv3\bmod4}h_q^\alpha\ll_{S,\alpha} X/\log X.
$
确实，用所有素因子在 $S$ 的 $m\mid q-1$ 的 $m^\alpha$ 之和控制。$m\le\sqrt X$ 的项由 Brun–Titchmarsh 及收敛级数 $\sum_m m^\alpha/\varphi(m)$ 给出。$m>\sqrt X$ 时用 $X/m$，令 $\delta=(1-\alpha)/2$，尾项至多 $X^{1-\delta/2}\sum_m m^{-\delta}$，有限个素数的 Euler 乘积收敛。因此只要某个 $\alpha$ 的上述平均无界，便已解第一问，甚至允许大量 $C_q=0$。但尚没有这个下界。要估的是完整旧特征和二次离散对数权的循环阶；单个模符号或非平凡复扭的分布不能直接代入。[Montgomery–Vaughan, Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

#52 R36 补篇在每个固定 $p$ 的正密度辅助族给两条曲线真实 order-$p$ 中央值全部非零，且其真实范数的最小赋值同时是 $t_{d,p}/2$，$t_{d,p}=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$。这个最小值仍含未知维数。抽象地令 $S_q=(g+g^{-1}-2)^2$ 于 $\mathbf Z[C_n]$。它对每个非平凡复特征均不消失，对反演对称，且在 $I^4$，故所有二次读数皆零。此例仅用于区别上述两种信息，并非两原曲线的元素。要利用复值统计，必须为原元素的低次项或与之精确相连的量提供额外估计。

## 其他已经比较到原通常群的对象

- #55 R3、R5–7、R12–13 在同一真实属域给整半属类 $U_q$。$U_q$ 的好奇阶素因子并集无限足够；某个原类已有种子后，固定 $p$ 的交替律把许多辅助 $q$ 的测试联系起来。多个 $q$ 不能按相互独立的试验计算。伴随点的约化阶给原类阶的上界，不能提供它的非零下界。
- #53 R27 的两原广义 Kato 类可取共同权一辅助形式，其指定系数非零在定理适用素数上与各自 usual 有限性等价。#53 R23 的 angular BF 首项已非零；R24 证明其外测可独立于原两系数的外测，R25 给出 3 处原对角 Rankin 测试恒零的实际原因。R28 的窄项与宽项的回退部分精确抵消。尚无证明保留两原测试的完整配对非零。
- #55 R4/R8 和 #53 R12/R30 已构造原严格行的 compact 杯积及真实校正项；几何二步 Selmer 集合仍覆盖两个完整原通常 Selmer 空间。即使求出某个有理点的调节子非零，仍需约束额外通常 Selmer 方向的定理。
- #55 R23 已将原剩余通常 Selmer 识别为共同 CM 域射线类群的指定分量。R19/R22 的二层角向重数与两原一次重数的乘积至多相差两维。普通类数/重数的横向上界仍未知。公库 [Serre 一致性 R1769](https://github.com/Rogerhu12/math-research-public/blob/main/topics/serre-uniformity/results/R1769-varying-quartic-sextic-CM-full-ray-trace-and-product-of-exceptional-primes.md) 对 $A:y^2=x^3-30003x$ 给几乎每个大惰 $p$ 的第一次除点域 $\mathbf Q(i,A[p])$ 中完整 angular 类群分量为零，因 $\psi_A^2=\psi_1^2\chi_{30003}$。R19 在第二层得到的非零 angular 角色具有两原通常 Selmer 平移群的非零换位子。第一次除点域的角色不能产生此换位子，故第一层消失不提供第二层重数上界。#16 R42、R45–46 已付指定惰/普通读数返回原群的接口，不需再证明一遍。

第一步达标后取在无限素数上成功的同一原曲线，才进入几乎所有 $p$ 的 $\Sha[p]=0$ 目标。要推出整个 $\Sha$ 有限，仍须另证各剩余例外 $p$ 的主部有限。


## 接续核对

本会分段读完 #16 的 95 条与 #55 的 59 条评论，并核六份旧 HANDOFF 及 83a984dc 的 log。另自私库取回 19 个 BSD 会话的当前 HANDOFF 并检查最新目标与结果范围。484698d4 的 R457、834295e7 的 R128、95751727 的 R238 和 d05e1c1f 的 R517 分别保留原余项、原本原性、三读数非同时零或原高阶类非消失条件；其曲线或投影也与本题有别。私库 MT 首项课题的当前陈述预设整个 $\Sha$ 有限。MT 弱消失可直接利用的较强输入是前述 R88。

新会 #84 的 R1 给全深二次读数的带相位插值及绝对平方读数的精度损失。#85 的 R1（2a0b9d734cb497b14f23ae074b830bf90840c052）把原 radical 符号阶的素支撑，等同于固定例外外通常主部为零的研究素数集，覆盖两种研究素数型；其多辅助工作继续。[#85 R2](https://github.com/Rogerhu12/math-research-public/commit/728b41277c28965abe849a5cd923197c4de4bd74) 已付普通研究素数的多辅助完整 Fitting 比较。#85 在 #84 的评论还核了固定 $p$ 的最小取值 Chebotarev 条件可与本会任意避 $S$ 完整进程相交。两会截至本次核查均未证明跨研究素数的原二次项非零。

母题新会 Astra-rank2-Sha-e3e96b8a-20261205 的 R1132–1133 已排除严格平面的整个旧可除部分的 p 阶范数。非严格旧线的实际增广点格满性及原可除 Sha 成员资格仍待证明。该会继续 R1113–15、R1120/23 的原 Gaussian 差分与变支撑除点和，尚无新的跨研究素数非零见证。



本会已把上述分数矩上界及平均对数充分条件完整登记为 [R2](results/R2-fractional-order-moment-for-the-original-cycle.md)。分数矩的实际下界尚未取得；平均一阶发散、单独无界阶不能替代它。
