# R1 — 两原 Robert 行的固定 Bernoulli 逆与 native 线性总分母

2026-12-14。**已证明的固定级数构造、原算术反设的统一分母必要条件、以及 native 多项式线性独立。** 不是 G1/G2 的证明。接 93e06dda R32、R33 与上一会 JetWeight R1；目的是真正免去随 b 变动的反对角分母，同时保留原两行而非换旧标记。代价是复端从收敛级数变成 factorial 增长的形式级数，必须另付；不能继续套用 R36 的亚纯函数极点估计。

## 1. 固定对象与精确结论

用原 E_1:y²=x³−x、t=−x/y、归一化不变坐标 z=∫dx/(2y)，原 f_d=∂log R_d，d=137,219（93e06dda R33 §1、053b R6、4ec5 R6）。两 f_d 为偶函数、中心为零，均有非空简单极集，两个极集不相交，且 [z²]f_d≠0。记 f_d(z)=Σ_{n≥2} A_{d,n} z^n，A_{d,n}=0 for odd n。取 Bernoulli 数 B_n 约定 x/(e^x−1)=Σ B_n x^n/n!。定义固定（不依赖任何研究素数或共同 dilation）形式级数
\[
 U_{j,d}(z)=\sum_{n\ge2} A_{d,n}(B_n/n)^j z^n,\qquad
 V_{j,d}(t)=U_{j,d}(z(t)),\qquad j\ge1.
\tag{1}
\]
其系数在固定标记数域 L=Q(i,√137,√219)。以下 v_p(p)=1。

**定理。** 排除固定有限集合（原 R32 比较例外、标记、f_d 二次系数的非单位素位等）后：
1. 对任何普通 p，j≤2 无条件有
\[
 v_p([t^n]V_{j,d})\ge-\lfloor\log_p(n/2)\rfloor\quad(n\ge2).
\tag{2}
\]
若原通常 Sha(E_d/Q)[p^∞] 无限，同一结论对 j≤4 成立。所有 L 在 p 之上的完成处均成立。
2. 在这些普通 p，对 a≥1，有精确首分母位
\[
 p^a[t^{2p^a}]V_{j,d}
 \equiv \binom{a+j-1}{j-1}\,u_{p,a}^{\,2}
 [t^2]G_{p,j,d}\pmod p,
\tag{3}
\]
其中 G_{p,j,d} 是下文式 (7) 的真实整级数，u_{p,a}=[t^{p^a}][p^a](t) mod p 为单位，[t²]G_{p,j,d}=A_{d,2}((1-p)/12)^j 为单位。特别 j=1 的局部共同分母指数恰为 floor(log_p(N/2))；对 j≤r 的全族也恰为该值（r=2，或双原通常主部无限处 r=4）。j=3,4 的首个分母位也在 2p，非用虚构整性。
3. 无条件对 j≤2 的四行存在有理整数共同分母 Q_N，清两原行 native t 系数直到 n=N，且 log Q_N=O(N)。若 G1 失败（除有限 p 外双原通常主部均无限），同一结论对 j≤4 的八行成立。除上述固定例外外，普通素数对最小共同分母的贡献精确为
\[
 \sum_{\substack{p\equiv1\ (4)\\p\notin S}}
      \lfloor\log_p(N/2)\rfloor\log p
   =N/4+o(N).
\tag{4}
\]
4. 不用算术反设，1 与两原行全部 V_{j,d}, 1≤j≤r（任意固定有限 r）在 C[t²] 上线性独立，亦在 C[t] 上线性独立。复系数上界为 C_r^n(n!)^j（所有固定域嵌入）。故任意固定 native 多项式移位组确有一个特征零非零 minor；上述总分母界适用于同一个真实 minor，不涉及跨 p 换 minor。

第3项是一个新的跨素数算术约束：不选小共同 b，不使用随 p 改变的权数组，不引入 b^{2k}−1 的反对角重复因子，也没有 ξ(t) 多项式列的坐标分母。它不是单素非零的另一种写法。其复端 factorial 预算和有效 jet 界尚未解决。

## 2. 从头构造用到的 Bernoulli 测度

固定奇 p，取正整数 b>1，p∤b。对 p^m=Q、0≤a<Q 定义分布 E(a+QZ_p)=a/Q−1/2。把 Q-圆盘分成 p 个子盘直接求和，得有限可加性。令
\[
 \mu_b(U)=E(U)-bE(b^{-1}U).
\]
若 c 是 b^{-1}a mod Q 的标准代表，则 μ_b(a+QZ_p)=(a-bc)/Q+(b−1)/2∈Z_p。故这是真有界整测度。求它的指数矩：令 a=bc−Q h_c，h_c=floor(bc/Q)。在固定任一 z-次数的 p 进系数意义中，
\[
 \sum_c h_c e^{az}=\frac1{Qz}
 \left(\frac{e^{bQz}-1}{e^{bz}-1}
             -\frac{e^{Qz}-1}{e^z-1}\right)+O(Q).
\]
这是逐项展开 e^{bc z}=e^{az}e^{Qh_c z}，除 Qz 后余项逐固定次数趋零；h_c 有界，有限和不放大 p 进误差。Q→0 时，Σ_a e^{az}→0 coefficientwise，于是
\[
 \int_{\mathbf Z_p}e^{xz}d\mu_b(x)
       =1/(e^z-1)-b/(e^{bz}-1).
\]
比较系数给 ∫x^k dμ_b=(1−b^{k+1})B_{k+1}/(k+1)。此外 E(pU)=E(U)，乘 b 逆像与乘 p 交换，故 μ_b(pU)=μ_b(U)；限制至 pZ_p 的 k 次矩为 p^k 倍全矩。将整测度 μ_b|Z_p^× 乘连续单位函数 −x^{-1}，记 ν_b。得到精确的全部 n≥1 矩
\[
 \int_{\mathbf Z_p^\times}x^n\,d\nu_b(x)
    =(b^n-1)(1-p^{n-1})B_n/n .
\tag{5}
\]
整个论证用实际有界测度，不把 Bernoulli 未平滑的分布冒充整测度，尤其没有免费删除 Euler 因子。对 n≥2，因 1−p^{n−1} 为单位，选择 b 为 Z_p^× 的拓扑生成元还给
\[
 v_p(B_n/n)\ge
 \begin{cases}
 0,&p-1\nmid n,\\
 -1-v_p(n),&p-1\mid n.
 \end{cases}
\tag{6}
\]
此式对任意奇 p，不需要 E 的普通性；由 (5) 的整性及 LTE 直接得。

## 3. 原局部算术输入与去除 Euler 因子（付真实分母）

在普通 p 的原完成处，可由 CRT 取正整数 b>1，b≡1 mod N_0（N_0 是固定原标记倍数），b mod p² 为本原根。p∤N_0。93e06dda R32 最后两节的实际整性定理适用于这个单生成元：中心解 Y_{j,d,b} 的 z 系数是 A_{d,n}/(b^n−1)^j，native t 中整；j≤2 无条件，原 usual 主部无限时 j≤4。这里调用的是 R32 已登记的原全函数整性，不是把有限多 b 的不同解拼作一个。所用 [b] 是同一个整数；不过 (1) 的最终函数不依赖 b。

普通形式群的整同构到 G_m（R32 原同构，可在完整非分歧扩域中）使 [x] 对 x∈Z_p 有整系数，且每个固定系数连续依赖 x；在乘法坐标即 (1+T)^x−1。于是以 ν_b 的 j 重乘法卷积作用在 Y_{j,d,b}([x]Z) 上，逐个 t 系数积分，是实际整中心级数。它在 z 中的第 n 系数由 (5) 计算恰是
\[
 G_{p,j,d}(z)=
 \sum_{n\ge2} A_{d,n}\big((1-p^{n-1})B_n/n\big)^j z^n
       =(1-p^{-1}[p]^*)^j U_{j,d}(z).
\tag{7}
\]
与 z、t 的形式换元可交换，因为每个系数只涉及有限次数。两边中心为零且无一次项。虽然 [p]^* 是整拉回，p^{-1}[p]^* **不**是整算子；现精确支付此项。

在 T 乘法坐标写 G=G_{p,j,d} 为从次数≥2 开始的整级数。记 a_N=floor(log_p(N/2))，N≥2。对 k≥0，
\[
 [p^k](T)=(1+T)^{p^k}-1,\quad
 v_p\binom{p^k}{i}\ge\max(0,k-v_p(i))\quad(i\ge1).
\]
后一式来自 p^k/i·binom(p^k−1,i−1)，零系数约定 +∞。考虑 [p^k](T)^m 的任意第 N 次项，m≥2，由 i_1+…+i_m=N、i_i≥1 给出。至少一个 i_i≤N/2，故它的 v_p(i_i)≤a_N。其它项均整，于是
\[
 v_p([T^N]p^{-k}G([p^k](T)))\ge-a_N.
\]
同一估计对任意次数≤N 成立。对 k→∞，取 c_N=floor(log_p N)；各因子都至少 k−c_N，m≥2，从而整个估值至少 k−2c_N→∞。因此形式反解
\[
 V_{j,d}=\sum_{k\ge0}\binom{k+j-1}{j-1}
                 p^{-k}[p^k]^*G_{p,j,d}
\tag{8}
\]
逐系数 p 进收敛且满足 (2)。在 z 坐标它的正次数 n≥2 的乘子是 (1−p^{n−1})^{-j}，故确为 (1) 而不是另一种可能解。t、T 之间整可逆换元不改变截断共同分母上界，所以 (2) 在真正 native t 成立。

为证 (3)，令 N=2p^a，a≥1。k<a 的项 v≥−k≥−a+1。k>a 时 N<p^{a+1}，每个 i 因子估值≥k−a，至少两个因子，故 v≥k−2a≥−a+1。这些截断估计也经整换元保留。k=a 时，[p^a](t) mod p 的初项是 u_{p,a}t^{p^a}（普通高度1，或由乘法同构立即推出）；所以 G([p^a](t)) mod p 的 2p^a 次系数恰 u_{p,a}²[t²]G。将 (8) 乘 p^a 即证 (3)。在 (7) 取 n=2 且 z'(0)=1，G_2=A_{d,2}((1−p)/12)^j，原 R33 证明 A_{d,2}≠0，故固定有限例外外为单位。j=1 时二项式恒1；a=1 时为 j，对 p>j 亦单位。这既证明最小共同分母指数，也说明 (8) 的 p^-k 代价确实存在。

**所有共轭完成处。** 4ec5 R6 (2)–(4) 证明实际 R_d=F_d(-barλ/v)，v=y/x，F_d∈Q(√d)(Y)，√d 的反号作用使 F_d 取逆，λ=(1+i)^3，barλ=(1−i)^3。固定 i 的 Galois 作用故令 f_d 只变符号。若 i 变 −i，λ/barλ=−i，Y([-i]P)=−iY(P)，因此 R_d 变为 ([−i]^*R_d) 的正或负一次幂，f_d 变为 ±(−i) f_d([-i]P)。t([-i]P)=−it(P)，z 同样乘 −i；Bernoulli 乘子有理，与此线性代换交换。故 (1) 的任一 t 系数的共轭均是原系数乘根单位，所有位于同一有理 p 上的完成处估值相同。这一步只用于固定旧 L，不用于有随 p 变化角色的旧 Kummer 轨道。于是单个 R32 原完成处的 (2) 足以控制全 L。

## 4. 余下素位及真正共同分母

固定标记外 f_d(t) 整且从 t² 开始。先取良好惰性 p。上一会 JetWeight R1 引理1从原公式
\[
 z(t)=\sum_{\ell\ge0}\frac{(-1)^\ell\binom{2\ell}\ell}{4\ell+1}t^{4\ell+1}
\]
及 Legendre 进位已证：添 varpi^{p²−1}=p 后 z(varpi T)/varpi 及复合逆均整（线性项1）。故 varpi^{-2} f_d(t(varpi z')) 整，即 v_p(A_{d,n})≥−(n−2)/(p²−1)。由 (6) 对 n≤N 同时乘 p^{j b_p(N)} 即清 Bernoulli 因子分母，其中
\[
 b_p(N)=0\ (N<p-1),\quad
 b_p(N)=1+\lfloor\log_p(N/(p-1))\rfloor\ (N\ge p-1).
\]
再把 z(varpi T)/varpi 整代回得到
\[
 v_p([t^n]V_{j,d})\ge
 -\lfloor(n-2)/(p^2-1)\rfloor-j b_p(N)\quad(2\le n\le N).
\tag{9}
\]
这里利用未取整的加权 varpi 下界，最后取整数；良好 p 在 L 中非分歧。惰性处不调用 R32 或普通形式群同构。

固定坏素位及任何固定的额外例外只需线性估值下界。具体 f_d(t) 是固定数域有理椭圆函数在 O 的正则展开；x(t),y(t) 为 t^{-2},t^{-3} 乘固定整代数级数，固定分母有非零首项。将 t 缩小一个该完成处的足够大固定 p 幂，所有相关正则幂级数及其 unit inverse 整。z(t) 的系数分母至多 p^{floor(log_p n)}（逐项积分，p=2 本身整），同样可用一次固定缩放使 z、逆 t 均为整线性归一。故 f_d(z) 各系数估值≥−C_p n。Bernoulli 数的经典 von Staudt–Clausen v_p(B_n)≥−1（偶 n≥2），或奇 p 用 (6)，于是再乘 (B_n/n)^j 并作上述固定缩放换元仅增加线性下界。固定有限个例外、固定 r 和有限 L 的完成处，可取统一 C_p，故各固定坏 p 至多付 O(N) 指数。这里允许 G1 失败反设下的有限成功素集作为额外例外，不假定知道其成员。

综上 r=2 无条件，r=4 在 G1 失败反设下，取共同分母 Q_N：
普通 p 不在例外取 p^{a_N}；惰性 p 不在例外取式 (9) 绝对值上界指数；固定例外取 p^{ceil(C_p N)}。仅 p≤N+1 及固定例外出现。惰性坐标项总 log ≤N Σ_p log p/(p²−1)=O(N)，Bernoulli 项 Σ_{p≤N+1} b_p(N)log p=O(N)，由 b_p(N)≤1+floor(log_p N) 和 Chebyshev θ、ψ 估计。普通部分 Σ a_N log p=O(N)。Q_N 清全 L 各处，故 log Q_N=O(N)。普通部分精确最小指数来自 j=1 的 (3)。固定模4 PNT 给 Σ_{p≤N/2,p≡1(4)} log p=N/4+o(N)，所有幂指数≥2 的附加层总为 O(√N log N)，删固定素集至多 O(log N)。这证明 (4)。同一 Q_N 也清任意次数≤N 的 native 多项式单项式移位列；m 列整数子式乘 Q_N^m 即为代数整数，未按反对角重复使用原 b 的 lcm。

## 5. 实际 native 线性独立及复端真实代价

在任一复嵌入，记 R_d>0 为 f_d(z) 最近真实极点的模（不是任意估计半径）。取 R'_d>R_d 在下一极点之前。f_d 极点简单且非空；由 Cauchy 估计在去除最近极点后得
\[
 A_{d,n}=\sum_{|\lambda|=R_d}(-r_\lambda/\lambda)\lambda^{-n}
                   +O((R'_d)^{-n}),\qquad
 |A_{d,n}|\le C R_d^{-n}.
\tag{10}
\]
可略缩 R'_d 以避开边界。r_\lambda 是实际非零留数。由于偶性，±λ 的留数相反，二者对偶数 n 的贡献合为 −2r_\lambda/λ·λ^{-n}，绝不相消。两原行最近极点在同一半径时仍互不相交（R33 §1）。

经典 Bernoulli 偶数公式
\[
 B_n/n=(-1)^{n/2+1}2(n-1)!\zeta(n)/(2\pi)^n \quad(n\ge2\text{ even})
\]
给 j 固定时 U_{j,d} 的第 n 系数大小 ≤C^n(n!)^j。z(t) 正规解析且 z(t)/t=1+O(t^4)，由小固定圆的 Cauchy 估计合成后仍有该 factorial 上界。这不声称 U,V 在复端收敛。

更精确，在 N→∞ through even integers 时，
\[
 [t^N]V_{j,d}
 =(B_N/N)^j\left(A_{d,N}
               +O(R_d^{-N}N^{1-4j})\right).
\tag{11}
\]
证明：令 Z_0(t)=z(t)/t，取半径 c N^{-1/4}（固定 c>0 足够小）。则 |Z_0(t)|^n≤e^{C} for n≤N，故 |[t^{N-n}]Z_0(t)^n|≤C C_0^{N-n}N^{(N-n)/4}。Z_0 仅有 t^4 的幂，n<N 的首次差至少4。对 2≤n≤N，(n−1)!/(N−1)!≤(C_1/N)^{N-n}：最后 N−n 个整数的几何平均不小于 1,…,N−1 的几何平均，后者由积分估计≥(N−1)/e。结合 Bernoulli 公式及 ζ(n) 在 n≥2 的统一界，(10)，将第 n 项除以 |(B_N/N)^j|R_d^{-N} 后至多 C(C_2 N^{1/4-j})^{N-n}。求差≥4 的几何和为 O(N^{1-4j})。n=N 的项恰 A_{d,N}(B_N/N)^j。证毕。此处支付了真实 t(z) 换元，不把 native 独立性从 ξ 独立性直接猜出。

现在假设有形式线性关系
\[
 P_0(t^2)+\sum_{j=1}^r\sum_d P_{j,d}(t^2)V_{j,d}(t)=0.
\]
若所有 P_{j,d}=0 则 P_0=0。否则选出现的最高 j，记 j_*；在该层出现的两原行中选最小 R_d=R；在 R_d=R 的这些非零多项式中选出现的最小单项式指数 a。考虑 N 偶数充分大，将左边第 N 次系数除以 (B_N/N)^{j_*} R^{-N} N^{-2j_* a}。对于固定移位 a'，
\[
 (B_{N-2a'}/(N-2a'))/(B_N/N)
  \sim(-1)^{a'}(2\pi)^{2a'}N^{-2a'} .
\]
低 j 的各项经归一趋零（一个 factorial 压倒任何固定指数的指数函数及多项式）；同 j 较大 R_d 的项指数趋零；同 j,R 而 a'>a 的项多项式趋零；(11) 的全部误差也趋零。剩余由 j_*,R,a 的非零多项式系数和 (10) 给出有限相位和 Σ_\lambda c_\lambda (R/λ)^N +o(1)，λ 在两原最近极点中按 ± 归组。每个出现的 c_\lambda 为非零多项式系数乘非零留数及固定非零尺度；两原行的 λ² 不相同，因而没有跨行同相位相消。对 N=2k，单位复数 (R/λ)^2 互异，几何级数给这个相位和的 Cesàro 平方模均值趋 Σ|c_\lambda|²>0。因此无穷 k 的模有正下界，与形式关系矛盾。证明了全 r 的 C[t²] 线性独立。C[t] 关系按偶、奇部分拆开即可。

给任意固定有限的不同列 t^{2a}V_{j,d} 及 t^{2a}，线性独立使某个有限 jet 矩阵满列秩（否则有限维关系空间的下降链稳定于非零共同关系）。选出同一个非零 minor；Q_N^m 清它分母。复界仍有 factorial 主项，且上面证明没有统一随 L 的有效首次非零阶。故**尚无净乘积公式矛盾**。特别不能因线性总分母和非零性就声称 G1 解决，不能从 Borel 归一的复收敛免费推出 Borel 系数的整性。

## 6. 精确剩余

本次固定级数不改变原曲线、原 f_d 或通常 Kummer 假设；原反设通过 R32 真整性进入 (7)，不依赖尚未公认的外部算术长度命题。已真正去除 moving b 的重复分母和 native 多项式列的坐标问题，但替换了 Padé 族，因此必须重建定量零估计与支付 factorial 复主项。下一步应优先检查能否利用 Bernoulli 乘子的特殊结构、原两行最靠近的实际极点和 Borel 变换取得同一矩阵的净高度，而不是追加单素判据。G1 仍为每个有限 S 外存在原成功研究 p；G2 原同一曲线余有限 p 的 Sha[p]=0 及有限例外主部处理仍未证明。

来源（均为公开课题内已登记原文）：Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md (末两节)，R33-algebraic-independence-of-the-two-original-difference-towers.md (§1)，Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md (原 f 及整 Amice)，Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md ((2)–(4) 固定域)，GPT62-ShaPair-JetWeight-20261214-f6b4/results/R1-weighted-native-period-coordinate-and-shift-exterior-budget.md (引理1)。Bernoulli 测度矩与逆 Euler 估值、全局分母及 native 独立证明均在本稿从头给出。未查尽所有同时在做的同行最新结果，不保证先权。
