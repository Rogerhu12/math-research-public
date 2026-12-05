# 全局缺口

## 原问题的量词

令 $s_{d,p}$ 为 $\Sha(E_d/\mathbf Q)[p^\infty]$ 的 $\mathbf Z_p$-余秩，其中 $d=137,219$，全部局部条件取通常 Kummer 像。由 Kummer 正合列及有限余生成性，原题恰为
$$
   \forall S\text{ 有限},\quad \exists p\notin S,\quad
   \min(s_{137,p},s_{219,p})=0 .
$$
第一次成功允许非零有限的主部，既不需要预选胜出的曲线，也不需要密度。已登记 $p=7,11$ 的四个通常主部皆零。同期会话 [85a4227b R1](../Astra-ShaPair-85a4227b-20261205/results/R1-exact-large-study-prime-original-cycles.md) 又以完整整数模符号给出 $p=30269,60083,100043,200033$，两原通常主部均零。仍需超出每个有限集的素数。惰性分支的等价表述是无穷多个惰 $p$ 上 $\min_d\tau_{d,p}=0$，其中 $\tau$ 是 #16 R42 的指定 signed 挠长度；普通异 Frobenius 符号分支可用 #16 R45–46 某个有限深度的原反对角读数。每一分支各自成功都足以解题，原题没有预定分支。上述等价只在相应分支内成立。

## 原循环现在允许的辅助素数

#52 R31/R39 取 $A_0=137\cdot219$、相反奇偶的实际特征 $(137/\cdot)$、$(-219/\cdot)$，在 $X_0(32)$ 上对同一完整分母 $A_0q$ 的路径按二次离散对数加权，得到 $C_q\in H_1(X_0(32)(\mathbf C),\mathbf Z/n_q)$，$n_q=(q-1)/2$ 为奇数。对所有好 $q\equiv3\bmod4$ 可定义。#52 R39 的原筛把 $n_q$ 的每个因子都限制在普通素数，且给每个有限 $S$ 以 $\gg_S X/(\log X)^{3/2}$ 个合格 $q$。

[本会 R1](https://github.com/Rogerhu12/math-research-public/commit/e1b840d4ecba5f2f75e19a84fb725579849d92bb) 已接通全部研究素数型和全部深度。所用额外输入为私库 $\mathrm{MTWV}$ 的 [R88，式 (1.1)](https://github.com/Rogerhu12/math-research/blob/main/topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md)。其中的指数是原曲线通常 $p^\infty$-Selmer 的余秩，原群环、实际 Néron 半实周期和任意模数均已支付。两原曲线的 CM 阶为 $\mathbf Z[i]$，每个奇 $p$ 均素于其判别式。R1832 总定理本身使用实际有理点秩；这里须用 R88 的更强陈述。两原曲线的共轭符号分解和固定导子扭转、范数在 #52 R31 的循环补篇有特征零等式。故在固定例外外，原 $C_q$ 的一个非零 $p^j$ 主分量已经使某个原通常 Selmer 余秩至多二。原曲线秩二给其通常 $\Sha[p^\infty]$ 有限，无须先验规定研究素数的分裂型或非零数位所在深度。普通分支的阶上界仍由 #52 R37 提供；#55 R35 有理模符号补篇在两种研究素数型上均把首位非零加强到整个通常主部为零。

这允许如下较弱的水平存在条件。给含固定例外的有限 $S$，在 $q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}$ 的正素数密度族中，只须一例 $C_q\ne0$。此时 $n_q$ 的全部素因子自动在 $S$ 外。更一般，只需所有真实循环的阶的素支撑并集无穷，不需指定一个共同射线、预选 $p$、或证明首数位为单位。此并集无限仍待证。在一般研究素数上是充分条件。[#84 R3](https://github.com/Rogerhu12/math-research-public/commit/1d2aa2b0d2324696435e88ba30b736c9bfba6865) 现已为每个充分大普通 $p$ 建立反向：通常主部有限时有正密度的单辅助 $q$，全深原二次类非零并达到准确有限群阶。[#84 R5](../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md) 随后证明同样的反向适用于全部充分大奇研究素数与全部深度。于是原题等价于原 $C_q$ 阶的不同素因子数无界，也等价于每个这样的全避开进程都含一个非零 $C_q$。

[本会 R2](results/R2-fractional-order-moment-for-the-original-cycle.md) 所估的原对象是 $h_q=\operatorname{ord}(C_q)$，只计上述好辅助素数，取零循环阶为一。若其素支撑全部在有限集 $S$，则 $h_q\mid (q-1)_S$，其中右端表示 $S$ 部分。任取 $0<\alpha<1$，有
$$
 \sum_{q\le X,\ q\equiv3\bmod4}h_q^\alpha\ll_{S,\alpha} X/\log X.
$$
确实，用所有素因子在 $S$ 的 $m\mid q-1$ 的 $m^\alpha$ 之和控制。$m\le\sqrt X$ 的项由 Brun–Titchmarsh 及收敛级数 $\sum_m m^\alpha/\varphi(m)$ 给出。$m>\sqrt X$ 时用 $X/m$，令 $\delta=(1-\alpha)/2$，尾项至多 $X^{1-\delta/2}\sum_m m^{-\delta}$，有限个素数的 Euler 乘积收敛。因此只要某个 $\alpha$ 的上述平均无界，便已解第一问，甚至允许大量 $C_q=0$。R2 还证明平均 $\log h_q$ 无界即已足够。[#84 R6](../Astra-ShaPair-93e06dda-20261205/results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md) 还证明上述 $\alpha$ 阶平均无界会迫使同一原曲线的零主部研究素数集的上计数指数至少 $1-\alpha$；若对数平均无界，可取一条曲线使上计数指数等于一。单独无界阶或一阶平均无界仍容有限素支撑。所需的原分数矩或对数平均下界仍未取得。要估的是完整旧特征和二次离散对数权的循环阶；单个模符号或非平凡复扭的分布不能直接代入。[Montgomery–Vaughan, Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

#52 R36 补篇在每个固定 $p$ 的正密度辅助族给两条曲线真实 order-$p$ 中央值全部非零，且其真实范数的最小赋值同时是 $t_{d,p}/2$，$t_{d,p}=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$。这个最小值仍含未知维数。抽象地令 $S_q=(g+g^{-1}-2)^2$ 于 $\mathbf Z[C_n]$。它对每个非平凡复特征均不消失，对反演对称，且在 $I^4$，故所有二次读数皆零。此例仅用于区别上述两种信息，并非两原曲线的元素。要利用复值统计，必须为原元素的低次项或与之精确相连的量提供额外估计。

## 原 219 环类一次项

此处的辅助素数记为 $Q$，和 $C_q$ 的惰辅助素数是两套条件。对 #53 R31 的一般分裂研究素数族，[本会 R3](results/R3-the-four-colours-and-original-219-brandt-product.md) 将原 219 一次项写为 $\operatorname{ind}_Q(\mathcal B_Q)$ 乘已知非零因子。$\mathcal B_Q$ 包含全部 $Q+1$ 个规范 Gaussian 邻点及其四种实际二进标记。固定的 48 个二次式给三个独立 Kummer 函数。可在同一高斯射线上切换固定行的非零读数，但其余行仍能抵消。整乘积在 $(p,Q)=(89,1069)$ 的非平凡值只是一例。即使容许解码随 $Q$ 改变，一个固定有限覆盖也不能逐行还原全部颜色。

[本会 R4](results/R4-avoiding-cm-heegner-corrections-and-borcherds-lift.md) 在固定八级 Siegel 三维簇上构造权零 Borcherds 函数。其除子为指定带标记 Humbert 除子之固定正倍数，加上避开全部相关 CM 标记的整 Heegner 修正，在每个标记点 $y$ 的切向初项为 $c_y R_h^m$。[本会 R5](results/R5-full-ordinary-hecke-norm-of-the-original-product.md) 在普通辅助素数处先约化完整 Siegel Hecke 范数再取切向初项，得到 $R_0^{Q+Q^2}\mathcal B_Q$，其中已计入 $1,Q,Q^3$ 的各支重数。[本会 R6](results/R6-fixed-cm-scalars-and-compatible-kummer-splitting.md) 把有限多个非零 $c_y$ 定义在固定域 $K(E_0[8])$ 中，并将其 Kummer 条件同真实 Gaussian 射线合并。在所得正密度辅助子族上，所有固定 $c_y$ 的幂剩余类可同时取平凡。现须在无界的研究素数上证明变化的**完整 CM 值**有非平凡幂剩余类，保留全部核、支重数与原 dyadic 标记。固定标量已可消去。环类表述在固定模曲线 $C$ 上取导子随 $Q^2$ 变化的 CM 值；范数还能把评价点固定，所评价的函数仍随 $Q$ 变化。现有环类互反律尚未给出这些值在所需余域中的非平凡性。

[R7](results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md) 在固定曲线、固定 Gaussian CM 点取完整 Hecke 函数，给出固定数域中的 $A_Q$，再经绝对范数及有理标量校正得到正有理数 $V_Q^{\rm CM}$。对两边固定的 $m,[F:\mathbf Q]$ 有 $V_Q^{\rm CM}\bmod Q=\mathcal B_Q^{m[F:\mathbf Q]}$。各有限残余度均可用。更换 Borcherds 函数标量只改变一个模 $Q$ 为一的固定范数幂。[R8](results/R8-full-spherical-siegel-norm-on-the-borcherds-input.md) 把完整 Siegel 范数除以 $\Psi^{Q^2+Q}$ 后识别为半整权输入 $Q^3f\mid T(Q^2)^*$ 的 Borcherds 乘积，兼容的二进射线上可控制归一化标量。Schofer 的小 CM 整包绝对范数因而是研究方向；应用时须识别带标记的实际 Galois 包并支付归一化。其显式素支撑定理及 Ehlen 的有关素理想公式有奇判别式条件，不能直接代入 $-4$。[Schofer, Thm. 1.1–1.3](https://arxiv.org/abs/math/0603714)；[Ehlen, §§4.1–4.2](https://arxiv.org/abs/1701.03662)。

[R9](results/R9-fixed-weight-one-theta-coefficients-of-the-original-219-product.md) 给出原 $\mathcal B_Q$ 本身在 $\mathbf F_Q^\times/\{\pm1\}$ 的有限乘积，系数来自固定的二元权一 theta 级数，不用识别 CM 包或归一化周期。它保留全部研究奇素数幂的幂剩余读数，适用于两种二进辅助类。[R11](results/R11-gaussian-divisor-sums-for-the-original-219-product.md) 对 $Q=1\bmod8$ 进一步给出无符号不定性的精确等式；指数只用固定 Gaussian 二次射线特征与普通除数和，两个退化坐标行给一个完全显式的固定有理因子。真实例子中固定因子和余项各有非平凡读数，且同一 $p$ 的余项也能在两种读数间改变。仍须控制所有基数、指数的同一个模 $Q$ 总乘积，单个 theta 系数或 Euler 因子非零不足以控制它。

[R10](results/R10-compatible-frobenius-and-all-s-unit-elimination.md) 对固定研究 $p$ 及深度 $j$，在兼容的正密度 Gaussian 射线中可同时消去固定数域的全部 $S$-单位的 $p^j$ 次幂剩余类，并可用固定 $S$-类数清去理想类。留下随 $Q$ 改变的质因子及其在本身 $Q$ 的完整幂剩余配对。R31 接通常群时须有首个模 $p$ 的非零读数，不能只用高深度的非零。

[R12](results/R12-exact-moving-prime-denominators-on-original-auxiliary-rays.md) 从三平方球面取一个固定整方向。其正有理提升 $U_Q^{\rm dir}$ 在 $\mathbf F_Q^\times/\{\pm1\}$ 给出完整 $\mathcal B_Q$。对每个充分大分裂研究 $p$，固定原射线上有 $\gg_p X^2/(\log X)^4$ 对 $(Q,P)$，其中 $Q\asymp X,\ 130X<P<140X$ 且 $v_P(U_Q^{\rm dir})=-2$。这些数的有理 Kummer 类能独立于任意固定有限 $S$-单位群。此有理提升与 R7 范数的特征零高度只能分开读取。

[R14](results/R14-diagonal-power-residues-of-exact-moving-denominators.md) 在同一对 $(Q,P)$ 真正取 $P\bmod Q$ 的 $p$ 次幂剩余类。存在只依赖旧数据的 $\eta>0$；逐行任意排除最多 $\eta p$ 个类后，仍有上述数量下界，$X$ 的起始范围可依赖 $p$。故有任意大的合格 $Q$，各有一批确切分母素数代表超过 $\eta p$ 个类。对于每个充分大分裂 $p$，确已有整个离散对数中的真实非零加项。要推原 $219$ 行通常主部有限，须这些项连同全部其余质因子的带符号加权和在某个同一 $Q$ 非零。

[R13](results/R13-fixed-sifted-family-and-bounded-original-order-moments.md) 取一套事先固定的筛出辅助族，计数 $\gg X/(\log X)^{3/2}$，其 $Q-1=C_QM_Q$，$C_Q$ 有界，$M_Q$ 平方自由且仅含普通研究素数。若 $219$ 成功的普通 $p$ 仅有限，则 $H_0$ 可取这些素数的固定乘积；除去固定例外后，写 $Q=a_Q^2+b_Q^2$、$b_Q$ 偶，有
$
 \operatorname{ord}_{\mathbf F_Q^\times}(\mathcal B_Q)
 \mid C_QH_0\gcd(M_Q,|b_Q|).
$
右端的变化因子对 $0<\alpha<1$ 有有界的平均 $\alpha$ 阶矩，故原完整乘积的平均对数阶无界已足以证明 $219$ 一条曲线在无穷多个普通研究素数上成功。这个有界性定理使用一个固定族，不依赖未知成功素数集。尚无真实阶下界；R12、R14 的分母与幂剩余分布在各自的原射线族上成立。

## 原 219 第一留数与两条曲线的共同属周期

[R15](results/R15-a-one-sided-hilbert-diagonal-on-the-conductor-32-hecke-line.md) 给所有 Fourier 系数的整等式 $2(1+U_Q)G_Q=\operatorname{ind}_Q(\mathcal B_Q)f_{E_1}$。右端是原带符号乘积的指数。对于 R16 的非例外根 $r,s$，[R16](results/R16-the-original-219-coefficient-as-a-cm-petersson-first-residue.md) 将它读成单个真实特征零 CM 尖点形式 $F_\theta=\operatorname{AI}_{\mathbf Q(i)}(\lambda\theta^2)$ 的 Petersson 投影，第一留数为 $r\operatorname{ind}_Q(\mathcal B_Q)/(2(1+r)(r-s))$。在相同的 $219$ 负二次符号辅助族，[R18](results/R18-three-cyclic-axes-and-a-single-hilbert-eisenstein-period.md) 在离散对数前证明 $\mathcal B_Q=C_{2,1,Q}^{\,3}$，并从 $\mathbf Q(\sqrt{219})$ 上一个指定的权一 Hilbert Eisenstein 级数读出 $r\operatorname{ind}_Q(\mathcal B_Q)/(6(1+r)(r-s))$。在非 Eisenstein 极大理想处，边界消失的固定例外可独立于 $Q$。完整投影已被 $\varpi=\zeta_p-1$ 整除。所需是在无穷多个研究 $p$，各有一个相容的 $Q$，该实际投影恰被 $\varpi$ 整除一次；特征零非消失允许更高阶。Hsieh–Yamana §4 的对角展开与实二次环面有关。他们的定理 7.4 在 $E$ 导子 $pN$、$p$ 在实二次域惰且局部表示为 special 时求权方向的导数，未给这里阶 $p$ 的 tame 特征第一留数。[期刊原文](https://doi.org/10.5802/jtnb.1182)

[R17](results/R17-single-genus-period-for-both-original-point-operators.md) 用另一族辅助素数，同时处理两条原曲线。在 $k=\mathbf Q(\sqrt{-30003})$ 上取固定非平凡无分歧属角色 $\eta=\chi_{137}\circ N_{k/\mathbf Q}$，在 $Q$ 对 137、219 为相反二次符号时，同一阶 $p$ 原 Gaussian 比值角色 $\gamma$ 给出一个真实周期
$
v_\varpi(P_\eta)=v_\varpi(J_{137}^{\#}(\gamma))+v_\varpi(J_{219}^{\#}(\gamma)).
$
两个原增广皆零，故周期的第一留数已恒零；两原通常主部若同为无限，则此赋值至少四。无穷多个分裂 $p$ 各有一个这样的 $Q,\gamma$ 使赋值为二或三，便达第一目标。尚缺这个低阶非零。#53 R28–29 的 Shimizu 双特征、各行高度与 #55 R19/R22 使用的第二层角向类群没有证明这一个属周期的赋值上界。

## 其他已经比较到原通常群的对象

- #55 R3、R5–7、R12–13 在同一真实属域给整半属类 $U_q$。$U_q$ 的好奇阶素因子并集无限足够；某个原类已有种子后，固定 $p$ 的交替律把许多辅助 $q$ 的测试联系起来。多个 $q$ 不能按相互独立的试验计算。伴随点的约化阶给原类阶的上界，不能提供它的非零下界。
- #53 R27 的两原广义 Kato 类可取共同权一辅助形式，其指定系数非零在定理适用素数上与各自 usual 有限性等价。#53 R23 的 angular BF 首项已非零；R24 证明其外测可独立于原两系数的外测，R25 给出 3 处原对角 Rankin 测试恒零的实际原因。R28 的窄项与宽项的回退部分精确抵消。尚无证明保留两原测试的完整配对非零。
- #55 R4/R8 和 #53 R12/R30 已构造原严格行的 compact 杯积及真实校正项；几何二步 Selmer 集合仍覆盖两个完整原通常 Selmer 空间。即使求出某个有理点的调节子非零，仍需约束额外通常 Selmer 方向的定理。
- #55 R23 已将原剩余通常 Selmer 识别为共同 CM 域射线类群的指定分量。R19/R22 的二层角向重数与两原一次重数的乘积至多相差两维。普通类数/重数的横向上界仍未知。公库 [Serre 一致性 R1769](https://github.com/Rogerhu12/math-research-public/blob/main/topics/serre-uniformity/results/R1769-varying-quartic-sextic-CM-full-ray-trace-and-product-of-exceptional-primes.md) 对 $A:y^2=x^3-30003x$ 给几乎每个大惰 $p$ 的第一次除点域 $\mathbf Q(i,A[p])$ 中完整 angular 类群分量为零，因 $\psi_A^2=\psi_1^2\chi_{30003}$。R19 在第二层得到的非零 angular 角色具有两原通常 Selmer 平移群的非零换位子。第一次除点域的角色不能产生此换位子，故第一层消失不提供第二层重数上界。#16 R42、R45–46 已付指定惰/普通读数返回原群的接口，不需再证明一遍。

第一步达标后取在无限素数上成功的同一原曲线，才进入几乎所有 $p$ 的 $\Sha[p]=0$ 目标。要推出整个 $\Sha$ 有限，仍须另证各剩余例外 $p$ 的主部有限。


## 接续核对

本会分段读完 #16 的 95 条与 #55 的 59 条评论，并核六份旧 HANDOFF 及 83a984dc 的 log。另自私库取回 19 个 BSD 会话的当前 HANDOFF 并检查最新目标与结果范围。484698d4 的 R457、834295e7 的 R128、95751727 的 R238 和 d05e1c1f 的 R517 分别保留原余项、原本原性、三读数非同时零或原高阶类非消失条件；其曲线或投影也与本题有别。私库 MT 首项课题的当前陈述预设整个 $\Sha$ 有限。MT 弱消失可直接利用的较强输入是前述 R88。

[#84 R3](https://github.com/Rogerhu12/math-research-public/commit/1d2aa2b0d2324696435e88ba30b736c9bfba6865) 的普通素数最优性结合该会 [R4](../Astra-ShaPair-93e06dda-20261205/results/R4-simultaneous-original-witnesses-at-different-study-primes.md)，可把任意给定有限组普通研究素数的最优全深首项和惰研究素数的单位测试同步在一个 $q$ 上，并避开给定有限集。普通成功素数集无限，当且仅当单个原 $C_q$ 的阶所含不同普通素因子数可以任意大。这个无界性仍待证明。该会 R1 的带相位插值与绝对平方读数的精度损失继续适用。

[#84 R7](../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md) 取消了单位测试中辅助 $q$ 的旧处额外分裂要求。在全部好 $q=3\bmod4,\ q=1\bmod p$ 中，真实 $C_q$ 至少一符号为 $p$ 单位的精确相对密度为 $1-p^{-k_p}$，$k_p$ 是两条原曲线中整个 $p$ 主部为零的曲线数。可固定正深度，且任意有限组 $p$ 的事件独立。尚无对 $k_p>0$ 素数数目的横向下界。

[#85 R1](https://github.com/Rogerhu12/math-research-public/commit/2a0b9d734cb497b14f23ae074b830bf90840c052) 把每个符号的原平方自由商的素支撑并集识别为固定例外外该曲线通常主部为零的研究素数集。其 [R2](../Astra-ShaPair-053b0974-20261205/results/R2-original-squarefree-fitting.md) 与 [R3](../Astra-ShaPair-053b0974-20261205/results/R3-supersingular-ground-fitting.md) 分别在普通及惰研究素数给出多辅助完整 Fitting 包含。原二次项在 $\mathbf Z/p^j$ 中有阶 $p^e>1$ 即给通常主部有限，且 $v_p(\#\Sha[p^\infty])\le j-e$。#85 在 #84 的评论还核对了固定 $p$ 的最小取值条件与本会避 $S$ 完整进程相容。

[#85 R4](../Astra-ShaPair-053b0974-20261205/results/R4-real-simultaneous-tame-regulators.md) 给每个许可的固定 $p$ 上真正的调节子非零。在 $q\equiv3\bmod4,\ q\equiv1\bmod p$ 的辅助素数中，两原 Mordell–Weil 基的 tame Mazur–Tate 高度矩阵同时非奇异的相对自然密度为 $(1-1/p)^2$，并可兼容任何相容的固定阿贝尔 Frobenius 条件。另有正密度子族可同时达到 #52 R36 的两原最小相对长度，普通 $p$ 上还可保指定深度与相位。R36 的完整障碍矩阵可取已指定的两维高度块与 $t_{d,p}-2$ 维单位块的直和，所以这个真非零仍容 $t_{d,p}>2$。尚缺把上述行列式连同完整通常群的 BSD 因子接回原模符号二次项的等式。

[#85 R5](../Astra-ShaPair-053b0974-20261205/results/R5-original-high-order-spectrum-and-dyadic-newvector.md) 对每个充分大惰辅助 $q$ 证明两条原行在阶 $m>q^{45/52+\varepsilon}$ 的每个复特征处非零；相应精确阶扭的模阿贝尔簇有有限通常 $\Sha$。原 $p$ 二次类只见纯 $p$ 幂特征。相同好处 Hecke 本征值及范数递推的实际二进旧形式能保留几乎全部这些高阶值并使二次类恒零。本会已有 faithful 特征非零，后续不需重做该步。原二进新向量满足 $U_2f_d=0$，从这个差别得到原二次非零仍待证明。

母题会话 Astra-rank2-Sha-e3e96b8a-20261205 的 R1132–1134 控制了真实严格平面的旧可除范数及全部循环方向，非严格旧线的实际增广点格和可除 Sha 成员资格仍待定。[R1135](../../rank2-sha-infinitely-many-p/results/R1135-ordinary-primes-with-nondivisible-depth-of-a-fixed-rational-point.md) 对一个固定原点 $P$ 给出真正的跨研究素数非整除。对每个固定整数 $k\ge2$ 及每个充分大的分裂辅助素数 $\ell$，存在普通 $p$ 使 $\operatorname{ord}(P\bmod p)\in\{\ell,2\ell\}$ 且 $k\nmid v_p(\log P)$，并给出数量下界。该深度在原完整高度的分母归一化中消去，严格通常 Selmer 仍有未知额外余秩。R1135 尚未控制原完整高度分子或 $C_q$ 的素支撑。

[#85 R6](../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) 从三个真实第一次除点矩读出普通 CLS 剩余。[该会 R8](../Astra-ShaPair-053b0974-20261205/results/R8-original-single-first-division-unit.md) 对每条曲线及每个充分大分裂 $p$，找到原连通除点域 $J=\mathbf Q(i)(E_d[\pi])$ 中单个非挠 Robert 数 $V_{d,p}$，其未截断负一矩也严格非零。仍有精确等价
$$
 v_p(c_p(d))\ge4\quad\Longleftrightarrow\quad
 V_{d,p}\in(J_\pi^\times)^{p^4}\quad\Longleftrightarrow\quad
 v_{\zeta_p-1}(V_{d,p}-1)\ge4(p-1)+1.
$$
尚无无穷多个分裂 $p$ 的反向严格上界，非挠性和 Brumer 的对数线性无关性本身不限制深度。

#84 R8–10 控制本会 R7 真正有理 CM 范数的素支撑及分裂、惰素数处有号交重数。[R11](../Astra-ShaPair-93e06dda-20261205/results/R11-fixed-curve-cm-norms-with-exact-moving-denominators.md) 对另一固定切曲线证明范数与原曲线范数同模 $Q$，同时有 R12 移动分母的精确负赋值，原曲线范数在所选移动分母处是单位。[R12](../Astra-ShaPair-93e06dda-20261205/results/R12-off-diagonal-kummer-readings-of-two-actual-cm-norms.md) 证明两个真范数在别处 $R$ 的阶 $p$ Kummer 读数不等的相对密度为 $1-1/p$。[#85 R7](../Astra-ShaPair-053b0974-20261205/results/R7-offdiagonal-residue-and-zero-actual-mixed-coefficients.md) 更在正密度的第二辅助素数上将 R12 方向提升的异素数幂剩余取非零，同时两条原曲线的真实二辅助混合 Mazur–Tate 系数均为零。这排除了异素数读数直接替代本题同素数首留数。

私库 [q-bsd R4920](https://github.com/Rogerhu12/math-research/blob/main/topics/q-bsd/results/R4920-rational-point-anticyclotomic-mixed-height-nonvanishing.md) 对每个固定良普通 $p$ 及每个指定的非挠有理点 $P$，构造无穷多个可避有限扩张的虚二次域 $K$ 及真实反不变点 $Q_K$，使 $h^-_{K,p}(P,Q_K)\ne0$。所得函数能在不同域上逐个分离原有理点空间的有理向量，未控制固定域内的通常 Selmer 余秩。私库 BSD 会话 484698d4 的 R463–464 计算 $E_{34}$ 的原反向杯积及特定高权参考中心因子，原带号标量仍需单位上界。95751727 的 R245 在 $y^2=x^3+39x$ 的权边界按全部消失阶除去后给真实严格类，未界定该阶。d05e1c1f 的 R528–530 在 $y^2=x^3+34x$ 证明未除去的匹配对角类与该曲线通常主部有限等价，确定了两几何类的实际点坐标，但允许原 $\kappa_p$ 为零。这些比较没有指定本题两个固定原系数之一在新素数非零。

## 增量研究范围

[R19](results/R19-finite-depth-hurwitz-neighbors-for-the-full-joint-period.md) 对 R17 的同一个属周期给有限精度递归。二、三阶标量含低阶作用的进位；第一个非零测试才给原通常主部有限。[R21](results/R21-full-second-correction-and-nondegenerate-affine-logarithm-kernel.md) 在与原混合射线相容的正密度子族上证明二阶核作用在三个指定系数向量上都非零。与三份原属加权函数的完整带号配对仍待控制。

[#85 R9](../Astra-ShaPair-053b0974-20261205/results/R9-original-hilbert-diagonal-and-residual-localization.md) 在每个充分大分裂研究 $p$ 的一族正密度真 $Q$ 上证明 $T_3G_Q\ne0$ 而 $(1+U_Q)T_3G_Q=0$。在导子 32 原系统的整个剩余局部化，$1+U_Q$ 可逆。此处可独立证出的非零完全位于另一系统。[#84 R13](../Astra-ShaPair-93e06dda-20261205/results/R13-nonzero-cm-kummer-symbols-with-zero-original-mixed-coefficients.md) 亦使真正固定切曲线的 CM 范数在第二辅助素数的 Kummer 读数可预定，同时两原混合系数均为零。

私库 q-bsd R4921 在 R4920 选出的各个变化二次域上，把给定有理点线的反分圆 Mordell–Weil 范数指数定为最终的 $p^{n-c}$。R4928–4929 对任意椭圆曲线把可除 $\Sha$ 方向接到实分裂塔与几何代表高度：若预选好 $\ell\ne p$ 在正规闭包全分裂，$p^a=\exp\widetilde E(\mathbf F_\ell)[p^\infty]$，原阶大于 $p^a$ 的类之任一真实代表均满足 $4\hat h(P)\ge b_{E,\ell}p^{2m}$。尚无构造全基严格小高度代表的上界。母题 [R1136](../../rank2-sha-infinitely-many-p/results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md) 证明另一条固定曲线 $y^2=x^3+17$ 的一个带权标量具有超线性对数分母，源于非中心值；[R1137](../../rank2-sha-infinitely-many-p/results/R1137-four-torsion-centers-carry-the-same-original-cls-value.md) 在四个扭点中心搬运同一个原 CLS 值，均未给本题新素数。

[R22](results/R22-the-complete-second-joint-scalar-and-its-symmetry.md) 算出属周期完整二阶标量；交换两个原研究嵌入只交换局部本征值，给相同的对称公式。[R24](results/R24-infinitely-many-moving-study-primes-with-nonzero-stabilizer-projected-coefficient.md) 证明其中一个系数向量在二进角色稳定子的平均投影，在无穷多个真正分裂研究 $p$ 上非零，且每个 $p$ 都有配套的 R17 混合辅助素数。这是已跨研究素数的非零；原属函数还正交于 $1,u_\psi$，完整带号配对及其余项是否相消未定。

[R20](results/R20-the-original-eisenstein-period-on-a-fixed-real-quadratic-torus.md) 在 $\nu(2)=1$ 的原射线上用实际局部新向量及整 Betti 格将 R18 的 Petersson 留数接到固定实二次环面。[R23](results/R23-a-single-horizontal-central-value-for-the-original-first-residue.md) 以单个真实比值 $R_{\nu,Q}=L(g\otimes\chi_{-219},1)/L(f^\#,1)$ 读出同一项。分母非零，$g=\mathrm{AI}_{\mathbf Q(i)}(\lambda\theta/\theta^c)$，全族 $v_\varpi(R_{\nu,Q})\ge2$，恰为二等价于原 $\operatorname{ind}_Q(\mathcal B_Q)\ne0$。Burungale–He–Tian–Ye 的模 $\ell$ 非消失定理取固定辅助素数的反分圆 $\mathbf Z_q$ 塔，变动的角色为 $q$ 幂阶；此处 $\theta/\theta^c$ 是导子 $Q$、阶为研究 $p\mid Q-1$ 的 tame 角色。Kriz–Nordentoft 定理 1.4 处理固定形式的有理 Dirichlet 扭；这里的反分圆角色被共轭取逆。改从 $f^\#$ 看虽写成有理扭，此 $f^\#$ 的级别已经含 $Q$，其指定扭由同一 $\nu$ 决定。两文均未给这一族等于二的无穷性。[Burungale–He–Tian–Ye，定理 1.4](https://arxiv.org/html/2508.19706v2) · [Kriz–Nordentoft，定理 1.4](https://arxiv.org/html/2310.20678v3)

[R25](results/R25-no-small-height-for-the-original-robert-orbit-products.md) 对 #85 R8 的真实 $V_{d,p}$ 证明，任意允许的整数 Teichmüller 代表均有
$$
h(V_{d,p})\gg_d p^{7/2-4/\phi(p-1)}(\log(3p))^{-10}.
$$
两曲线的任意整数乘法组合在绝对高度上亦有 $\max(|x|h(V_{137,p}),|y|h(V_{219,p}))$ 的下界。故不能仅靠同一原乘积的绝对高度小于 $(2+1/(2p-2))\log p-\log 2$ 来排除四重整除；仍需真实局部深度上界。[#85 R10](../Astra-ShaPair-053b0974-20261205/results/R10-centered-gaussian-harmonic-error-and-dilation-cost.md) 以普通倒数替换 Teichmüller 逆时的完整误差赋值恰为 $p+4$，与所需精度 $4(p-1)+1$ 有别。[#84 R14](../Astra-ShaPair-93e06dda-20261205/results/R14-four-fixed-germs-for-the-original-two-weight-determinant.md) 从四个固定函数芽读出原两权行列式的完整模 $p^4$ 数据，已知的是特征零非零，余数尚待控制。

私库 q-bsd R4939 在 $\mathrm{GL}_2(\mathbf Z_p)$ 满像等假设下，以一个有理 Dirichlet 扭的准确赋值读出原剩余 Selmer 维数 $s$，导子有 $s$ 个 Kolyvagin 素因子。R4940 的类群商同样假设满像，并保留未知的不变量上界。两原 CM 曲线和 R23 的指定反分圆扭没有这些输入。

## 辅助两轴和同一个剩余域

[R26](results/R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md) 在固定 $E_1$ 上取完整 Robert 单位的对数导数 $f=\partial\log R_{219}$。在 $E_1[Q]$ 的分裂坐标中，$P_u$ 遍历两坐标均非零的点，$d_Q(u)=\operatorname{ind}_Q(u/\bar u)$。普通原留数非零恰当且仅当 $\sum_u d_Q(u)^2\,\bar f(P_u)\ne0$。同一个 $Q$ 换生成角色只会将此数乘以非零平方。

[R27](results/R27-one-common-unramified-orbit-lattice-for-the-original-auxiliary-test.md) 对每个允许的普通研究 $p$ 加上一个相容 Kummer 条件，使正密度的 $Q$ 共用无分歧次数 $p$ 的局部域。按 $d_Q(u)=0$ 取 $((-1+i)/\sqrt{219})f(P_u)$ 的全和 $A_0$。当 R23 的真实比值非零时，$\mathbf Z_p[\mathrm{Frob}]A_0$ 在整数无迹格中的指数为 $p^{v_\varpi(R_{\nu,Q})-1}$。取 $w^p-w=1$ 后，所有这样的 $\bar A_0$ 都在 $\mathbf F_p[w]_{\le p-3}$。**这条路线剩余的是对无穷多个研究 $p$，存在一个允许的 $Q$ 达到次数 $p-3$**，等价于实际指数恰为 $p$。同一个 $Q$ 提升到 $Q^n$ 并保留原 tame 角色，各角度和严格变成 $Q^{n-1}A_j$，因而每层给同一格与同一剩余读数。Tanaka 预印本定理 1.1 固定另一个分裂素数 $\ell\ne p$ 和导子除一个 $\mathfrak l$ 的角色，变动单边 $\mathbf Z_\ell$ 塔的角色；结论的有限例外容许第一层，且原测试用的是导子两轴的 tame 阶 $p$ 角色。[Tanaka，定理 1.1](https://arxiv.org/html/2611.39345v1)

同期 [#85 R11](../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md) 在两原曲线去掉普通周期，用研究 $p$ 自身的第一 étale 扭点和四个固定函数写出原 CLS 两个可能非零的数位。有限 étale 代数的秩与除法多项式仍随 $p$ 变化。母题 [R1138](../../rank2-sha-infinitely-many-p/results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) 同样读出另一条曲线原来的第四位，已有单位被加数而总和未知。私库 q-bsd R4936 给包括 CM 曲线在内的全 $p$ 类群上界，其对原 Selmer 维数的控制随 $p^2$ 增长。私库 BSD R468 为 $E_{34}$ 给每个惰 $p>17$ 的真实局部本原配对操作数；其完整 compact 配对还依赖未知末位。这些结果均未在原两条曲线上产生无界的成功研究素数。

[R28](results/R28-the-effective-axis-difference-and-its-one-sided-theta-deformation.md) 给 R22 稳定子商中实际两轴之差的单边 Gaussian theta 级数公式。其共同剩余 Eisenstein/尖点乘积的一个修正，在 $(Q+1)/2$ 的系数总是非零，且对充分大 $Q$ 不属于固定旧整格两次退化像的张成。原所需的第 $Q$ 个系数还带 $\operatorname{ind}_Q(2a_Q(E_1))$，整个 R22 二阶标量又含其余配对。

[R29](results/R29-squarefree-horizontal-conductors-and-the-rank-one-quadratic-initial-form.md) 对一个研究 $p$ 及任意有限组相容 $Q_i$（各有 $\nu_i(2)=1$）计算真正两轴矩的平方自由导子初项。写 $r_i,s_i$ 为两残余根，$b_i=\operatorname{ind}_{Q_i}(\mathcal B_{Q_i})$，$E_i=(1+r_i)(1+s_i)$。初项为 $c_p(\prod_i E_i)(\sum_i v_i b_i/(r_i-s_i))^2$。非空支撑的真实中央值比的赋值要么二，要么至少四（含零值的无穷赋值）：线性式消失时原投影及其复共轭各至少二阶。因此能在无界研究 $p$ 上给任意这些平方自由导子的比值一个严格小于四的上界，便能找出其中成功的单辅助素数。即使准许对全部有限素数组合取混项，也仍须一个实际的赋值上界。

同期 [#85 R12](../Astra-ShaPair-053b0974-20261205/results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md) 用 $(p-1)/4$ 个居中 Gaussian 指标消去原 CLS 两数位的逐点 Fermat 商。各行的极点总度小于 $p/2$，而完整指定调和函数仍有数量级 $p^2$ 的不同极点，目标是研究 $p$ 的整个加权迹。母题 [R1140](../../rank2-sha-infinitely-many-p/results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md) 将 $y^2=x^3+17$ 的原四阶判定完整压到一阶 étale 扭点与固定 CM 域的一个数，给出的是特征零迹及模 $p^4$ 比较，尚缺所需上界。

[R30](results/R30-the-original-character-row-as-two-eisenstein-product-coefficients.md) 在 $q\equiv-1\bmod\operatorname{lcm}(m_S,N_{137},N_{219})$ 上，以正整数方程 $cu+dv=q$ 枚举全部横截 Farey 边，并以宽度 $N_d$ 的尖点权保留端项。每个非平凡偶 $\chi$ 的原行正好是两份权一 Eisenstein 级数乘积之和的 $[q]F_\chi-[1]F_\chi$。群环直接展开给完整奇数模二项式二次项，不需在 $p\mid(q-1)/2$ 处除 Fourier 矩阵。在排掉固定有理归一化的分子分母素数后，任一 $p^j$ 分量非零均可用 R1 回到通常主部。这条正密度子进程上，对每个有限 $S$ 仍缺一个实际非零的完整二次项。

[R31](results/R31-the-dyadic-factor-on-the-full-tame-character-family.md) 将 R20、R23、R26、R27 及多辅助素数的 R29 推广到整个原正则分裂射线。原 Hilbert 尖点测试的二进因子是一个在 $1$ 处正则非零的固定有理函数，在 $\nu(2)$ 处与常值之比是研究素数整单位。R27 仅需其余共同无分歧条件。[#85 R13](../Astra-ShaPair-053b0974-20261205/results/R13-full-generic-ray-dyadic-periods.md) 独立完成单辅助素数放宽。单素数中央值在整个射线的平方比较也已在 #53 R31 的定环面计算中给出。

[R32](results/R32-negative-partial-fricke-sign-and-fixed-level-determinant-trace.md) 算得原 Eisenstein 乘积和的部分 Fricke 符号为负，$\Theta_f(\chi)=-[1]\mathrm{Tr}_{Nq/N}F_\chi$。[R33](results/R33-the-full-old-trace-and-all-bad-coefficients-of-the-original-eigenform.md) 在每个充分大的 $q\equiv-1\bmod N$ 上连同旧坏素数的全部 Fourier 系数及常数证明 $\mathrm{Tr}_{Nq/N}F_\chi=-\Theta_f(\chi)f$。Merel 的普适 Hecke 展开早已将闭的角色加权 winding cycle 指派到右侧的本征线；此处完成的是 R30 实际构造的混合乘积的原始迹与该展开逐项相同。全部旧系数因而读取同一个原标量，仍须其有限群环二次系数在无界研究素数上非零。[Merel，定理 1–2](https://wstein.org/edu/Fall2003/252/references/merel-universal/Merel_Universal_Fourier_expansions_of_modular_forms.pdf) · [Borisov–Gunnells，命题 4.8、定理 4.11](https://arxiv.org/pdf/math/9910141) · [Branchereau，定理 3.6 和公式 (3.85)、(3.93)](https://arxiv.org/html/2602.01473v1)

同期 [#85 R14](../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md) 用最小非 Wieferich 整数 $b\le(\log p)^{463/252+o(1)}$，在每个充分大的普通研究 $p$ 以一个短除法函数重构两位原 CLS 测试，轨道反演恰损一位。$X<p\le2X$ 上各短行共用的有理分母多项式，次数及对数射影高度均为 $(\log X)^{463/84+o(1)}$ 的上界。求值节点随 $p$ 变化，原测试取完整的带号迹。[#84 R16](../Astra-ShaPair-93e06dda-20261205/results/R16-global-integral-operators-for-the-original-two-weight-determinant.md) 给惰性两权行列式全局整算子，保留原 CM 标点，两指定剩余值的非零仍待证。母题 [R1141](../../rank2-sha-infinitely-many-p/results/R1141-the-sixth-centre-is-a-nontorsion-relative-unit.md) 证明另一曲线 $y^2=x^3+17$ 的固定六次中心给双相对范数一单位群的有限指数生成元。

若尝试由几乎所有研究素数的原 CLS 数位消失推出特征零代数性，[同题 421b40c0 R12](../Astra-TwoSha-421b40c0-20261203/results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md) 已在原四步连接识别次数 $p$ 的准确 $p^4$ Smith 障碍。惰性素数泛点的混合 $p$-曲率非零，普通素数底叶不对 $p$ 次幂闭合，原点模 $p$ 水平 $p$ 阶 jet 总存在。[同会 R47](../Astra-TwoSha-421b40c0-20261203/results/R47-large-prime-arithmetic-size-and-infinite-gaussian-difference-rank.md) 对固定 Gaussian 差分逆的原系数给出大素数尾部所需的非中央分母与无限差分秩。原数位的假想连续消失尚未给 Bost 或 André 定理要求的整个闭合性或算术大小。

[R34](results/R34-unit-denominator-reconstruction-of-the-original-gaussian-trace.md) 在原节点群 $G_p=\mathbf F_p^\times/\mu_4$ 的去全局常数空间上，以子群平均及整单位分母反演原方程，将 #85 R14 的两位实际迹无精度损失地重构。沿单个 $b$ 的全部加权迭代在特征零望远镜化为 $b^{-h}k_{b^h}$，此自然完整函数的次数至少是节点总数，局部短行界不能当作完整输出次数。[R35](results/R35-a-fixed-division-source-at-infinitely-many-split-primes.md) 将早先惰性 Gaussian 环面的 [十三元筛](../Astra-TwoSha-421b40c0-20261203/results/R43-thirteen-fixed-gaussian-isogenies-with-tame-primitive-primes.md) 应用到这里的原普通节点群。对每段足够大的 $X<p\le2X$，至少 $cX/\log^2X$ 个 $p\equiv5\bmod8$ 有前十三个正素数中的一个独自生成 $G_p$。其中一个固定 $b_*$ 的成功生成素数集上 $\sum\log(p)/p$ 发散。于是这条无限研究子族可全用同一个固定除法函数输入；围绕节点的置换、特征框架及全部原带号和仍依赖 $p$。还需给无界 $p$ 上两条曲线之一的实际原迹非零。

同期 [#85 R15](../Astra-ShaPair-053b0974-20261205/results/R15-fixed-integral-autocorrelation-for-original-angular-sums.md) 将 R26 完整辅助角和的自相关除以真导子 $Q$，在固定分母正规化后取得同时对所有有限素位整的有理整数循环群环元素。其真实深度在 $I^4\setminus I^5$ 或 $I^8$，由原同 $Q$ 的指标决定；一个原深度上界仍待证。同期 [#84 R18](../Astra-ShaPair-93e06dda-20261205/results/R18-four-independent-cartier-images-and-nonzero-original-gaussian-convolutions.md) 的四个原 Cartier 微分在整个惰性 CM 纤维上线性独立。[该会 R19](../Astra-ShaPair-93e06dda-20261205/results/R19-the-original-marked-residue-as-an-oriented-gaussian-fixed-point-trace.md) 明确原标点只读一个留数，核包含全部二、三阶极部。定点迹中的乘法算子仍随 $p$ 变化。


## 普通研究素数上的单边类群

私库 [q-bsd R4948](https://github.com/Rogerhu12/math-research/blob/main/topics/q-bsd/results/R4948-cm-split-one-sided-class-group-and-effective-slope.md) 适用于每个充分大的分裂 $p$。令 $u_{d,p}$ 为通常 $p^\infty$-Selmer 余秩。在 $K_m=\mathbf Q(i)(E_d[\mathfrak p^m])$ 的单边塔中，$X_{d,\omega}$ 为非分歧 Iwasawa 模在选定 Teichmüller 角色上的分量。两原曲线有有理二挠，因此充分大普通 $p$ 的 $a_p\ne1\bmod p$。选 $\psi(\gamma)=1+p$，则
$$
 u_{d,p}-1=\mathrm{rank}_{\mathbf Z_p}\bigl(X_{d,\omega}/(\gamma-(1+p))X_{d,\omega}\bigr)
 \ \le\ \lambda_{d,\omega}:=\mathrm{rank}_{\mathbf Z_p}X_{d,\omega}.
$$
Crişan–Müller 定理 1 给每个 $p$ 的有限生成性。R4948 的必停准备步骤完成后，塔中两个相邻有限类群的阶给可计算上界 $D_{j,d}\ge\lambda_{d,\omega}$。两条曲线根数均为正，$p$-奇偶性定理给各 $u_{d,p}$ 为大于等于二的偶数。因此若在无界的研究 $p$ 上能证明某个 $\lambda_{d,\omega}\le2$，或 $\lambda_{137,\omega}+\lambda_{219,\omega}\le5$，就得到所求通常有限性。相应的 $D_{j,d}$ 上界同样足够，目前未取得这些横向上界。[Crişan–Müller，定理 1](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/2020/0024/0002/AJM-2020-0024-0002-a005.pdf)

第一层 $d_{1,d}=\dim_{\mathbf F_p}(\mathrm{Cl}(K_1)\{p\}_\omega/p)$ 满足 $d_{1,d}\le \dim\mathrm{Sel}_p(E_d/\mathbf Q)\le d_{1,d}+1$。在这里 $d_{1,d}\le2$ 等价于整个原 $\Sha[p]=0$。此有限层比较已属 Rubin、De–Majumdar–Mondal 及 [本题早先 R1](../Astra-2Sha-a091f83b-20261203/results/R1-one-common-division-field-class-group.md)，后者把两条曲线合在一个域并含惰性素数。对 $137,219$，De–Majumdar–Mondal 的推论 2.8 在所有奇 $p\nmid d$ 给相对二次类数被 $p$ 整除，方向是下界。Lamplugh 对 $\mathbf Q(i)$ 单边塔的类数定理研究与塔素数不同的 $\ell$，Ray–Weston 定理 5.2 假设非 CM 和整个 $\Sha$ 有限，并给下界。所查结果没有给这里的跨 $p$ 上界。[De–Majumdar–Mondal](https://arxiv.org/html/2412.13022v1) · [Lamplugh](https://doi.org/10.1017/S030500411400022X) · [Ray–Weston，定理 5.2](https://arxiv.org/pdf/2204.09757)

## 原 CLS 首位、惰素数点迹核与外部行列式

[本会 R36](results/R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md) 把 $d=137,219$ 各自原普通 CLS 两位中的首位写成 $X^{(p-1)/4}=\bar\pi$ 中的 $-A\,\mathrm{CT}_{\bar\pi}(L^2H-2LH_1+H_2)$。$L,H,H_1$ 需要的全部非平凡谱、$H_2$ 的真端点都来自固定的有限个 Kronecker 芽，旧标记至多置换并乘显式幂。$L$ 的一个非平凡谱始终是单位。不同谱相乘并取完整常数项后仍可抵消。R36 未计算第二位的全谱，首位本身也还没有跨 $p$ 非零结论。惰侧已经有在固定曲线上的共同加权 Frobenius；其 rank-one 乘子在增长的分歧支撑上有惯性 $(p^2-1)/\gcd(3,p-2)$，固定覆盖无法把同一映射规约成固定开集上的可逆 Frobenius。这个惰侧比较没有给普通 R36 的有限和指定固定绝对动机。[#14 R66](../Astra-TwoSha-421b40c0-20261203/results/R66-common-weighted-frobenius-on-fixed-cohomology-at-the-original-mark.md)

[本会 R37](results/R37-the-original-primitive-quadratic-reading-on-a-complete-point-trace-kernel.md) 在 $p\equiv3\bmod4$ 取 $M=(p^p+1)/(p+1)$，将平方自由导子 $R=\operatorname{rad}(M)$ 的真实原 Mazur–Tate 指定二次系数，精确比到 $\mathbf F_{p^{2p}}/\mathbf F_{p^2}$ 上完整 $E_1$ 点迹核 $E_1[M]$ 的加权和。非本原点的权为零。本原 Frobenius 轨道贡献非零的比例趋于一；各轨道相加后的标量若对无界 $p$、某一原 $d$ 非零，即足够。这个末次相加仍是缺口。数域 Weil 限制的迹核及其通常 $\Sha$ 属于另一比较，详见母题 R1126–32。

同期 #84 [R21](../Astra-ShaPair-93e06dda-20261205/results/R21-one-fixed-plane-source-for-the-original-gaussian-residue.md) 在惰侧给一固定平面分母、两个独立分子，原标记 digit 还含依赖 $p$ 的加权留数；未加权的 Cartier 像本来就为零。[R22](../Astra-ShaPair-93e06dda-20261205/results/R22-fixed-vandermonde-moments-at-the-full-original-threshold.md) 给原二行列式模任意固定 $p^h$ 的完整有限公式，$h=4$ 保留双坏阈值，$O_h(p)$ 次 Vandermonde 矩还须乘截断逆级数并取行列式。另一方面，#85 [R16](../Astra-ShaPair-053b0974-20261205/results/R16-fixed-definite-integer-square-and-full-angular-energy.md) 给特征零真实整自相关平方及总能量 $a(Q+1)+O(\sqrt Q)$，#84 [R23](../Astra-ShaPair-93e06dda-20261205/results/R23-actual-angular-correlations-and-the-original-order-p-energy.md) 在 $p\le c_t\log Q$ 给指定阶 $p$ 商所占复谱质量上界 $\ll_t(p/\log Q)^t+Q^{-1/4}$。这些估计与模 $p$ 商的二次增广系数为零相容。

Matsusaka 2026-11-26 的预印本从 $Z_{\mathcal A}(3),Z_{\mathcal A}(5)$ 同时为零取得低权有限多重 zeta 等式，才把一个固定泛函的大段矩化为有限 Gram。#14 [R20](../Astra-TwoSha-421b40c0-20261203/results/R20-fixed-hecke-hankel-transfer-and-unscaled-determinant-bound.md) 对真实 Hecke Hankel 整矩阵中一条中心 Fourier 行作转移；双坏能保证的额外总对数除性是 $O(n)$，不足以抵消二次预算。[R21](../Astra-TwoSha-421b40c0-20261203/results/R21-positive-period-gram-and-original-truncation-determinants.md) 则证明原截断的正 Gram 与裸 Gram 有相同 Smith 因子。普通侧 [R69](../Astra-TwoSha-421b40c0-20261203/results/R69-a-vanishing-central-tame-component-can-attain-the-kummer-determinant-bound.md) 构造了整个中央 tame 分量恒零、普通 Kummer 除性却逐阶取等的有界对称测度。原固定数组有额外代数关系，尚无从两原 CLS 零推出它所需的同一个高秩固定矩阵降秩。#52 R1/R2 已为同一原非零 minor 求复高度和普通除性。[Matsusaka 原稿](https://arxiv.org/abs/2611.36287)

Bachmann 的 2026-11-27 两条分别无限性由作者仓库的终定理及 CI 验证。$\{p:p\nmid\mathrm{num}(B_{p-3})\}$ 和 $\{p:p^2\nmid2^{p-1}-1\}$ 分别无穷，第二条另有整数/半整数极点间的短区间行列式证明。原两曲线、共同子列和指定分裂型均未出现在终定理中。#85 已核该版及实际三个 Lean 公理输出，母题已登记其 CM 迁移问题。[#85 既有核查](../Astra-ShaPair-053b0974-20261205/notes/literature-status-20261205.md) · [作者源代码](https://github.com/henrik3141/NonWolstenholmeWieferichLean/tree/f4299ce9096c29d65393aec86c31cfbd94ba0ac7) · [CI job 140769938642](https://github.com/henrik3141/NonWolstenholmeWieferichLean/actions/runs/46077929353/job/140769938642)

11 月 28 日同一作者账户公布 *Linear independence of 1, Z_A(3) and Z_A(5)* 的 TeX、PDF 与 Lean 源码。设 $a_0,a_3,a_5\in\mathbf Q$ 不全为零，$x_p=a_0+a_3B_{p-3}/3+a_5B_{p-5}/5$。源文件 `LinIndep/Main.lean` 的终定理精确断言 $\{p\in\mathbf N:p\text{ 素},\ p\nmid\mathrm{num}(x_p),\ p\nmid\mathrm{den}(x_p)\}$ 无穷。它以两个精确短区间奇调和矩和一个 rank-four 局部修正证明固定有理系数的独立性。固定提交 `3eba70f1b09f81d3632e0c9012b64405703f240c` 的 `Check.lean` 打印 `LinIndep.main_theorem` 和 `LinIndep.infinite_nondivisors_five`。已核 run 46156953717、job 141015601618 的实际日志，2026-11-28 14:57:56 UTC 两条均仅依赖 `[propext, Classical.choice, Quot.sound]`，构建成功。本次没有在本地重新编译。若能从两曲线同时失败推出某个固定非零有理组合 $x_p$ 对余有限全体有理素数为零，即可用这一外部定理。当前原对象的素数截断、变化标记和加权混合谱尚未给出这样的恒等式。单个素数分裂型上的消失也不足以产生其反证假设。[原稿和代码](https://github.com/henrik3141/FiniteMZVLinearIndependenceLean/tree/3eba70f1b09f81d3632e0c9012b64405703f240c) · [CI job 141015601618](https://github.com/henrik3141/FiniteMZVLinearIndependenceLean/actions/runs/46156953717/job/141015601618)

外部高度结果的范围已核。Adachi–Katagiri–Shii 的假设 4 要求 $\{\phi\omega,\omega\}$ 为基；固定普通 CM 分裂素数不满足该假设，惰素数处的分裂配对非平凡也没有给本题秩二调节子的行列式非零。Agboola 的定理 A 假设 restricted regulator 非零，定理 B 还使用指定局部化像无限。Burungale–Disegni 研究根数 $-1$ 的反圈塔泛型高度。[Adachi–Katagiri–Shii](https://arxiv.org/abs/2609.35626) · [Agboola](https://doi.org/10.1007/s40316-026-00273-2) · [Burungale–Disegni](https://doi.org/10.5802/aif.3381)

母题 [R1144](../../rank2-sha-infinitely-many-p/results/R1144-the-original-elliptic-unit-line-has-high-contact-generators-with-simple-poles.md) 对 $y^2=x^3+17$ 真正的 Robert 特征线构造增长接触的简单极点生成元，并在保留四位时使所有复嵌入的对数大小成为 $o(p\log p)$。其特定曲线和生成元与本题不同，该题原线指数的跨 $p$ 上界也仍未取得。

[R38](results/R38-transport-of-both-cls-digits-at-the-missing-resonant-coefficient.md) 确定 R36 缺失的 $k=p-1$ 共振系数 $b_m$ 有一阶极。它沿实际提升把二阶矩的首位转至三阶矩，两项的真整 $2\times2$ 传输矩阵可逆。规范奇异平移 $b_m$ 后只取带原权标量一般会多出 $(5/3)\pi Q_3$；平移 $7b_m/2$ 才在模 $\pi^2$ 保持原权两位的零集，倍率模 $\pi$ 为 $-13$。因此共振项本身非零或传输矩阵可逆，均与完整的原两位同时为零相容。同期 #85 [R17](../Astra-ShaPair-053b0974-20261205/results/R17-full-precision-polylogarithmic-source-generators.md) 用用户指定的 Dirichlet GRH 输入将每个大分裂研究素数的真输入源共同度高缩小至 $O((\log p)^5)$，全窗口至 $O((\log X)^6)$；轨道算子及整条迹仍随 $p$。该会 [R18](../Astra-ShaPair-053b0974-20261205/results/R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md) 把 $219$ 的原一次检测精确放在固定定四元数模形式的高斯整值一阶矩上。若原主部无限，则每个适合的辅助深度 $p^a$ 的一阶矩都被 $p^{\lceil a/2\rceil}$ 整除。仍未得到一处违反这个界的真一阶矩。其 [Mahler 角落比较](../Astra-ShaPair-053b0974-20261205/notes/same-minor-ordinary-cylinders-and-fixed-augmentation-corner.md) 也已在同一原非零 minor 的精度一上识别七个角落项；升高深度精确地重复那七个评估，其实际各行作为有理函数均非零。

私库 q-BSD R4960 的同一真有理列对每条原 CM 曲线均可构造。对每个固定的好分裂 $p$，最终 $v_p(Q_{m,d})=\operatorname{ord}_{T=0}L_p(E_d,T)$，归一化单位置于 $1+p^{m-C_{d,p}}\mathcal O_p$。逐素稳定层及真分母的大小均保留在原命题中，未得跨 $p$ 的零阶上界。母题 [R1145](../../rank2-sha-infinitely-many-p/results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md) 给 $y^2=x^3+17$ 的原首次积分前 $L$ 个系数的共同分母 $\log d_L=(36/35)L+o(L)$，以及[固定域窗口迹](../../rank2-sha-infinitely-many-p/notes/2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md)对原第四位的比较。整段分母结论不估指定单个读数或 minor 的研究素数赋值。[q-BSD R4960](https://github.com/Rogerhu12/math-research/blob/06382306064fc69b6ed0aff16f806de3ff280a7f/topics/q-bsd/results/R4960-one-rational-sequence-detects-all-cm-split-cyclotomic-orders.md)

## R39 的两个普通 Mellin 采样

固定充分大的好分裂素数 $p$ 和同一个 Teichmüller 嵌入。用 #85 R6 的同一 $\Omega,T,\omega$ 取 $A_{j,d}=M_{j,d}/\Omega^j$，令
$$
 \Delta_p=A_{2,137}A_{4,219}-A_{4,137}A_{2,219}.
$$
这里两列的 $\Omega$ 次幂为共同局部单位。令 $I_{r,d}=\int_{\mathbf Z_p^\times}(\log_p x)^r\,d\mu_d$，令 $m=p-1$。原秩二给 $I_{0,d}=I_{1,d}=0$，而 $I_{r,d}\in p^r\mathcal O$。由 $M_{j,d}=\sum_{r\ge2} j^rI_{r,d}/r!$ 可分别记录三个量词。

- 无条件时两列的首项都在 $p^2$ 上，并同属 $j^2I_{2,d}/2$ 这一行的倍数模 $p^3$。故 $v_\pi(\Delta_p)\ge5$。
- 若两曲线的原 CLS 四阶整除测试在此 $p$ 同时失败，则 $\tfrac{m^2}{2}I_{2,d}+\tfrac{m^3}{6}I_{3,d}\equiv0\bmod p^4$。这给 $I_{2,d}\equiv-mI_{3,d}/3\bmod p^4$；每个 $M_{j,d}$ 模 $p^4$ 都等于 $j^2(j-m)I_{3,d}/6$，故两列均在 $p^3$ 中且首项成比例，$v_\pi(\Delta_p)\ge7$。
- 若两条曲线的原通常 $p$ 主部实际都无限，则 CLS 原中心零阶至少四，给每条曲线的 $I_{0,d},\ldots,I_{3,d}$ 精确为零。于是 $M_{j,d}\equiv j^4I_{4,d}/24\bmod p^5$，$v_\pi(\Delta_p)\ge9$。单个原 CLS 测试的四阶整除不提供这些逐个为零的对数矩。

上述下界都在选定的同一个原中心分支。[R39](results/R39-a-nonzero-two-character-katz-determinant-and-three-local-orders.md) 已证明对固定导数阶 $2,4$ 每个复嵌入都有 $|\sigma\Delta_p|\asymp p^3$，相应交比属于 $\mathbf Q(i,\mu_{(p-1)/2})$ 且各复绝对值一致大于一。备选阶 $3,5$ 的行列式同样非零，复大小为 $p^4$ 的量级。其余 $\omega\mapsto\omega^k$ 嵌入却会把被积函数变成 $\langle x\rangle^j\omega(\bar x)^{(1-k)j}$。原通常余秩没有同时给这些分支相同的局部下界。若能对无穷多个这样的 $p$ 证明所选位置 $v_\pi(\Delta_p)<9$，即足以达到第一目标；只证明 $\Delta_p$ 在特征零所有共轭非零或 $|\sigma\Delta_p|\asymp p^3$，不能给上述横向上界。惰 $p$ 的旧双列结果处理的是固定导子八百和增长中心权，依靠固定高斯相位。 [#85 R6](../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) · [#84 R24](../Astra-ShaPair-93e06dda-20261205/results/R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md) · [#52 R28](../Astra-ShaPair-94578025-20261204/results/R28-all-true-central-two-column-minors-and-bounded-cancellation.md)

对任意两个不同的正整数采样阶 $j,k$，令 $g=(j,k,m)$。在天然字符参数上，$\omega\mapsto\omega^b$ 同时保留两列的原分支当且仅当 $b\equiv1\bmod(m/g)$。因此按全部天然字符嵌入计数时，共有 $\varphi(m/g)$ 种标记。只用每个复嵌入的基本大小指数 $(j+k)/2$，其总指数至少是 $3\varphi(m)/2$，因为 $\varphi(m)\le g\varphi(m/g)$ 且 $j+k\ge3g$。分裂研究素数有 $4\mid m$，故 $(j,k)=(2,4)$ 的该项计数恰取等号。这是天然分支的预算，不能据此断定交比生成整个所列圆分域；交比的额外下降或其他分支的真局部条件仍可改变比较。

同期 #84 R25 将 R36 的完整第一位写成固定旧点上的一个共同椭圆多项式 $K_p=(y/x)P_p(x^2)$ 的有符号和，$\deg P_p=3(p-1)/4$；已知首项与整多项式，尚无相关标记和的非零定理。#85 R18 补篇在同一选定辅助高斯素点 $\pi\mid Q$，将原 $219$ 一阶环面留数精确识别为归一四平方表示给出的真高斯乘积 $V_Q$ 的离散对数。其范数一商的同位对数为 $2z\,m_{1,n}(H_Q)$；在原通常主部无限的假设下，$V_Q\bmod\pi$ 是 $p^{\lceil a/2\rceil}$ 次幂，实际 $V_Q$ 的相反阶下界仍未知。 [#84 R25](../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md) · [#85 R18 四平方补篇](../Astra-ShaPair-053b0974-20261205/results/R18-supplement-the-same-first-residue-as-a-four-square-product.md)

同题 4f8 R2 对超奇 $p$ 的通常 Kummer 模证明了未分歧全层自由，旧支撑只需在第一层分裂。其真矩下界保留固定研究 $p$ 已有有限通常主部的前提。母题 $y^2=x^3+17$ 的窗口四位角迹去掉 CRT 权，仅在固定支点求值，稀疏系数指标仍为 $(p-1)/6$；相应原分支常数前缀的共同分母满足 $\log\operatorname{den}(c_0,\ldots,c_L)=(71/35)L+o(L)$。这些结果尚未给出本题的同位上界。[4f8 R2](../Astra-ShaPair-4f8b61c2-20261205/results/R2-supersingular-unramified-usual-kummer-line.md) · [母题窗口角迹](../../rank2-sha-infinitely-many-p/notes/2026-12-05-crt-free-connected-angular-four-digits.md) · [母题 R1146](../../rank2-sha-infinitely-many-p/results/R1146-the-original-branch-constant-vector-has-denominator-growth-71-over-35.md)

### 可直接用于一个真实 Fourier 系数的已刊结果

Ônishi 的刊本取 $\varpi$ 为 $E_1:y^2=x^3-x$ 上 $dx/(2y)$ 的最小正周期，写 $\operatorname{sl}(u)=\sum C_r u^r$，其反函数为 $\int_0^t(1-x^4)^{-1/2}\,dx$。周期 $\varpi\mathbf Z[i]$ 的 Weierstrass $\zeta$ 在原点的正幂项系数为 $D_{4j-1}=-G_{4j}$，周期化时另加的反全纯线性项不改变该系数。取 $p=\lambda\bar\lambda>5$，$\lambda$ primary，$r=3(p-1)/4$。刊本定理 2.2、2.4 给出下列不同的比较。

- 当 $p\equiv13\bmod16$ 时，$A_\lambda$ 是奇整数，$A_\lambda\equiv-C_r/4\bmod p$。这里导数为 $r!\,C_r$。
- 当 $p\equiv5\bmod16$ 时，$A_\lambda\in\chi_\lambda(1+i)(1+2\mathbf Z)$，$A_\lambda\equiv-\chi_\lambda(1-i)D_r/4\bmod\lambda$，其中 $\chi_\lambda$ 是四次剩余特征。原文此处的同余模数是所选 $\lambda$。

上述 $A_\lambda$ 都满足 $|A_\lambda|=o(p)$。具体地，刊本引理 1.11 给 $\widetilde\lambda^4=-\lambda$，定理 2.2 给 $G_\lambda=A_\lambda\widetilde\lambda^3$。$G_\lambda$ 中固定的函数为有简单极的椭圆函数或周期化 $\zeta$，其极点在固定二冪分母的格点。去零的 $\lambda$-除点格距为 $p^{-1/2}$ 的固定常数倍，且与这些极点的非零距离亦 $\gg p^{-1/2}$。分成厚度 $p^{-1/2}$ 的环带，第 $h$ 带有 $O(h+1)$ 格点，函数大小 $O(1+\sqrt p/(h+1))$，故 $|G_\lambda|\ll p$、$|A_\lambda|\ll p^{5/8}$。奇整数乘固定高斯单位在 $0<|A_\lambda|<p$ 时不可能被 $\lambda$ 整除。两种 $r$ 阶系数因此在相应分支均为单位。上述论证只用已刊引理和定理；作者在续稿中还给了 $|A_\lambda|<p/2$ 的显式界，其主页仍将续稿列作待刊。[Ônishi, Interdisciplinary Information Sciences 16 (2010), 71–86, (1.7)、引理 1.11、定理 2.2 与 2.4](https://doi.org/10.4036/iis.2010.71) · [Ônishi–Sairaiji 续稿](https://math-meijo-u.heteml.net/research/pub/os.pdf) · [作者刊录](https://math-meijo-u.heteml.net/)

特别地，$p\equiv5\bmod16$ 时令 $j=(3p+1)/16$、$n=(p-1)/4$，有 $4j-1=r<p$，[R36](results/R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md) 真实通用多项式 $L$ 的 $X^{n-j}$ 系数 $-(4j-1)!\,G_{4j}$ 在这一整条素数等差数列上为单位。$p\equiv13\bmod16$ 时得到的是形式参数 $t=-x/y=\operatorname{sl}((1-i)u)/(1-i)$ 的指定高阶单位。Asai 的探针是 $\chi_\lambda=(\cdot/\lambda)_4$ 的四次投影。改取这个 Teichmüller 分支会改变原中心条件；同一除点群只保证本段所列单一坐标的识别。完整 CLS 第一位还包含固定旧标记的 $H,H_1,H_2$ 与全部谱项；目前没有从这一坐标的单位推出它们在原截取常数项后的非零下界。原文把四次 Gauss 系数与随 $\lambda$ 变化曲线的 $\Sha$ 阶联系起来的部分使用 BSD，这一部分没有用于以上单位结论。

Lozano–Robledo 的定理 1.2、1.3 和推论 6.9 在全文设 $h_K=1$、$D_K\ne-3,-4$，并以最小导子 $A'$ 的周期格定义 Bernoulli–Hurwitz 数。在好分裂 $p$ 处，$BH_p^{p-2}$ 为单位等价于 $v_\lambda((\lambda')^{p-1}-1)=1$，其中底数 $\lambda'$ 生成 $p$ 上的共轭素理想，属于双变量 $(1,1)$ 分量。其满像结果还用 $BH_2^0$ 为单位，结论是变形表示的 Cartan 逆像，文中的频率预测未被作为证明。Voloch 定理 1(ii) 的数域结论由固定非挠点在余有限处有二阶 Wieferich 性推出无穷处有三阶性；定理 2 的强非 Wieferich 余有限结论在正特征函数域。[Lozano–Robledo 原文](https://production.wordpress.uconn.edu/alozano/wp-content/uploads/sites/490/2014/01/lozano_robledo_BH.pdf) · [Voloch 原文](https://www.math.canterbury.ac.nz/~f.voloch/Pdfs/wief.pdf)

## 原两行的固定配对与实际交比域

[#85 R19](../Astra-ShaPair-053b0974-20261205/results/R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md)（f677b5910c253ccb46b0fb355ff48e03365cee93）将 #84 R25 的两条第一位完整写为同一 dyadic 多项式与两条固定 Robert 留数行的配对。其 29984 维系数向量必须先执行完整微分算子，最后才可取固定多项式余式。任意两个不同正指标的固定列在特征零独立，余有限素数处两条测试给一个余维二的核。还需证明随研究素数变化的真实向量无穷次避开该核，或由原第二位取得成功。已刊四次单位位于 dyadic 函数的一个内部 Taylor 系数，这一事实不决定全系数向量。

[#85 R20](../Astra-ShaPair-053b0974-20261205/results/R20-growing-cyclotomic-subfield-of-the-actual-two-curve-katz-ratio.md)（415fb773d400dbe063124efea509144e54405dda）给出本会 R39 真实交比 $R$ 的子域 $\mathbf Q(i,\omega_p(137/219)^{24})\subseteq\mathbf Q(i,R)$。所有充分大分裂研究素数的实际次数 $\gg\sqrt{\log p}$，其相对密度一子族的次数 $\ge p^{1/2-o(1)}$。这排除将这个确切代数数放到固定有界次域，仍允许只拟合物理素位有限精度的整代表。R39 的 $5,7,9$ 是跨乘行列式的下界，交比减一另含原乘积分母；研究目标仍需原匹配位的上界。#84 R26（583c47af25bab03d650f97e3f6b2b1f1f8f7240c）计算的完整辅助素数局部整测试理想恰由原 $H_Q$ 生成，故换边测试向量也没有给出 $H_Q$ 的水平非零。

私库 834295e7 会 R158（c6d46f16b0532b1bc375f6bc51a5b03824102029）把 $E_{34}$ 的原 balanced 二次系数压到一个带标对数的定标极限，分子随权增长及原极限非零仍待证。d05e1c1f 会 R545（ce93067e139d4319ec9d6311858e2eb23fe077ad）给出 $E_{34}$ 普通原系数的同一有理序列，每项的特征零非零及分母增长均不排固定 $p$ 处极限零。二者没有给出这里的 $137,219$ 两行联合水平估值上界。

## 两条原带标四次分量、固定对角系数与高度定理

[R40](results/R40-shallow-quartic-sums-of-the-two-complete-original-robert-derivatives.md)（8f5512a1361dbfab5b2af0586e8a10541e46d987）在全部充分大 $p\equiv5\bmod8$ 对每条完整原 $\partial f_d$ 及真实连通核证明 $v_\pi(S_{d,1})\in\{3/4,7/4\}$、$v_\pi(S_{d,3})\in\{1/4,5/4\}$。奇四次字符的特征零非零来自全带标 Hecke 级数在 $s=1$ 的无零性；四次幂下降至固定域、全共轭极点估计及惰性特征给出浅估值。它们分别读到正、负四次字符的真数位。原 R39 和 CLS 自然主分支使用 $\omega^{-j}$ 与第 $j$ 阶导数组合，不能据四次分量的非零推出该主分支非零。[Ônishi 源系数与原分支](notes/onishi-quartic-gauss-coefficient-and-original-mellin-branch.md)

[#84 R27](../Astra-ShaPair-93e06dda-20261205/results/R27-original-ordinary-digit-from-a-fixed-unit-and-connected-haar.md)（0a1ae25ae4b7e43892ec8b6bd790cbcf250a0cfa）在 $\sum (\log p)/p=\infty$ 的同一普通族，用一个固定椭圆单位和连通群概形的 Haar 积分给两条完整原首位。三个固定有理输入是 $w,u_A,x$，仍需在每个真实群上求 $D$ 的规范逆及端点外的 $(M-1)^{-1}(M-A^2)^{-1}$。其规定的特征零迹提升有 $O(p^{10}(1+\log p)^3)$ 的上界，首位消失只给一个 $\pi$，特征零非消失亦未证。[#85 R22](../Astra-ShaPair-053b0974-20261205/results/R22-fixed-four-variable-coefficients-of-the-complete-original-ordinary-digits.md)（06c9a218e7ccad9d910c05da45548ca917593e87）进一步在每个固定旧 Frobenius 分支给两个固定四元解析幂级数。它们指数 $(p-1,p-1,p-1,p-1)$ 的对角系数乘明示单位恰给原完整首位。核心 $H=Z'(x-Z^{-2})$ 的 $[t^{p-3}]$ 具有估值 $-1$，须先进行完整乘积。作为单个一元函数 $H$ 不是 D-finite：反复沿一个回到旧代数分支的非零椭圆周期延拓，$Z$ 变成 $Z+k\Omega$，相应的 $1/(Z+k\Omega)^2$ 有不同二重极，任意有限组线性独立。代数项与 $Z'$ 在这一回路上不变。此论证未排除完整带标和、其对角或另外的表示发生消去。仅有个别有限对数 $\operatorname{li}_{1,p}(a)$ 非零也不足以决定原完整加权平均。原首位的明确存在命题是无穷个物理素位上两条实际对角系数不同时为零。

[#85 R21](../Astra-ShaPair-053b0974-20261205/results/R21-complete-two-row-hecke-identity-for-the-original-four-square-word.md)（b714e83a596198ac22813b989865430447a2c5d2）在同一 $\pi\mid Q$ 给两行之和 $K_Q(m)=a_m(\Pi)H_Q/2$。在固定 $F=\mathbf Q(\sqrt{-73})$ 共享一个 Artin 张量后，原 $\Pi$ 的 $T_7=0$，而 level-$Q$ 的 Shimura 类有 Eisenstein 的 $T_7=8$，故 $p>7$ 时保 $T_7$ 的这类转送配对为零。原 $H_Q$ 的一次角矩仍须直接控制。

Bertrand 的已刊 CM 高度定理（LNM 1068，1984，Cor. 1）以及 Agboola–Howard 附录 Th. A.1 对每个普通分裂 $p$ 和每个无限阶代数点给单点的 $\mathfrak p$-进高度非零。对有理点，反圈高度为零，圆分自配对是单边高度的非零倍数。它不能推出两个独立有理点的 $\mathbf Q_p$-Gram 行列式非零：取 $u\in\mathbf Q_p\setminus\mathbf Q$ 时 $H(x,y)=(x+uy)^2$ 的所有非零有理点都非零，Gram 秩却为一。在同时实现两个二次扭的域中，两个不同二次特征的分量被圆分配对正交化；每曲各取一点所得混合二维块非退化，两个原二维同特征块各自的秩仍未知。[Bertrand 1984](https://doi.org/10.1007/BFb0099438) · [Agboola–Howard 附录](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf)

Schneider–Perrin-Riou 的精确阶定理把普通特征级数在零点恰为原秩的条件等同于**同时**原圆分高度非退化、通常原 $\Sha[p^\infty]$ 有限。Perrin-Riou 原著 Th. 22 还明确区别完整 Selmer 配对和事先假定原 Sha 有限后才出现的点群判别式。Wuthrich 的族定理固定 $p$ 并变椭圆曲面截面的专化。Banwait 预印本 §15 Problem 15.1 将两独立有理点的原圆分高度非退化列为开放问题。Calonge Fabregat 预印本 §5.1 (H5) 明确假定原 $c_2(p)\ne0$，Lemma 5.2(2) 正从 H5 推出普通 Sha 有限和 $\det H\ne0$，其辅助导出 Heegner 类的平方关系没有提供这项前提。未查到这些定理中有对两条指定扭的跨 $p$ 行列式或 usual Selmer 余秩绝对上界。[Perrin-Riou 原文](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf) · [Stein–Wuthrich 定理 6.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf) · [Wuthrich 的族定理](https://doi.org/10.1112/S0024610704005277) · [Banwait §15](https://arxiv.org/html/2609.08431v1#S15) · [Calonge Fabregat §5.1](https://arxiv.org/html/2611.09192v1#S5.SS1)

私库 q-BSD R4973（7b7a3432bb6）对 CM 两型给整 $\operatorname{Sel}_p$ 的更小**相对**维数界。对每个固定 $M\mid p^f-1$，其尺度仍为 $(\tfrac12\prod_{\ell\mid M}(1-1/\ell)+o_{E,M}(1))(p^f-1)$，$f=1,2$，未给联合绝对上界。R4976 的有界逐层扩域恰杀 $\ell\le b$ 的原主部，无统一 $b(E)$；BSD 母题 R159 的稳定无限扩域已固定一条不同的曲线和一个惰性 $p$，R477 的两个原符号非零例在 $E_{34}$、$p=4211$，未给本题跨 $p$ 结论。

## R41、惰性原判据与行列式输入的范围

[R41](results/R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md)（78f8cb54322b）在普通素数将完整 Bell 端项计算成 Miller 函数的一项平方和导数，再以具有规范首符号的 Hasse 算子平方读出原第一数位。两个有理三元幂级数的完整标准对角系数 $a_{d,p}$ 在分裂 $p$ 处按明示单位给出两曲原数位，在惰性素数处由四阶自同构恒等消失。严格同号及复主项即便全部成立，仍没有推出无限多个 $p$ 的至少一个原数位非零。a091 的 R4 已经构造了含全部三位数据的固定一元级数。R41 补出原完整角项的几何平方与固定三元有理系数表示。[前会一元公式](../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md)

惰性素数的原通常 Selmer 上界已分别登记于母 R1082（137）和 4ec5 R3（219，42f36bc9e398）。已有较强界 $s_p\le v(c_p(d))$，秩二强迫 $v(c_p(d))\ge2$，不能从 $c_p/p\bmod p$ 得到惰性的成功素数。$v(c_p(d))\le3$ 对单位外的良惰性素数足以达到该曲线的原结论。私库 q-BSD 会 328104c8 的惰性一般 CM 稿（8201b1c0d7ae）给 $s_p\le1+v(c_p)$，未加强两个固定扭的旧上界。[母 R1082](../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) · [219 的原上界](../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md)

11 月 28 日 Bachmann 作者稿中可以独立取用的 Lean 引理为 NonWolstenholme/RankVal.lean 的 padicNorm_det_le_of_red。若 $A\in M_n(\mathbf Z_{(p)})$ 的模 $p$ 约化分解成 $n\times r$ 与 $r\times n$ 两矩阵之积，则 $v_p(\det A)\ge n-r$。作者反设固定有理关系 $B_{p-5}=\alpha B_{p-3}+\beta$ 在全部充分大素数成立，由三次、五次谐和和的逐项部分分式恒等式，把特定偶、奇配对矩阵改写成 $p/4<n\le p/3$ 的短和。另以 $q=24m+1$ 专门的极点结构取到非零 $(2m-5)$ 阶子式；小素数处分母损失 $(10+o(1))m^2$，其余各段的估计贡献 $(121/12+o(1))m^2$。这是该矩阵在各素数的降秩和分母配额。原两个标量同时为零尚未给出这样的整矩阵秩界。若一个拟议矩阵只在分裂素数能证明降秩，便不能照用原稿对全部素数的质量。[作者 TeX](https://github.com/henrik3141/FiniteMZVLinearIndependenceLean/blob/3eba70f1b09f81d3632e0c9012b64405703f240c/paper/LinearIndependenceInWeightsThreeAndFive.tex) · [通用秩界的 Lean 原文](https://github.com/henrik3141/FiniteMZVLinearIndependenceLean/blob/3eba70f1b09f81d3632e0c9012b64405703f240c/NonWolstenholme/RankVal.lean)

可以直接检验严格正定 Gram 矩阵、固定有理三元对角、正复渐近和无分母这四个条件的边界。取
$$
R(X,Y,Z)=\frac{XY(1-Y)^3}{((1-Y)^4-X^4)(1-Z)} .
$$
其标准对角子列 $a_{4h+1}=\binom{8h}{4h}$，其余系数零。这来自按 $X^{4h+1}$ 展开的 $Y/(1-Y)^{4h+1}$。又 $\binom{8h}{4h}=\int_0^4 x^{4h}\,dx/(\pi\sqrt{x(4-x)})$，故该子列的全部平移 Hankel Gram 均严格正定；Stirling 公式给正指数主项。但是对每一分裂素数 $p$，$a_p=\binom{2p-2}{p-1}$ 正好被 $p$ 整除一次。惰性素数的系数恒为零。取固定 $k$ 次逐项幂时仍为无限支撑正测度的矩，分裂素数的赋值恰为 $k$。本例说明 R41 仍需原 Hecke 数位所特有的一个算术输入。

#84 R28（7fc40e2c32c3）把两曲普通原判据完整写成两个固定简单极核的平坦迹，已给出的复界 $O(p^4)$ 与坏时的 $p^2$ 整除相容。#85 R22 补篇（007c66d019ed）在实际四元原函数的两槽得到负矩与真极点，推出三零截面及四元函数非 D-finite；完整一元对角和水平素数未定。#85 R23（c3149a37543e）在同一变化 packet 上用两个固定旧 CM 点之比读出原角项。母题 j=0 曲线的纯四次子列有任意大阶的非零真 Hankel 子式，固定平移的复上界为 $-12s^2\log s+O(s^2)$ 的对数尺度；即使由整个原群无穷可同时迫使四个原样本满足 $v_p(b_{lh})\ge5-l$，这些逐点条件到同一子式算术整除仍是该稿明确保留的缺口。[母题非零子式](../../rank2-sha-infinitely-many-p/notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) · [四个原样本](../../rank2-sha-infinitely-many-p/notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md)

### 原 R41 之后的固定矩阵与剩余非零输入

本会[整组三元对角的符号](notes/sign-of-the-complete-rational-diagonals.md)（b9cfdcabd701）已证明每个 $n=4h+1\ge5$ 的完整有理系数乘 $(-1)^{h+1}$ 后严格为正，给出保留指定原 Hecke 项的定量下界。上节的实矩反例可按 $h$ 加同一交替号；原数位是否被相应素数整除仍需算术输入。

私库 q-BSD 正式 R4981（33bfb23ccb7）已将此前一般 CM 草稿的 $1+v(B_p)$ 改进为 $v(B_p)$，对所有固定 CM 曲线的充分大惰性素数成立。在本题两个指定扭上与母 R1082、4ec5 R3 的旧上界相同。其复绝对值只给 $v(B_p)\le p/2+O_E(p/\log p)$。q-BSD R4982（7ce4bdd862c）对任意有限组曲线同时将原整个 Sha 保阶识别为两个独立 Northcott 域的点群商挠部；该商的各个挠类尚无统一有界高度代表。#84 R29（378ac950615）给两个原内核的整组复卷积算子定量可逆性，外层指定配对仍可能抵消。#85 R23 补篇（c55904595a9b）精算两条旧 CM 支的方向导数，差消后剩同一个原角项，未给独立非零值。

Bannai–Kobayashi–Tsuji 的已刊定理 4.19、5.7 与推论 5.10 以截断对数层 $\mathrm{Log}^N$ 的 Frobenius 和旧挠点特化给 Eisenstein–Kronecker 值。直接读取的权有 $m+n\le N$；Sprang 的定理 9.1 给同一类对数层在普通处的显式 Katz 矩函数。两者均须另证原来的权差商等于单个固定纤维的量。R41 三项高阶导数各满足 $(D^k f_d)\omega=d(D^{k-1}f_d)$，所以全体在去极开曲线的有理绝对一阶 de Rham 上同调均为零，除以 $(p!)^2$ 后仍然如此。积分格上的原点切向取值保留其他信息。Beukers–Vlasenko《Dwork Crystals I》定理 5.3 所需的是一个固定 Laurent 多项式及幂 $f^{m-1}$ 的若干指定系数和可逆的 Hasse–Witt 矩阵。本会三元**有理系数**表示并未给这样的有理函数/固定矩阵。421 的 R64 supplement 已得到固定的相对 Frobenius 族与有限维 Cartier 输出，仍要作随 $p$ 的截断和乘法；945 的 R20 的亏格三曲线本身固定，两个输入微分的分子 $Q_{p,d}$ 随 $p$ 变化。[Bannai–Kobayashi–Tsuji](https://doi.org/10.24033/asens.2119) · [Sprang](https://doi.org/10.4171/DM/700) · [Beukers–Vlasenko](https://doi.org/10.1093/imrn/rnaa119) · [421 R64 补篇](../Astra-TwoSha-421b40c0-20261203/results/R64-supplement-relative-frobenius-period-jet-and-fixed-cartier-output.md) · [945 R20](../Astra-ShaPair-94578025-20261204/results/R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md)

Matsusaka–Seki 的定理 4.1 对所有固定有理椭圆曲线（含 CM）给出 $(a_p(E)\bmod p)_p$ 在有限剩余环中不满足任何非零固定有理多项式。该文第 7 节亦指出两个二次扭的 Frobenius 迹的平方相等。因此若有一个真实消元式将 R41 两原数位同时为零推出 $p\mid P(a_p(E_1))$，其中 $P\in\mathbf Z[T]$ 固定非零，便可能激活已知横向非零。直接在 split 带上看也可容许随 dyadic 区间变化的单一 $P_X$：$O(\sqrt X)$ 个候选整数 $a_p$ 中，每个非整数根的 $P_X(a_p)$ 只含 $O(1+\deg P_X+\log\|P_X\|_\infty/\log X)$ 个区间素因子；至多 $\deg P_X$ 个整数根分别只对应 $O(\sqrt X)$ 个高斯素格点。于是例如 $\deg P_X+\log\|P_X\|_\infty=o(\sqrt X/\log X)$ 已足以排除整个区间的分裂素数。这里的输入须为**共用的非零整数多项式**；R34 在变动除点处的短有理函数和长轨道迹还没有给出它。[Matsusaka–Seki，第 4 与第 7 节](https://arxiv.org/pdf/2604.25566)

母题 $j=0$ 曲线最新全一层 Gram 在密度一的相关分裂素数上满秩，可以与原中心坏同时发生。母稿以同类 $a_p$ 计数排除 $a_p^{D_0}=1\bmod p$ 的例外，原导数 Hankel 的固有整除与复上界同为 $6s^2\log s+O(s^2)$。五固定 Hankel 行的原四次差在完整双侧窗口被 $p^4$ 整除，假如整个原主群无限，已证明的额外一层 $p^5$ 出现在中心位置。将中心条件放大到一个非零整子式仍待证明。[完整 Hankel 操作与原条件块](../../rank2-sha-infinitely-many-p/notes/2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md) · [五行校准](../../rank2-sha-infinitely-many-p/notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md)

本会 R42（63e91ff5c89d）把两条真实普通数位同时写为同一全局整算子作用于各自 $f_d$ 在 $O$ 的值。算子的分子是四个 $D^{j(p-1)}$ 项，分母为 $(p!)^2$；它在去极开集上具有给定整性，并在指定处模 $p^2$ 精确保留原 $D^{p-1}f_d(O)/p^2$ 的单位倍。阶及 Frobenius 系数仍随 $p$。R43（392ed0a8f7e5）用四个高阶代数坐标同时读出原两条惰性数位，证明真正非零的有理二阶子式及逐处一个与坐标匹配的高阶单位。原指定行的匹配估价仍无横向上界。[整算子](results/R42-a-global-integral-operator-for-both-original-cls-digits.md) · [惰性子式及坐标](results/R43-four-high-coordinates-and-a-nonzero-rational-inert-minor.md)

#84 R30（08c5eb048745）对任意预先固定的 $H\ge3$，以固定的 $H-2$ 个规范化低阶迹读两原平凡 Teichmüller 分量各自的二次 Mellin 系数模 $\pi^H$；其常数与极点集依赖 $H$，复尺寸仍为 $O_H(p^H)$。#85 R24（f0e74bc8b497）把原第四整除检验写成三个整 Sczech 上同调和；一、二阶标记导数的类在旧尖点上对一切充分大 $p$ 独立，实际作用在随 $p$ 变的函数上，原指定和的模 $\pi^4$ 非零仍无穷性未定。[任意固定深度](../Astra-ShaPair-93e06dda-20261205/results/R30-every-fixed-depth-of-the-original-ordinary-quadratic-coefficient.md) · [三个整上同调和](../Astra-ShaPair-053b0974-20261205/results/R24-three-integral-eisenstein-cocycle-sums-for-the-original-ordinary-test.md)

[有理差分的前件与分母](notes/a-simultaneous-tame-and-principal-generator-and-the-rational-difference-budget.md)核出一个同时生成 tame 商和主单位群的小有理底数。它在 R35 的 $\gg X/\log^2 X$ 个素数上满足 $b\le41^4(\log(2X))^{5/3+\epsilon}$，允许随 $p$ 变。原 usual 群无穷会使单位测度的四重差分商有界。对任一固定 $b$，未约分行列式的逐素最坏分母账却至少为 $\gg_b L^3$；实际 CM 分子和余子式中的消去未定。另一候选真实矩阵 $D^{4k}g_d(O)/(4k+1)^4$ 仅在单个 $4k+1=p$ 反对角得到坏条件的额外抵消，$4k+1=3p$ 的惰素层仍可有负赋值，分裂素的其余倍数还会给负 Smith 指数。单个项变整须另付到同一非零行列式的整除。

421 R14 §2(3) 已于 679112b9f93a 精确给出 $\alpha=-1+2i$、任意非零 $T\in E_1[\alpha]$ 的 $4e\tau_T^*e[R_d]=(\epsilon_d[\alpha]^*-1)e[R_d]$，其中 $\epsilon_{137}=-1,\epsilon_{219}=+1$。两行相加并取 $O,T$ 得到两原分量的可逆二行变换，其几何恒等及每个五分点的投影平移已有优先权。若在普通处分离出原单位测度，则同一有理函数在两个固定点的四阶必要条件仍给两行。它未给无限研究素数上任一行的二次系数非零。[421 R14](../Astra-TwoSha-421b40c0-20261203/results/R14-dyadic-involution-and-one-five-division-translate.md)


## 两行原普通谱与区间共同底数

本会 R44（e06d6a0499a1）对普通 $p$ 的每个非零加法 Miller 特征给出一个固定旧除点覆盖上的精确值。两行各用一个特征零有理函数 $H_d$，随 $p$ 仅改变étale评价点及显式Frobenius因子。其真实整数导数构成的单行完整周期 Hankel 矩阵对密度一的普通素满秩；两曲共用的矩阵有正比例于 $p$ 个线性无关的列。证明在 $E\times\mathbf P^1$ 上对实际 $p$ 点加法图作平移相交，故排除原两行在整张图上服从低度单变量有理关系。原二次 Mellin 系数仍是给全谱的一项带权和，尚无由其为零产生这类整图关系的命题。a091 R7 早已在特征零完整 $m$-除点格上给固定有理对偶函数，R17 给全部原旧标记除子的有限 Gaussian 变换，母题在 $j=0$ 曲线上的完整第一层 Gram 和 Frobenius 小阶计数亦已有先行。[R44](results/R44-fixed-miller-kernels-and-linear-pade-rank-for-the-original-ordinary-rows.md) · [a091 R7](../Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md) · [a091 R17](../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md)


本会 R45（a9d09897bcfe）把这个一层结论推进到原整数 Hankel 矩阵的两层。在相对密度一的分裂研究素上，两曲同时且任意 $u\ge1$，取 $m=(p-1)/4$，阶 $2m$ 的矩阵 $[D^{4(u+i+j)}g_d(O)]$ 的全部 $p$-Smith 赋值都恰为 $0$（$m$ 次）和 $2$（$m$ 次）。每个谱点的规范化二阶子式为固定非零有理函数 $B_0B_2-B_1^2$ 值之 $p$ 次方的单位倍。Hasse 积公式中的 $(Dh_W)^p$ 已进入 $B_2$，上下整块分别记入 $p!$ 的一份；首块单位且整个规范化阵可逆给出所述二次初等因子。即使第一层在每一非零谱点有 $H_d(Z)\ne0$，R44(5) 取 $4k=p-1$ 及原 rank-two 整除也严格给 $\sum_{0\ne Z\in E[\bar\pi]}H_d(Z)^p=0$。这是在同一原测度上已兑现的全谱单位与指定加权和分离。若可从同时 usual 失败推出这些已知满秩的完整二层块之一有额外 $p$ 因子，即可构成新矛盾；目前两个原 Mellin 低阶零未给这项矩阵退化。[R45](results/R45-the-exact-second-smith-layer-of-each-original-ordinary-hankel-matrix.md)

#84 R32（46fab499cfa5）在每个充分大区间 $[X,2X]$ 选择**同一个**正素数 $\beta_X\le(\log X)^C$（任意固定 $C>18$），在 $\gg X/\log X$ 个普通研究素生成整个 $\mathbf Z_p^\times$；另一个选择使 $\sum_{X^\epsilon\le p\le X}\log p/p\gg\log X$。它用完整 Robert 范数补上非单位部分，故 $\Delta_{\beta_X}^{-2}f_d$ 的原形式芽真实有界，若某原 usual 群无限则同一形式芽的四重逆也整。这个论据从本会 c06b 的逐 $p$ 小生成元走到整段共用源。R33（bc8bc9360d）对每个固定 $\beta\equiv1\bmod N$ 证明实际两行所有有限阶差分逆在有限椭圆覆盖的亚纯函数域并上代数独立。区间底数可变；代数独立还不给实际绝对零估、行列式高度和条件增量的严格预算。[共同底数](../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md) · [差分塔独立](../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md)

#85 R25（e64aa7e06a37）证明完整四元原对角在所有充分大普通 $p$ 的半径恰 $p^{-2/(p-1)}$，任意非零固定代数组合也不 D-finite。其 $p^h-1$ 指标在每一个固定处的极限恢复同一对 $M_d(-1),M_d(-2)$，且两曲 $M_{137}(-1)/M_{219}(-1)$ 在该处超越于 $\overline{\mathbf Q}$。这里 $M_d(-1)$ 均可同被深整除，独立和局部非零尚不给无穷多处的小赋值。R26（4474ea9880）给实际三零切片固定 holonomic 分子、共同微分系统及同一非零两行 Padé 子式的分母成本，下界对数 $\ge4L\log L-O(L)$；产生该成本的权同余类为 $4,8\bmod(p-1)$，仍要另取原中央类贡献。#85 R24 补（eafe702a5e7b）在两个旧尖点给两行各自 degree-one 与 degree-two 的独立单位坐标，原加权路径的两端尖点却都为零。#84 R31（38463529f721）三种旧五光滑化共用的中央有号三次杯读数只有一行；它在分式域的第二行要经过权导数。[全对角半径](../Astra-ShaPair-053b0974-20261205/results/R25-complete-diagonals-first-double-connected-shell.md) · [Padé 成本](../Astra-ShaPair-053b0974-20261205/results/R26-common-holonomic-numerators-and-original-shell-pade-cost.md) · [尖点坐标](../Astra-ShaPair-053b0974-20261205/results/R24-supplement-explicit-complete-cusp-coordinates.md) · [中央三次杯](../Astra-ShaPair-93e06dda-20261205/results/R31-old-character-triangles-for-the-original-signed-cyclotomic-cubic.md)

7e39 R1（3b44db1e88）对任一固定 $H\ge3$ 给两原普通二次系数共用的一组平衡提升，清分母后两个复绝对值均 $\ll_H p^{(H+1)/2}(1+\log p)^3$。原剩余为零时非零高斯整倍的最小绝对值为 $p^{H/2}$，而且两平衡输出还可能在特征零为零。母题 $j=0$ 则将一窗所有带标记坏素的额外因子各一个放入同一非零带边矩阵；其对角放大因子已进入该矩阵的高度，文中未给净积公式矛盾。[7e39 R1](../ShaPair-7e39c16b-20261205/results/R1-separated-fourier-probes-and-balanced-full-depth-lifts.md) · [共用非零矩阵](../../rank2-sha-infinitely-many-p/notes/2026-12-05-one-common-nonzero-border-for-a-window-of-actual-bad-primes.md)

私库 q-BSD R4987（ced423aae30）对原 CM 曲线的充分大惰素及每个 $m\ge1$ 得到全有限 Selmer 长度上界 $W_{m,d}=v_p(B_{1+(p^2-1)p^{m-1},d})-(p^m-1)$。因此若两原群均无限，通常余秩偶性迫 $W_{m,d}\ge4m$ 对两曲及每个 $m$ 同时成立；该新序列中存在小值仍待证。首项指标是 $p^2$；旧 $B_{p,d}$ 是另一 Teichmüller 支。私库 R4986、R4991 明设原非 CM 且剩余像为 $\mathrm{GL}_2$；R4990 在一条不同的秩三曲线上完成 $p=7$。

另查一份 Figshare 稿《The Iwasawa Main Conjecture and the Birch and …》 v3.1 第 81 页：其核心断言是 CM 曲线上任意 $\mathbf Z$-线性独立代数点的所有椭圆对数代数独立。取非挠 $P$ 与 $[i]P$ 即与该断言直接矛盾：非零 Gaussian 整数是同源，故两点 $\mathbf Z$-独立，但 $\log_\omega([i]P)=i\log_\omega(P)$。该页另由实正调节子推 $p$ 进调节子的同一多项式非零，也未给所需的系数及周期比较。没有得到本题两个有理秩二字符块的联合秩下界。[作者稿，第 81 页](https://ndownloader.figshare.com/files/64926633)

从 11 月 27 日 Bachmann 的 Lean 引理还能抽出一个仅关于有理底数 $2$ 的计数推论。对每个 Wieferich 素数 $q=24m+1$，其真正非零的 $\det K^{(1)}_m$ 在 $(6m+6,24m)$ 的 Wieferich 素数处各获得 $\big(2m-\lfloor p/4\rfloor+\lfloor p/6\rfloor\big)\log p$ 的下界，其余大素处无分母。全体大素的下界为 $(27/2-o(1))m^2$，小素分母与复值的上界为 $(13+o(1))m^2$。故非 Wieferich 素数必须补足至少 $(1/2-o(1))m^2$ 的加权差，区间内有 $\gg m/\log m$ 个。在 $(12X,24X]$ 中若有这样的 $q$ 就用该结论；若没有，固定类 $1\bmod24$ 中的 $\gg X/\log X$ 个素数已全非 Wieferich。故可推底数 $2$ 非 Wieferich 素数在**全体素数**中有正下相对密度。作者的 Lean 主声明本身仅为无限性；此推论未指定出现于哪一 CM 分解类，更未求与 R35 薄筛的交。[形式化主证明与秩引理](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean) · [两个加权渐近](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Asymp1.lean)


### 共同 sigma 截面与无条件独立坐标的比较

#84 R34（621a72a75e63）用一个只依赖两个固定原极除子的整截面 $S_D$ 同时消去全部 $Y_{j,d}$ 的复极。在每一充分大的普通处它是原代数局部参数中的单位。对有界 $j$，清极后的整函数有统一的二阶 Nevanlinna 增长，且给出了对**同一个**底数 $b$ 的线性 Padé 检验的有效首非零阶上界。$r=2$ 与 $r=4$ 的区别能否产生正的算术净增益仍取决于同底数差分塔的结构。[R34](../Astra-ShaPair-93e06dda-20261205/results/R34-fixed-integral-sigma-clearing-and-effective-original-linear-jets.md)

这里有两个无条件比较。第一，固定素数 $c\nmid N$ 与任意预定的 $M$，把 R32 的旧模取成 $Nc^M$。原函数 $f_d([c]^kP)$（$0\le k\le M$）的非零线性组合在最大 $k$ 的一个原像仍有真单极：选该原像有精确的 $c^k$ 分量，并以旧奇部区分两曲。共同底数 $\beta$ 固定所有这些极，所以 R33 的残数论证与加法扩张引理给出所有 $Y_{1,d}(c^kz),Y_{2,d}(c^kz)$ 在有限椭圆覆盖函数域并 $K$ 上代数独立。它们在同一批普通研究素上已经因 rank two 而整，因为 $[c]^k$ 是整形式自同态。这一比较保留同一底数，极集合随 $M$ 扩大。[#84 首次核对](https://github.com/Rogerhu12/math-research-public/issues/84#issuecomment-7431589195)

第二，固定任意 $M\ge1$，在 R32 相同区间取**不同**的素数底数 $\beta_1,\ldots,\beta_M$。其证明给 $\gg X/\log X$ 个普通 $p$，每个 $p$ 在候选素数集 $\mathcal B$ 中有 $\gg|\mathcal B|$ 个独立可用的单底数。对 $M$ 元子集双计数，可选一组底数同时在 $\gg_M X/\log X$ 个 $p$ 生成 $\mathbf Z_p^\times$。对任一固定原行 $f_d$，这些素数已使全部 $2M$ 个 $Y_{1,\beta_i},Y_{2,\beta_i}$ 在原形式盘整；由 R34，同一个 $S_D$ 清除全部极，得到同一个统一复增长阶和有界固定深度的系数估计。选定的底数组合可以随区间改变，$M$ 先固定。

这些 $2M$ 个真正的函数仍在 $K$ 上代数独立。取 $f_d$ 的真极 $P$、其残数 $R\ne0$。在 $P+\Lambda$ 选择 $t$，使 $Nt$ 在原周期格的分子不被任何 $\beta_i$ 整除；这由 $\beta_i$ 互素且均与 $N$ 互素的 CRT 给出。在 $z_{\mathbf n}=(\prod_i\beta_i^{n_i})t$，$Y_{j,\beta_i}$ 的残数为
$$
 R\sum_{k=j}^{n_i}\binom{k-1}{j-1}\beta_i^k .
$$
对 $k\le n_i$ 相应项来自同一 $P$，其余底数也固定此点。若 $k>n_i$ 仍有极，则因所有旧极都被 $N$ 杀死，$N z_{\mathbf n}$ 的分子会被 $\beta_i^k$ 整除，与 $t$ 的选择矛盾。$j=1,2$ 的两个残数因此具有形式 $a_i\beta_i^{n_i}+b_i$ 与 $\beta_i^{n_i}(c_i n_i+d_i)+e_i$，其中 $a_i c_i\ne0$。

任一假多项式关系的系数都在某个有限椭圆覆盖上亚纯。限制每个充分大的 $n_i$ 到固定等差类，能使 $z_{\mathbf n}$ 在这同一个覆盖上恒为一点：$t$ 是挠点在平面上的提升，各整数乘法在该有限挠群的作用最终周期。故每一非零系数在该点的阶与首 Laurent 系数固定。取各项的最大极权，所得关系为这些 $2M$ 个残数所满足的**非零**常系数多项式。每个 $(n_i,\beta_i^{n_i})$ 即使限制于此等差数列仍在 $\mathbf A^2$ 上 Zariski 稠密，因任何 $\sum_h P_h(n_i)\beta_i^{h n_i}$ 恒零均可用最大指数项先消尽各个多项式。两个残数与这对变量双有理等价，各 $n_i$ 可独立变化，其直积亦稠密。这与所取首 Laurent 多项式矛盾。全部复增长估计同时用原固定 $S_D$；上述代数独立与 R33 一样表述于清除极点前的原函数。

由此，单凭任意多个代数独立的整原函数、共用的 $S_D$、同一正比例研究素及统一复阶，尚不能辨出通常群无限额外给出的第三级、第四级。这个比较跨不同底数，并未取得 R34 原同底数差分系统的复杂度或 Padé 首项估计；后者及其分母预算仍是可区分的算术数据。
