# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5cf274edf9fcf21b0745604927da94833a0f497c。

## 近期已证明

- [**R2119-an-explicit-antiderivative-for-the-entire-inert-power-test**](results/R2119-an-explicit-antiderivative-for-the-entire-inert-power-test.md) 已证明。惰性 p=6k−1 的第一阶分点多项式分解中 c 恰为 A 最高系数的逆，B 恰为 −A/6 的零常数原函数。再保留一阶并作 p−2 次微分消去全部未知高次项。只需 O(p) 次素域运算即可在原超奇异值直接检验。

- [**R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower**](results/R2119-simultaneous-ordinary-class-quotients-of-arbitrarily-large-prescribed-rank-on-the-entire-original-torsion-tower.md) 已证明。预给任意有限批辅助素数 r≥17 后，充分大异常 p 强迫预置域和原分点塔上普通类群按范数的逆极限有秩 2∑r g(X₀(r)) 的指定商，已去掉 p 和全部真极类。可超过任意预定常数。

- [**R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level**](results/R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level.md) 已证明。对任意固定有限批素数层 r≥17 及其全部新形式商，只要原增强标记在 p 上某一个系数素位可除，就在 o(H) 以外真极同时强迫原射影域及该系数素位全部挠点完全分裂。几何常数与 p 无关。

- [**R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes**](results/R2119-a-small-marked-lifting-space-and-the-required-unmarked-global-classes.md) 已证明。在非循环第三层以上，即使允许标记内任意加性修正，每重数至多 2p^{i−2}+1 维新的乘法行能在标记内完整提升，故未标记的乘法或加性全局空间须合计至少 (j+O(1))p^{i−2} 维。并精确确定新乘法深度条件的联合核。

- [**R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it**](results/R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it.md) 已证明。固定任意非退化有理二次多项式 P，P(z) 中指数不被三整除的素数乘积对整数 z 至少有 log|z|/log³log|z| 量级。整 J 的任意有限个相异有理目标中，至多一个的此类乘积低于固定常数乘 √p/log^{3/2}p。固定二挠符号时可对每个非 1728 目标单独给出 p/log³p 下界。

- [**R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors**](results/R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors.md) 已证明。惰性 p=6k−1 时，分点第一阶多项式可精确写成 cS^{2k}(S+1)^{3k}A(S)^{p+1}+B(S)^p，其中 A、B 次数分别为 k−1 和 k。关键是多保留一阶再作 p−1 次不变微分。素域上按二次特征得到两条 4k−1 次式。

- [**R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant**](results/R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant.md) 已证明。惰性异常素数下，若原 Mordell 点可被 p 除，则普通 p 分点多项式归一化后的第一阶项直接在原数 −J/1728 上满足显式等式。二三进修正均由原 J 读取。每一步还有只支撑于真极的有理 p 次幂等式。

- [**R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain**](results/R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain.md) 已证明。用不变微分恒等式把分裂异常素数下的除点幂次检验化为素域上两式。第一式的系数由一阶递推给出，第二式抽取普通 p 分点多项式的稀疏系数。整条链必须留在同一组公共根内，末步落到原超奇异值。

## 当前缺口和工作文件

该显式等式仍需与原曲线模 p 的额外约束结合。检验通过本身不保证存在除点。

比较两种分裂类型中积分递推的共同系数和特殊值，研究超奇异值上同时满足的余量。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
