# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ad44e300a9a301e373a12fa472dbcbb7573374c7。

## 近期已证明

- [**R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target**](results/R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target.md) 已证明。普通异常剩余 a_p(A)=±1 时，全部原始标记除点扩张的分歧次数与其他情形相同，剩余次数恰为 p。用上三角核深度 c 决定循环因子，在 0<c<n 时一条 n 阶指数分成 n−1 与 1。

- [**R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports**](results/R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md) 已证明。修正主同余塔比例界 §1 中未经证明的辅助层不分歧断言。对可能的驯惯性逐阶计算 Brauer 特征，恒等元以外乘积均零，故每阶重数 b/n，原扣除量与结论不变。

- [**R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field**](results/R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md) 已证明。整 B2 的 v₅J≥3 支上，五挠正负对域、直线域、射影域各有明确处处不分歧扩张，所有 q<p²/16 的上方素理想全分裂。射影像有三阶元且不含于非分裂正规化子时，次数分别为四、二、二。

- [**R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime**](results/R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime.md) 已证明。去掉一条线后的微分差映射在两个分支各自双有理且像不同。只记一个 Hodge 提升，用相邻长度相消及到达碰撞，把单层精确生成降至 1+上取整(log_r p+6)，域次数 O_r(p³)，全深度最多十个原组合，超奇异目标最多四个。

- [**R2119-exact-inertia-over-the-entire-torsion-tower-at-a-nonanomalous-ordinary-target**](results/R2119-exact-inertia-over-the-entire-torsion-tower-at-a-nonanomalous-ordinary-target.md) 已证明。普通约化且 a_p(A) 不为正负一时，原始同层标记除点的整个局部平移群在固定无限扭点的惯性上取到，每个深度 m_i 贡献两条形式群循环因子。深度 n 单个位恰需 2 乘 m_i 小于 n 的指标数个输入。

- [**R2119-an-explicit-logarithmic-layer-and-at-most-nineteen-original-combinations-for-every-depth**](results/R2119-an-explicit-logarithmic-layer-and-at-most-nineteen-original-combinations-for-every-depth.md) 已证明。在附三和 p 处标架的四元数图上计非回退路，m≥4log_r p+2log_r(2+log_r p)+8 即可同时恢复完整局部格和异常剩余。取此首个上界层，至多 19 个原标记组合在每个深度都够，辅助曲线超奇异时至多 9 个。

- [**R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target**](results/R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md) 已证明。辅助椭圆曲线 A 在 p 也超奇异时，所有高层原标记在局部挠点域上产生的 Kummer 群全部来自惯性，初层次数 p²，全塔初等指数为 0 与各 ⌊iδ⌋。利用局部二次整数环，仅需 e+⌊log_{p²}(D_b/(2e(1−p^{−2})))⌋ 个全局组合。

- [**R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction**](results/R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction.md) 已证明。任一充分高的 b 层只取至多 7+⌊log_p D_b⌋ 个整数组合，就在所有 p 位置和每个深度同时生成所需局部群。所添除点的相对次数精确为 p^{2nd}，普通类群商中同层未选的全部方向也保留完整深度。

## 当前缺口和工作文件

局部扩张的三个约化情形均已计算。仍须把原始全局类群商同这些深度同时比较。

单个位的最小次数不足以独立限制全局类数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
