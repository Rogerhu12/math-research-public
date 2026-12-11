# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e96c1363ba614b298b1b017fae4cf568d32efddf。

## 近期已证明

- [**R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target**](results/R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md) 已证明。辅助椭圆曲线 A 在 p 也超奇异时，所有高层原标记在局部挠点域上产生的 Kummer 群全部来自惯性，初层次数 p²，全塔初等指数为 0 与各 ⌊iδ⌋。利用局部二次整数环，仅需 e+⌊log_{p²}(D_b/(2e(1−p^{−2})))⌋ 个全局组合。

- [**R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction**](results/R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction.md) 已证明。任一充分高的 b 层只取至多 7+⌊log_p D_b⌋ 个整数组合，就在所有 p 位置和每个深度同时生成所需局部群。所添除点的相对次数精确为 p^{2nd}，普通类群商中同层未选的全部方向也保留完整深度。

- [**R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue**](results/R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) 已证明。任一充分高单层在 p 的局部像精确为完整非分歧部分与各分歧方向 p^{iδ}O₀，指数 p^{2∑⌊iδ⌋}。即使辅助曲线剩余群有 p 挠也成立。固定截断上的二阶变形给出只依 p,r 的统一起始层。

- [**R2119-all-intermediate-fields-and-the-sharp-cube-root-exponent-for-the-fixed-target-sibling-quotient**](results/R2119-all-intermediate-fields-and-the-sharp-cube-root-exponent-for-the-fixed-target-sibling-quotient.md) 已证明。对任意奇素数 r 和 PGL₂(Z/r^u) 的任意子群，射影线轨道数至多为指数的立方根乘只依 r 的常数。把固定辅助曲线的类群商降到任意中间域，精确保留两倍新旧轨道数差的全深度因子，所得指数 1/3 最优。

- [**R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports**](results/R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md) 已证明。固定非循环第二层输入后，对主同余群环任意饱和左理想，外部秩和未由其零化类贡献的加性 Sha 之和有全塔次数量级下界。若加性 Sha 像为小量，有理点须承载至少 1−4/(p+1)−o(1) 比例的末层特征。证法用全局单位及误差为 s² 的群环逼近。

- [**R2119-three-separate-cm-contact-products-and-their-split-frobenius-tests-on-the-odd-cubic-unit-line**](results/R2119-three-separate-cm-contact-products-and-their-split-frobenius-tests-on-the-odd-cubic-unit-line.md) 已证明。在奇 c 的实际浅层，判别式 −12 接触和 −27 的两个接触因子各自强迫 p²/log³p 量级的非三倍素数乘积。三个因子的分裂素数均有两项精确立方测试，并在非同构情形有带 p 整除的范数表示。

- [**R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree**](results/R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree.md) 已证明。在原曲线给定前只依 p,r 作一次有界次数可解预选，即可在所有高层同时得到去掉 p 和真极后的全深度类群商。固定 n 时 p^n 阶以上循环因子的个数至少为域次数立方根量级。

- [**R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers**](results/R2119-any-one-sufficiently-high-sibling-layer-supplies-the-entire-local-input-for-all-the-other-high-layers.md) 已证明。固定异常 p 与 r=17 或 19，在 p 进局部完备群里，任一充分高单层的未除增强标记生成整塔全部末边点。所选单层除点可使其余所有高层同时在 p 及全部真极分裂，普通类群商保留每层完整深度。反向边的 Atkin–Lehner 关系消去奇偶限制。

## 当前缺口和工作文件

辅助曲线可能普通，须另行区分剩余 p 挠和有限平坦扩张的局部行为。

比较普通分支的形式群与剩余群，尤其加入挠点域后尚存的惯性平移。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
