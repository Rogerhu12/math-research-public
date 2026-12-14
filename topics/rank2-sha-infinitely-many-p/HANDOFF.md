# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：10169f1b327779f60fe659014376661e1c0e9d68

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3301、3305、3309、3313 已把原二阶模符号写为同一固定半阿贝尔一动机的 Frobenius 行列式：
$$
 H_q(g)=c_p\mathcal D_{q,p^a}(g)\pmod{p^a},\qquad
 v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty].
$$
这里 $p^a\mid q-1$，$c_p$ 对所有 $q$、所有深度相同；全分裂单位楔分支上行列式为单位。整个通常群无限时约定长度为无穷。须证 $c_p\ne0$ 的素数无限，或以一个非零有理数统一它们。R3325、3329 给完整原符号分布的一致速度，但不限制这些局部长度，不能据此断言成功支撑无限。

R3438、3450 的两个固定秩零源在真旧极投影下给 $K(X-Y)G_{225}(z+Y)$。R3454 可在精确行列式商中消去两两极点；R3333 则证明原始核矩阵在一维与平衡 CM 指标上的分母高度分别至少为 $m^{3-\varepsilon}$ 与 $m^{5/2-\varepsilon}$，不能为这些未取商矩阵使用二次高度。R3458 在每个真范数壳上有高度 $O(m\log m)$ 的非零小子式，仍须控制回到整个原符号时的求和抵消。

R3466 以平方根大小真尖点写出完整原二阶量，整矩阵末二个 Smith 因子准确为 $\gcd(n,2H_q)$ 与 $n^2/\gcd(n,2H_q)$。R3470 说明全部平方自由 Euler 范数相容本身允许任意原始素层种子。R3474 的[真实双素数表](notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md)及其完整 primitive 在特征零满秩，并在无界研究素数处保留满秩。R3478 的[两个真混合角](notes/2026-12-14-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md)在原恒等 Frobenius 支回收单位乘 $([h]^{-1}-[h])\Theta_q$；其旧三阶正是原 $H_q$ 的单位倍数。须独立证明这个指定分次非零，不能用其他旧角色或更高阶的秩代替。

R3856、3860 在同一普通 Poincaré 家族保留原两个 Kummer 方向。R3864、3868 的整个秩零 deck 矩阵可逆，但反对角上的交换子全落在核因子，原商的相位为一。R3872 的[真实相对边界](notes/2026-12-14-a-nontrivial-relative-poincare-boundary-arbitrarily-close-to-the-analytic-origin-with-the-entire-native-unit-wedge-on-a-positive-density-branch.md)能在原单位楔分支逼近原点；归一后的幅值仍是原中心。R3876 用固定原有理点的有限多个真倍点上的一个当地 Kummer 类逐位读出 $H_q$。须给出这一个原读数的独立非零，或将局部比例统一为固定非零有理数。

R3903、3907 的同一未平移源产生单一普通级数，其共同分母的多项式指数恰是全部成功普通中央阶的缺额和。R3911 给一对真正整数 Frobenius 和，兼顾固定复周期与原中心的普通精度；R3919 以两个真低权列去掉整个主阶额外成本。R3923 的[最小正坐标](notes/2026-12-14-the-exact-first-exponential-saving-in-the-minimum-positive-ordinary-test-from-the-true-local-residues-and-the-full-adjacent-column-lattice.md)进一步准确给出首个指数节省 $\sum_{d_p<4}(4-d_p)\log p/(4p)$。仍须独立证明成功素支撑无限；正性、尾列的当地饱和及有限次首项节省尚不够。

## 接续规则与其他原接口

R3788 的 $89$ 单位锚已经在原恒等 Frobenius 分支成立。R3776、3780 已证明固定定标一动机必须容纳原有理点的两个方向，其他 Heegner 点及 Steinberg 单位的除点不能替代。R3836、3840 的 Betti/Gersten 比较只有相对无穷小类；其绝对有限 Kummer 实现为零。不要重新把这些中间类认作原非零类。

R3867 至3899 的指定 Weber 零、完整零除子和非阿贝尔分歧计算已登记；它们在原二阶系数为零时仍成立。R3720 至3772 的七幂塔、双 Steinberg 升层及深反圆角色已给固定层与真秩一线，仍须回到原平凡角。原两曲线十三端点、正 Hankel/Smith 支撑、单一有理逆级数及模曲线绕行整数的完整接口保存在 [open.md](open.md) 与 [GAPS.md](GAPS.md)；按其中原问题继续，不重复既有结论。

只在公开仓库 Actions 进行数学计算。终端暂离线，继续以仍可用的集成同步；恢复后补实际拉取及 README 差异检查。

## 新增数学结论

### R3474：The actual two-prime cusp table and its complete Euler primitive have maximal tensor rank at all sufficiently large secondary prime conductors

真实双素数尖点表及其完整 Euler primitive 在所有充分大副导子处达到最大张量秩，并在无界研究素数处保持满秩。[完整证明](results/R3474-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md)。

### R3478：Two genuine mixed tame angular readings recover one derived Euler face of the whole original symbol, including the identity-Frobenius branch

两个真混合驯角在原恒等 Frobenius 支上回收完整旧表的一个导出 Euler 面，旧第三系数准确读出原二阶符号。[完整证明](results/R3478-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md)。

### R3482：Three genuine first angles on the highest Euler primitive recover the entire original tame table without losing an old derivative

同一真实四素最高 Euler primitive 的三枚一阶新角，经旧 Fricke 对称无损回收完整原表，旧二阶直接给原二阶读数。[完整证明](results/R3482-three-genuine-first-angles-on-the-highest-euler-primitive-recover-the-entire-original-tame-table-without-losing-an-old-derivative.md)。

### R3876：One local Kummer class of true Gersten residue values at multiples of one original point recovers every digit of the quadratic symbol

固定原有理点的有限多个真倍点上的 Gersten 值之单一当地 Kummer 类，以显式整数权和精度损失逐位恢复原二阶符号。[完整证明](results/R3876-one-local-kummer-class-of-true-gersten-residue-values-at-multiples-of-one-original-point-recovers-every-digit-of-the-quadratic-symbol.md)。

### R3880：One tame-admissible CM triple gives both the original polar projection and the native generalised Kato class

满足已发表定理 tame 条件的一组固定 CM 三重积，同时给原物理极点投影与原广义 Kato 类；后者尚差一个可能为零的当地标量。[完整证明](results/R3880-one-tame-admissible-cm-triple-gives-both-the-original-polar-projection-and-the-native-generalised-kato-class.md)。

### R3915：A positive common integer for all ordinary central windows with the exact half-factorial cost left after inert division

同一对真实正整数同步保留全部普通中央窗口，逐权锁定并剥去惯性因子后有精确半阶乘成本。[完整证明](results/R3915-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md)。

### R3919：Two genuine adjacent columns remove the entire leading excess from the simultaneous positive ordinary test

两枚真正低权相邻列以正整数模格约化去掉同步普通测试的整个主阶额外成本，并保留原中央精度及复周期逼近。[完整证明](results/R3919-two-genuine-adjacent-columns-remove-the-entire-leading-excess-from-the-simultaneous-positive-ordinary-test.md)。

### R3923：The exact first exponential saving in the minimum positive ordinary test from the true local residues and the full adjacent-column lattice

真实相邻列的完整格给最小正测试的精确首个指数节省，由原成功普通中央阶的加权缺额和完全决定。[完整证明](results/R3923-the-exact-first-exponential-saving-in-the-minimum-positive-ordinary-test-from-the-true-local-residues-and-the-full-adjacent-column-lattice.md)。

### R3927：The linear height excess of the original top weight after full height-two inert division and the largest four-node ordinary budget

剥去全部高度二惯性共因子后，原顶权整数对最大四节点普通预算仍有精确且严格正的线性高度余量。[完整证明](results/R3927-the-linear-height-excess-of-the-original-top-weight-after-full-height-two-inert-division-and-the-largest-four-node-ordinary-budget.md)。

### R3931：The two exact zero moments halve the original ordinary interpolation window and determine the compulsory content of its source coefficients

原测度的两个精确零矩把四阶普通精度的真实节点窗口减半；同时精确付出源系数中强迫存在的双零公共因子。[完整证明](results/R3931-the-two-exact-zero-moments-halve-the-original-ordinary-interpolation-window-and-determine-the-compulsory-content-of-its-source-coefficients.md)。
