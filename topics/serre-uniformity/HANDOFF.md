# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4106400f003a87a84769ae958655b074809d705d。

## 近期已证明

- [**R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre**](results/R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) 已证明。每条整 j 的原异常曲线，即使 H 仅为 p 的常数倍，除 p^{o(1)} 个极化外，有理双切有两个不同接触，第三投影 S 非挠。写 L=log|Q|^{-1}/p，则其复 Tate 代表满足 log|u−1|=−L min((n+1)/2,l₁,l₂)+O(L+log p)。精确求和短方向的椭圆 theta 函数，由高斯映射的同一纤维直接恢复接触差，排除相邻项消去。

- [**R2119-split-primes-just-above-the-square-root-when-the-first-eighth-is-sparse**](results/R2119-split-primes-just-above-the-square-root-when-the-first-eighth-is-sparse.md) 已证明。若 D 的 1/8 次方以下每个固定正指数处原始理想数均有幂节省，则 √D 上方任意固定小指数区间都有满指数分裂素数，实际增强乘积 ≤D^{1/4+o(1)}。对超过四分之一次方的实际反序列，每个极限素数测度在归一化 (0,1/2) 都有正质量。用卷积对数在 2 的精确公式和加权三重交叠下界证明。

- [**R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts**](results/R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts.md) 已证明。非整 j 的指定有理接触点中取 m=p^{1/2+o(1)} 个整数独立点，若模 p 秩 d=o(m)，则任何承载固定正比例高度的极点集至少含 p^{2−o(1)}/(d+1) 个素数。惰性极点总质量和无穷处质量分别至多 H(d+1)p^{−1+o(1)}。因而真极点数 ≤p^{3/2−ε} 时模 p 秩至少 p^{1/2−o(1)}。用 Bernoulli 正傅里叶级数的相邻奇偶次矩比较，允许任意多扭曲。

- [**R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count**](results/R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) 已证明。每条非整 j 的原异常曲线在实际有理双切给出的多二次域上都有至少 p^{1/2−o(1)} 个线性无关点，无 Cartan 类数、极点数、可提升性或扭曲个数假设。S 个不同首项深度的整数关系，最浅非零系数被整个分母的 p 次根整除。另在真极点数 ≤p^{1/10−δ} 时，相应扭曲直和的模 p 秩也至少 p^{1/2−o(1)}。

- [**R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole**](results/R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md) 已证明。非整 j 时除 O_η(p^η) 个 2p 图极化外，有理接触差的第三投影非挠。在每个真极点 q，其二倍的 Tate 代表 u 满足 v_q(u−1)=min(⌊n/2⌋,l₁,l₂)·(−v_q(j))/p。用对数微分在两条短平行边的乘法常数消去全部低阶误差，比较两个首项。无需可提升假设。

- [**R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre**](results/R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) 已证明。普通类群共值理想障碍的精确临界指数为 1/4，允许任意非单位共同值。对整坐标的高次多重线性式，抽出部分槽位换成列乘积理想的两条短基向量，保持列整除和其余位置的模 P 降秩。达界构造证明只靠此假设不能再降。

- [**R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift**](results/R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md) 已证明。非整 j 时唯一有理双切在每个真极点的两个接触各自有理，精确确定退化图位置。若这一条的接触差能在有界次数域上提升，大最小值时第三因子有高度 O(H/p) 的有理非挠点，所有 Cartan 惰性极点总质量为 O(H/p^{1/3})，单个极点及无穷处为 O(H/p^{1/5})。用两条平行边的周期排除奇数长度时可能的移动。

- [**R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds**](results/R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds.md) 已证明。固定真极点数上界且二元最小值至少 p^α（2/5<α<1/2）时，若同一扭曲同一射影边界线上有 b≥p^ν 个实际极化，则两边各有非挠有理点，高度至多 p^{1+o(1)}H/b²。第三坐标都是一个原始点的倍数。二元侧若短点不生成指定直线则有两个独立短点。不设秩上界。

## 当前缺口和工作文件

整 j 现在也有无条件的垂直坐标分离，仍缺少与此矛盾的实际有理点限制。分歧与不同二次扭曲的联系尚未控制其总秩。

用不同复深度的对数支配和格点打包，在同一组指定扭曲上同时求整 j 的整数秩和模 p 秩。比较每个原点所需的不同接触域和水平投影。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
