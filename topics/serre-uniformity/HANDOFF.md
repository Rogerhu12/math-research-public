# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：86fecad1d6ee3cbaa040faf43b8f9dc8f997f3d1。

## 近期已证明

- [**R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted**](results/R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted.md) 已证明。整 B2 不加五处限制，全部 37<ℓ<p²/16 且 ℓ≡1 mod 3 同时任取深度。相应非分裂 Cartan 直积固定域删去所有小素数和所有三次缺陷素数后，普通类群仍满射到整个射影 Cartan 直积，首层二秩至少渐近 p²/(64 log p)。

- [**R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower**](results/R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md) 已证明。固定一个接收素数后，在同一非空 Frobenius 条件中，相对自然密度一的另一素数与它组成的固定对在所有充分高层给出正比例不可除 Sha。单项在密度一集合上至少有正的标准化上极限。

- [**R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes**](results/R2119-a-positive-proportion-of-nondivisible-tate-shafarevich-classes-for-pairs-of-fixed-receiving-primes.md) 已证明。非循环第二层上取一个固定兄弟型，可选 p 个固定接收素数，任意两者之积的不可除 Sha[p] 重数在每个充分高层均至少占塔次数的正常数比例。逐层至多一项低于一半下界。

- [**R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower**](results/R2119-realizing-full-traces-of-alternating-differences-in-the-wild-projective-tower.md) 已证明。在主同余塔上把两个接收层的实际二次提升配对之差延拓到不加 p 处条件的加性空间，证明与限制及核转移相容。在任一指定层，通过交换子同时实现任意交替型的全群迹。

- [**R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target**](results/R2119-inertia-residue-degree-and-the-change-of-elementary-divisors-at-an-anomalous-ordinary-target.md) 已证明。普通异常剩余 a_p(A)=±1 时，全部原始标记除点扩张的分歧次数与其他情形相同，剩余次数恰为 p。用上三角核深度 c 决定循环因子，在 0<c<n 时一条 n 阶指数分成 n−1 与 1。

- [**R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports**](results/R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md) 已证明。修正主同余塔比例界 §1 中未经证明的辅助层不分歧断言。对可能的驯惯性逐阶计算 Brauer 特征，恒等元以外乘积均零，故每阶重数 b/n，原扣除量与结论不变。

- [**R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field**](results/R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md) 已证明。整 B2 的 v₅J≥3 支上，五挠正负对域、直线域、射影域各有明确处处不分歧扩张，所有 q<p²/16 的上方素理想全分裂。射影像有三阶元且不含于非分裂正规化子时，次数分别为四、二、二。

- [**R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime**](results/R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime.md) 已证明。去掉一条线后的微分差映射在两个分支各自双有理且像不同。只记一个 Hodge 提升，用相邻长度相消及到达碰撞，把单层精确生成降至 1+上取整(log_r p+6)，域次数 O_r(p³)，全深度最多十个原组合，超奇异目标最多四个。

## 当前缺口和工作文件

直积的基域随整个辅助集合变化，不能把这些循环商计入同一个低次数域。

继续从不同辅助素数的共同分歧支撑及原曲线的同一实现找限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
