# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d21762d2d0650bfccbaa188b43c25e49356353e7。

## 近期已证明

- [**R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant**](results/R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant.md) 已证明。若 −8p 有奇分裂素数 ℓ≤p^{1/4−ε}，原 K 中 U₂ 的乘法秩在一切高度和任意极点集下均 ≥(√p/ℓ)p^{−o(1)}，且给出同规模的分裂素数匹配。故每个 [X^c,X] 内除 O_{c,η}(1) 个 p 外秩至少 p^{1/2−η}。

- [**R2119-a-common-odd-minimum-cancels-the-entire-elliptic-factor-over-the-cartan-field**](results/R2119-a-common-odd-minimum-cancels-the-entire-elliptic-factor-over-the-cartan-field.md) 已证明。若两个保留极化有相同的奇最小值 N≤√p 且 N≡3 mod4，适当定向后 U₂ 在所有真极点和实尖点有完全相同的椭圆因子。商减一在每个真极点的精确赋值是 min(⌈n/2⌉,⌈n′/2⌉)·(−v_q(j)/p)，两深度不同，实处有相同对数主项。

- [**R2119-fixed-length-products-of-the-oriented-theta-ratios-at-every-integral-height**](results/R2119-fixed-length-products-of-the-oriented-theta-ratios-at-every-integral-height.md) 已证明。若 log⁺|j|≥cp（含所有充分大的整 j），任意 M≥p^ν 个保留极化中，固定 k 阶不同 U₅ 的乘积取值至少 M^k p^{−o(1)} 种。因此所有高度下原虚二次域内的乘法秩与支撑分裂素数个数均趋于无穷。利用椭圆函数最近零极点及正弦子和剔除法处理退化参数。

- [**R2119-three-dual-frequencies-and-an-explicit-saving-for-supersingular-incidences**](results/R2119-three-dual-frequencies-and-an-explicit-saving-for-supersingular-incidences.md) 已证明。1/3≤u<1/2 时，三个对偶频率可确定足够少的二维提升格，乘法高阶矩限制一维方向，超奇异关联数为 O_u(p^{1+u−(1/2−u)/500})。在几乎全高及非全分裂质量界中可取 η=(1/2−u)/1500。

- [**R2119-a-rank-one-pencil-and-supersingular-incidences-up-to-every-fixed-exponent-below-one-half**](results/R2119-a-rank-one-pencil-and-supersingular-incidences-up-to-every-fixed-exponent-below-one-half.md) 已证明。通过投影图的实部把反交换格的差限制在同一个秩一矩阵族，再按齐次短方向控制变模迹同余。超奇异关联的幂节省扩至 1/5≤u<1/2，故任意 1/4<u<1/2 的 p^{u+o(1)} 族均有几乎全高结论，整非整皆可。

- [**R2119-the-auxiliary-cubic-cover-at-five-and-all-small-primes-inert-in-the-real-field**](results/R2119-the-auxiliary-cubic-cover-at-five-and-all-small-primes-inert-in-the-real-field.md) 已证明。扭五号给出不可约三次式 Y³+15Y−5(13v−14u)/(u+v)，其分裂域为射影五等分的 S₃ 商，三次环类导子恰由 u+v 中指数非三倍的 r>5 组成。对每个 q<P₀²/4 且 (5/q)=−1 均有局部根，在辅助号域分裂时完全分裂，并给出相应实二次根式的局部立方条件。

- [**R2119-the-twisted-level-five-parameter-and-the-actual-two-division-sign**](results/R2119-the-twisted-level-five-parameter-and-the-actual-two-division-sign.md) 已证明。辅助五号 L=ελ₅ 且原素 p_*≡1 mod4 时，参数满足 Q=5C^{P₀}，分母为 |C|^{5P₀}，每个分母素数 r≡ε(r) mod 5P₀；二挠号 δ=ε[−C]。整 j 时不假设立方已强制 C=−1、δ=ε，参数为相邻 Lucas 数且指标是非零的十二倍数。

- [**R2119-one-cyclotomic-coefficient-for-the-norm-one-product-and-totally-split-rank-over-the-cartan-field**](results/R2119-one-cyclotomic-coefficient-for-the-norm-one-product-and-totally-split-rank-over-the-cartan-field.md) 已证明。若 H≥C p² log p，任意至少 p^ν 个保留极化中，六个交换比值之积 U₅ 在原虚二次域 K 内，仅取在整个双切域 F 全分裂的素数赋值，秩至少为极化数乘 p^{−o(1)}，整非整均可。分离奇范数后，所有极点及实尖点的第一系数来自同一个非零分圆整数，其范数控制一切短乘法关系。

## 当前缺口和工作文件

小分裂素数条件来自实际极化判别式 −8p；极稀疏的 p 仍可能皆无 p^{1/4−ε} 以下的奇分裂素数。支撑只知在原 K 分裂，仍需与导子或分解约束矛盾。

研究两分裂因子都在四分之一次幂边界时的极化重合，并在一般辅助层上约束原二次号。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
