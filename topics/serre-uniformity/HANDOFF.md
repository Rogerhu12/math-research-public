# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f4062d3600fb3930219716b18eded919ad9f4203。

## 近期已证明

- [**R2119-the-actual-contact-twist-and-kummer-point-from-fifth-order-theta-data-at-zero**](results/R2119-the-actual-contact-twist-and-kummer-point-from-fifth-order-theta-data-at-zero.md) 已证明。直接在未扭的实际主极化三维簇上，由有理奇 theta 除子在零点的五阶展开算出水平扭曲 χ=τρ。取 Hessian 共轭方向，三次项 Ax³+By³、五次项中 x⁴y 系数 C₄₁ 给出 χ 的有理平方类 −C₄₁/(3A²B)。另用八阶线性系统恢复接触差在正负商中的点，无需反解 Abel 积分。

- [**R2119-cancellation-of-the-fourth-convolution-term-and-split-prime-supply-beyond-the-first-eighth**](results/R2119-cancellation-of-the-fourth-convolution-term-and-split-prime-supply-beyond-the-first-eighth.md) 已证明。在归一化的早期分裂素数供应问题中，证明 2 处卷积对数的四次项成对消去，再用两个三次交叠项将稀疏性所需区间缩至 (0,9/80)。实际增强乘积超过 D^{1/4+ε} 时，每个极限测度在归一化 (0,9/20) 间均有正质量。

- [**R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs**](results/R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs.md) 已证明。不论 j 整性、类数或极点个数，每条原异常曲线在有理双切指定的多二次域上都有至少 p^{1/2−o(1)} 的秩。整 j 时在复共轭的正负两部分各有这么多来自实际匹配的模 p 独立有理点。非整时若模 p 秩丢失，则分母必须有至少 p^{3/2−o(1)} 个不同素因子，且高度几乎全由分裂极点承担。

- [**R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families**](results/R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families.md) 已证明。在 log|j|∞≥cp 的全部原异常曲线上，除 p^{o(1)} 个极化外，Torelli 符号与接触交换符号的乘积在实处等于原椭圆曲线的实 Tate 分裂符号。因此两组匹配有理点分别落在实符号相反的扭曲上，跨极化也不会重合。由复周期虚部和一个偶整数条件排除相反符号。

- [**R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre**](results/R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) 已证明。每条整 j 的原异常曲线，即使 H 仅为 p 的常数倍，除 p^{o(1)} 个极化外，有理双切有两个不同接触，第三投影 S 非挠。写 L=log|Q|^{-1}/p，则其复 Tate 代表满足 log|u−1|=−L min((n+1)/2,l₁,l₂)+O(L+log p)。精确求和短方向的椭圆 theta 函数，由高斯映射的同一纤维直接恢复接触差，排除相邻项消去。

- [**R2119-split-primes-just-above-the-square-root-when-the-first-eighth-is-sparse**](results/R2119-split-primes-just-above-the-square-root-when-the-first-eighth-is-sparse.md) 已证明。若 D 的 1/8 次方以下每个固定正指数处原始理想数均有幂节省，则 √D 上方任意固定小指数区间都有满指数分裂素数，实际增强乘积 ≤D^{1/4+o(1)}。对超过四分之一次方的实际反序列，每个极限素数测度在归一化 (0,1/2) 都有正质量。用卷积对数在 2 的精确公式和加权三重交叠下界证明。

- [**R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts**](results/R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts.md) 已证明。非整 j 的指定有理接触点中取 m=p^{1/2+o(1)} 个整数独立点，若模 p 秩 d=o(m)，则任何承载固定正比例高度的极点集至少含 p^{2−o(1)}/(d+1) 个素数。惰性极点总质量和无穷处质量分别至多 H(d+1)p^{−1+o(1)}。因而真极点数 ≤p^{3/2−ε} 时模 p 秩至少 p^{1/2−o(1)}。用 Bernoulli 正傅里叶级数的相邻奇偶次矩比较，允许任意多扭曲。

- [**R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count**](results/R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) 已证明。每条非整 j 的原异常曲线在实际有理双切给出的多二次域上都有至少 p^{1/2−o(1)} 个线性无关点，无 Cartan 类数、极点数、可提升性或扭曲个数假设。S 个不同首项深度的整数关系，最浅非零系数被整个分母的 p 次根整除。另在真极点数 ≤p^{1/10−δ} 时，相应扭曲直和的模 p 秩也至少 p^{1/2−o(1)}。

## 当前缺口和工作文件

该平方类并无已证的统一支撑上界。需要控制不同极化下其奇赋值同时出现的位置和相互重合，才能限制实际字符数或它们承载的 Kummer 类。

求实际字符分歧在好约化及特殊退化层的贡献，并将除点扩张限制到同一小次数基域的二次扩张上。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
