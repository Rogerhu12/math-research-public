# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：74a037d32e1292c12b245ef93c0fd7c00acd5db2。

## 近期已证明

- [**R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it**](results/R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it.md) 已证明。固定任意非退化有理二次多项式 P，P(z) 中指数不被三整除的素数乘积对整数 z 至少有 log|z|/log³log|z| 量级。整 J 的任意有限个相异有理目标中，至多一个的此类乘积低于固定常数乘 √p/log^{3/2}p。固定二挠符号时可对每个非 1728 目标单独给出 p/log³p 下界。

- [**R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors**](results/R2119-a-differential-decomposition-of-the-inert-first-order-polynomial-with-two-linear-size-factors.md) 已证明。惰性 p=6k−1 时，分点第一阶多项式可精确写成 cS^{2k}(S+1)^{3k}A(S)^{p+1}+B(S)^p，其中 A、B 次数分别为 k−1 和 k。关键是多保留一阶再作 p−1 次不变微分。素域上按二次特征得到两条 4k−1 次式。

- [**R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant**](results/R2119-at-an-inert-exceptional-prime-the-power-test-is-directly-on-the-original-supersingular-invariant.md) 已证明。惰性异常素数下，若原 Mordell 点可被 p 除，则普通 p 分点多项式归一化后的第一阶项直接在原数 −J/1728 上满足显式等式。二三进修正均由原 J 读取。每一步还有只支撑于真极的有理 p 次幂等式。

- [**R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain**](results/R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain.md) 已证明。用不变微分恒等式把分裂异常素数下的除点幂次检验化为素域上两式。第一式的系数由一阶递推给出，第二式抽取普通 p 分点多项式的稀疏系数。整条链必须留在同一组公共根内，末步落到原超奇异值。

- [**R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths**](results/R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths.md) 已证明。固定 17 与 19 两条非复乘辅助曲线，预选同一组局部生成元后，不论原标记是否可除，普通类群按范数的逆极限都有指定的秩 72 商。任意加入原曲线的分点层及去掉 p 与全部真极均保留，有限层的损失由两个实际可除指数精确截断于所构造的商。

- [**R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences**](results/R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences.md) 已证明。非循环第三层起末轴八次差分使任意完整类在 pD 以上无分歧。对满足此界且乘法有限的类，完整 Kummer 条件等价于乘法单位深度严格超过 (p+2)D。未达新门槛时精确算出加性误差的最后跳。

- [**R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step**](results/R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step.md) 已证明。分裂异常素数的每个原 Mordell 除点满足显式 Eisenstein 域 p 次幂方程，整链只需同一组二三进修正指数。由真实极点符号另得模 p² 的范数限制。对固定修正数据，每个除点的立方横坐标模 p 都落在同一 (p−1)/6 次非零多项式的根中。

- [**R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails**](results/R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md) 已证明。固定 17 或 19 的椭圆商标记不可被 p 除时，预先只依 r,p 选定一个次数为 p 的多项式量级上界的域，与原 r 射影域合成后，普通类群即便去掉 p 和所有真极仍有维数 34 或 38 的指定模 p 商。不需 p 处接触假设。

## 当前缺口和工作文件

这些乘积没有控制各接触素数的重数，尚需与原点的可变高度上界或符号限制合用。

比较同一组 CM 目标的剩余次数与局部符号，保留只允许一个低支撑目标的限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
