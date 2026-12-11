# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e36ee3f3ae1a302b9d53795349e0a23345b6f252。

## 近期已证明

- [**R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles**](results/R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles.md) 已证明。双零分支在真极点用阶乘归一化与同色多项式插值，把泰勒秩推进到可比 p² 的阶。每个射影向量的总权重 ≪ H/min(p²,(pH/log p)^{2/5})，给出无指数损失的 H≫p^{7/3}log p。H≥p⁴log p 时所需向量占整个射影平面的正比例。

- [**R2119-disjoint-rational-supports-of-dyadic-class-characters-with-a-growing-splitting-range**](results/R2119-disjoint-rational-supports-of-dyadic-class-characters-with-a-growing-splitting-range.md) 已证明。对每个 h≥6 得次数 ≤6·4^h 的可解闭包基域，原 K 给非平凡普通二次类域。不同 h 能探测到各自类特征的有理素数集合逐对不交，非极点必有 v₂(a_q)=h 和 q≥4^{h−1}p²，真极点必有 v₂(q+1)=h。全部层可用同一二次改基删任意有限素集。

- [**R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings**](results/R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) 已证明。整 J、三个符号 K=D=K₃ 且模四在非分裂正规化子内时，Pell 指数模 26165522663340060 只余 0、1、−1、−2、−3，各行又强制 p 惰于相应的五个 CM 域之一。故 p≥167 在五域全分裂时排除此支，三不分歧只需后四域。

- [**R2119-all-admissible-receivers-in-the-single-factor-estimates**](results/R2119-all-admissible-receivers-in-the-single-factor-estimates.md) 已证明。单接收因子的不可除 Sha 维数两界扩至全部可用接收素数，其在有理素数中自然密度为 (p−3)/p。按残余 Frobenius 阶与首次非零主同余层分层，去掉在 K₁ 分裂以及首位非零的限制。

- [**R2119-the-fixed-small-prime-class-test-in-degree-at-most-forty-eight**](results/R2119-the-fixed-small-prime-class-test-in-degree-at-most-forty-eight.md) 已证明。对有限多个 j 以外，射影五挠满或七、十一挠同时满。由三个小素数的混合模曲线属表和 Faltings，固定辅助素数的非极点分裂类域测试降至次数 ≤48，可从固定挠域与固定二次域中取基域。

- [**R2119-an-error-of-order-one-over-the-exceptional-prime-for-a-single-receiving-factor**](results/R2119-an-error-of-order-one-over-the-exceptional-prime-for-a-single-receiving-factor.md) 已证明。单一接收素数的一致计数结论和任意预定子列的密度一上极限下界均加强到 k/|N|−866/(p+1)。证明将提升配对泛函限制到测试行，再在全部加权次数上计数，损失从 O(p^{−1/3}) 降到 O(1/p)。

- [**R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four**](results/R2119-an-odd-sign-coset-of-nonzero-dyadic-traces-and-a-solvable-class-field-base-of-degree-at-most-twenty-four.md) 已证明。在旋转符号与二进像的联合群中取一个负号陪集，使每个元素的迹有同一有限二进阶。原三纤维全分裂二次类域的基域次数降到 24，正规闭包可解且对数判别式 o(H)。二挠像有换位时小素数全分裂界提高至 p²，满 S₃ 且旋转域包含在二分点域时次数至多 12。

- [**R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height**](results/R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md) 已证明。在原射影塔上把成对接收改成单个接收，不可除 Sha 的维数下界系数趋于 1/2。接收素数计数上界和塔高分别充分大时，低于指定系数减任意固定正数的比例一致趋零。每条预定无限子列上，密度一的固定接收素数满足同一下界的上极限版本。

## 当前缺口和工作文件

向量族可能覆盖整个射影平面。单向量界尚未排除全部真极点。

继续对两椭圆纤维和同一直线上的多组真极点研究高阶插值。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
