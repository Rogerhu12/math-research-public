# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：819457773db9f960cee2492bf094232fc628c0cf。

## 近期已证明

- [**R2119-a-dual-large-sieve-for-the-binary-rankin-moment-and-a-near-linear-density-one-bound**](results/R2119-a-dual-large-sieve-for-the-binary-rankin-moment-and-a-near-linear-density-one-bound.md) 已证明。按原二挠权一形式的真实尖宽分组，倒换尖点后用分数间距和大筛，将标准表示消失角数压至 C p^{o(1)}/L(1,χ)²。上一条两类有理原点的三次域判别式下界提高至 p^{1/3−ε}，密度一时为 p^{1−ε}。整点不需符号条件，只要二挠像为 S3 即有有效近线性下界。

- [**R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation**](results/R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation.md) 已证明。对原二挠域为 S3、二次子域虚，且二不分歧并在二次域惰性或二处惯性二阶的所有曲线，证明一个非零二挠点所生三次域的判别式 C≥p^{1/6−o(1)}，有效指数 2/15。密度一时为 1/2 和 2/5。用标准表示对应的三次反圆分角色消去同一原点的投影，真极点的整首项和整点的 S 单位界分别完成两支。

- [**R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation**](results/R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation.md) 已证明。用整个 S3 标准表示作 Rankin 扭曲。二次子域为虚、二在二挠域不分歧且在符号域惰性，或二处惯性二阶时，对 C≤p^{1/4} 的标准表示导子，偶主系中未检出中心非零的角角色至多 Oε(C^{2+ε}p^ε)。保留二旧修正、真实局部符号和所有公因子。有效版本把 C 指数改为 5/2。

- [**R2119-moving-angular-moments-and-a-nearly-cubic-discriminant-product-at-integral-points**](results/R2119-moving-angular-moments-and-a-nearly-cubic-discriminant-product-at-integral-points.md) 已证明。把角均方推广到两个变化 Hecke 指标。对任一可用行和 D≤p^{3−ε}，一个最大阶型内有至少 p^{1−o(1)}D^{−1/3} 个有挠投影系统，原无穷高度至多 p^{1+o(1)}D^{1/3}。故整点必有 D|disc K|^{3/2}≥p^{3−o(1)}。全有理点在固定 K 上导子至少 p^{7/3−o(1)}，密度一时至少 p^{3−o(1)}。

- [**R2119-all-rational-heights-in-the-nearly-cubic-binary-conductor-window**](results/R2119-all-rational-heights-in-the-nearly-cubic-binary-conductor-window.md) 已证明。对任意 p 在两条适用二次行且去 p 导子 D≤p^{3−ε} 时，证明全部有理 j 的高度 O(p² log p)，包含所有真分母。原始最大阶共轭中必有秩零系统。同一尖点的整微分把每个真极点深度除以 2p 转化为首槽整除，将所有素数一次合入同一个圆分范数。由此排除该窗口全部非整双零原点。

- [**R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window**](results/R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window.md) 已证明。对满足 2^{ω(p−1)}≤log(p)/10 的每个素数，任一指定尖点、任一允许剩余特征和两种奇偶性下均有最大允许阶的非零首项。用倍乘差逐个强制所选素因子，经平方号模式消除抵消。由整块临界值共轭和角均方，得到密度一的素数上两条可用行的去 p 导子下界 p^{3−ε}，并给任意 p 按指定素幂积计的版本。

- [**R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window**](results/R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window.md) 已证明。把逐尖正特征下界提高到 p 的三次根。对次数一与二相位乘积做坐标反射，除至多 p^{1/2+o(1)} 个小阶角色外，两个相位的支撑分别落在同一三重积集。用加法平移在正密度参数上恢复纯 Fourier 子矩阵，其秩线性。故两条可用行的原非整点去 p 导子必超过 p^{7/3−ε}。

- [**R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator**](results/R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md) 已证明。对 R1923 两条可用二次符号行，把原有理非整点的去 p 导子下界由二次除对数提高到 p^{9/4−ε}，含偶导与 p 分歧。完成 Petersson 和后，随角特征变化的矩阵二范数至多 √2，消失角色数至多 p^ε(1+D/p²)。与每个实际分母尖点至少常数倍 p^{1/4} 个失败角色矛盾。

## 当前缺口和工作文件

角平均依赖三次域判别式的大小，不能直接处理无界变化的域。实二次子域时还缺从标准扭中心非零到有理秩的通道。

继续处理二进型及非整分母的联动，并研究原射影分点塔在最小反圆分底上的精确未分歧商。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
