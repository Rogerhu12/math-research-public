# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：867cc207e9fc0388ebb9af981be15939fd6d9c75。

## 近期已证明

- [**R2119-moving-angular-moments-and-a-nearly-cubic-discriminant-product-at-integral-points**](results/R2119-moving-angular-moments-and-a-nearly-cubic-discriminant-product-at-integral-points.md) 已证明。把角均方推广到两个变化 Hecke 指标。对任一可用行和 D≤p^{3−ε}，一个最大阶型内有至少 p^{1−o(1)}D^{−1/3} 个有挠投影系统，原无穷高度至多 p^{1+o(1)}D^{1/3}。故整点必有 D|disc K|^{3/2}≥p^{3−o(1)}。全有理点在固定 K 上导子至少 p^{7/3−o(1)}，密度一时至少 p^{3−o(1)}。

- [**R2119-all-rational-heights-in-the-nearly-cubic-binary-conductor-window**](results/R2119-all-rational-heights-in-the-nearly-cubic-binary-conductor-window.md) 已证明。对任意 p 在两条适用二次行且去 p 导子 D≤p^{3−ε} 时，证明全部有理 j 的高度 O(p² log p)，包含所有真分母。原始最大阶共轭中必有秩零系统。同一尖点的整微分把每个真极点深度除以 2p 转化为首槽整除，将所有素数一次合入同一个圆分范数。由此排除该窗口全部非整双零原点。

- [**R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window**](results/R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window.md) 已证明。对满足 2^{ω(p−1)}≤log(p)/10 的每个素数，任一指定尖点、任一允许剩余特征和两种奇偶性下均有最大允许阶的非零首项。用倍乘差逐个强制所选素因子，经平方号模式消除抵消。由整块临界值共轭和角均方，得到密度一的素数上两条可用行的去 p 导子下界 p^{3−ε}，并给任意 p 按指定素幂积计的版本。

- [**R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window**](results/R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window.md) 已证明。把逐尖正特征下界提高到 p 的三次根。对次数一与二相位乘积做坐标反射，除至多 p^{1/2+o(1)} 个小阶角色外，两个相位的支撑分别落在同一三重积集。用加法平移在正密度参数上恢复纯 Fourier 子矩阵，其秩线性。故两条可用行的原非整点去 p 导子必超过 p^{7/3−ε}。

- [**R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator**](results/R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md) 已证明。对 R1923 两条可用二次符号行，把原有理非整点的去 p 导子下界由二次除对数提高到 p^{9/4−ε}，含偶导与 p 分歧。完成 Petersson 和后，随角特征变化的矩阵二范数至多 √2，消失角色数至多 p^ε(1+D/p²)。与每个实际分母尖点至少常数倍 p^{1/4} 个失败角色矛盾。

- [**R2119-a-uniform-fourth-root-of-surviving-cusp-types-by-two-representations-of-a-phase**](results/R2119-a-uniform-fourth-root-of-surviving-cusp-types-by-two-representations-of-a-phase.md) 已证明。对两种奇偶性都把逐尖逐素的首项非零角色数下界提高到 p 的四次根。用两个不同分解表示同一相位并相减，直接得到纯加性相位和纯倒数相位的差。偶支再作一次消元，奇支把两个奇偶的 Gauss 和关系送入二次倍乘公式。所有论证在固定剩余域进行。

- [**R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic**](results/R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic.md) 已证明。对每个指定尖点和两种正规化子奇偶性，在任意特征不除 2p(p−1) 的剩余域中，主系首项非零的乘法角色数至少 ((p−1)/4)^{1/10}。加性 Fourier 后配对相位 y 与 1/y，用 1、7、10 三个次数得到纯倒数加性角色的偶和。故原非整点在 R1923 每条适用行都迫使至少常数倍 p^{1/10} 个角色的整个实际新空间中心消失。

- [**R2119-the-cubic-ring-conductor-and-quadratic-separation-of-successive-prime-supports**](results/R2119-the-cubic-ring-conductor-and-quadratic-separation-of-successive-prime-supports.md) 已证明。原二挠符号域等于奇判别式 K 时，合格素数 q 的 Frobenius 在三次环类角色的奇导子 m 对应的阶中，故 4q≥|D_K|m²。除 p 外整个 m 必整除约化自同态环的导子，p 处若不足则由 Frobenius 标量补足。任一正深度 a 的同一轨道再碰另一分裂素数 r，必有 4r≥|D_K|m²q^{2a}，并给出 r 的严格同余和二挠分裂条件。

## 当前缺口和工作文件

变化 K 时新的整点判据允许两个判别式同时增长。固定 K 时仍须排除任意大导子及根号错误的分支。

考察非交换二挠标准表示对普通二次行失效时的限制，同时扩充其余辅助层的角均方。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
