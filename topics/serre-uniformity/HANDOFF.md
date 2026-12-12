# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：48a7add95bb0490e66d494ff6dca51db0709cea4。

## 近期已证明

- [**R2119-the-total-saturation-index-and-a-uniform-depth-for-the-contact-class-group-quotients**](results/R2119-the-total-saturation-index-and-a-uniform-depth-for-the-contact-class-group-quotients.md) 已证明。m=p^{1/2+o(1)} 个独立垂直接触点在各自有理扭曲中饱和的 Smith 指数 b_i 满足平均值 ≤1/2+(1/4)log_p(m(m+s+1))+O((1+log_p(s+1))/√log p)，s 为极点数。在 s≤p^{4k−5/2−ε} 时，第 k 层已强制 p^{1/2−o(1)} 个非零类群方向，k 固定。对任意 s 给出过渡深度。

- [**R2119-a-half-power-tate-module-quotient-of-split-class-groups-at-every-actual-curve**](results/R2119-a-half-power-tate-module-quotient-of-split-class-groups-at-every-actual-curve.md) 已证明。全部整及非整原点都强制类群范数逆极限有至少 p^{1/2−o(1)} 秩的指定 Tate 模商，在 p 和所有真极点全分裂。每层基域次数 ≤32(p²−1)p^{12k−4} 后按字符至多取二次扩张。用同扭曲内形式点的 Smith 基底，至多四个固定除点塔处理 p 处，模 p 亏损仅平移有限层。无需更高 Cartan 层或极点个数限制。

- [**R2119-two-contact-divisions-and-a-common-base-for-the-unramified-class-group-quotients**](results/R2119-two-contact-divisions-and-a-common-base-for-the-unramified-class-group-quotients.md) 已证明。至多加入两个指定接触点的 p 除点及相应字符，即得次数 ≤8(p²−1)p⁴ 的共同 Galois 基域 B。保留至少一半实际模 p 独立类后，余下各字符在 B 的至多二次扩张上切出处处不分歧、在 p 和所有真极点全分裂的相对类群商。整 j 或有惰性极点时无须减半。整 j 的同时商维数 ≥p^{1/2−o(1)}。

- [**R2119-the-actual-contact-twist-and-kummer-point-from-fifth-order-theta-data-at-zero**](results/R2119-the-actual-contact-twist-and-kummer-point-from-fifth-order-theta-data-at-zero.md) 已证明。直接在未扭的实际主极化三维簇上，由有理奇 theta 除子在零点的五阶展开算出水平扭曲 χ=τρ。取 Hessian 共轭方向，三次项 Ax³+By³、五次项中 x⁴y 系数 C₄₁ 给出 χ 的有理平方类 −C₄₁/(3A²B)。另用八阶线性系统恢复接触差在正负商中的点，无需反解 Abel 积分。

- [**R2119-cancellation-of-the-fourth-convolution-term-and-split-prime-supply-beyond-the-first-eighth**](results/R2119-cancellation-of-the-fourth-convolution-term-and-split-prime-supply-beyond-the-first-eighth.md) 已证明。在归一化的早期分裂素数供应问题中，证明 2 处卷积对数的四次项成对消去，再用两个三次交叠项将稀疏性所需区间缩至 (0,9/80)。实际增强乘积超过 D^{1/4+ε} 时，每个极限测度在归一化 (0,9/20) 间均有正质量。

- [**R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs**](results/R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs.md) 已证明。不论 j 整性、类数或极点个数，每条原异常曲线在有理双切指定的多二次域上都有至少 p^{1/2−o(1)} 的秩。整 j 时在复共轭的正负两部分各有这么多来自实际匹配的模 p 独立有理点。非整时若模 p 秩丢失，则分母必须有至少 p^{3/2−o(1)} 个不同素因子，且高度几乎全由分裂极点承担。

- [**R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families**](results/R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families.md) 已证明。在 log|j|∞≥cp 的全部原异常曲线上，除 p^{o(1)} 个极化外，Torelli 符号与接触交换符号的乘积在实处等于原椭圆曲线的实 Tate 分裂符号。因此两组匹配有理点分别落在实符号相反的扭曲上，跨极化也不会重合。由复周期虚部和一个偶整数条件排除相反符号。

- [**R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre**](results/R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) 已证明。每条整 j 的原异常曲线，即使 H 仅为 p 的常数倍，除 p^{o(1)} 个极化外，有理双切有两个不同接触，第三投影 S 非挠。写 L=log|Q|^{-1}/p，则其复 Tate 代表满足 log|u−1|=−L min((n+1)/2,l₁,l₂)+O(L+log p)。精确求和短方向的椭圆 theta 函数，由高斯映射的同一纤维直接恢复接触差，排除相邻项消去。

## 当前缺口和工作文件

极点数增大使保证有效的层数增长，类群的共同基域和二次扩张也随之变化。尚无能够排除这些指定增长率的上界。

分析每个极化必须承担的坏约化总量。用有理奇 theta 除子的接触平方类和超椭圆退化条件定位相对分歧。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
