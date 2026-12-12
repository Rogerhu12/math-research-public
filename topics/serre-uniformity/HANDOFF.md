# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b5ccfd0a7bc9b04e98f456eeaed59898b348f15b。

## 近期已证明

- [**R2119-fixed-length-products-of-the-oriented-theta-ratios-at-every-integral-height**](results/R2119-fixed-length-products-of-the-oriented-theta-ratios-at-every-integral-height.md) 已证明。若 log⁺|j|≥cp（含所有充分大的整 j），任意 M≥p^ν 个保留极化中，固定 k 阶不同 U₅ 的乘积取值至少 M^k p^{−o(1)} 种。因此所有高度下原虚二次域内的乘法秩与支撑分裂素数个数均趋于无穷。利用椭圆函数最近零极点及正弦子和剔除法处理退化参数。

- [**R2119-three-dual-frequencies-and-an-explicit-saving-for-supersingular-incidences**](results/R2119-three-dual-frequencies-and-an-explicit-saving-for-supersingular-incidences.md) 已证明。1/3≤u<1/2 时，三个对偶频率可确定足够少的二维提升格，乘法高阶矩限制一维方向，超奇异关联数为 O_u(p^{1+u−(1/2−u)/500})。在几乎全高及非全分裂质量界中可取 η=(1/2−u)/1500。

- [**R2119-a-rank-one-pencil-and-supersingular-incidences-up-to-every-fixed-exponent-below-one-half**](results/R2119-a-rank-one-pencil-and-supersingular-incidences-up-to-every-fixed-exponent-below-one-half.md) 已证明。通过投影图的实部把反交换格的差限制在同一个秩一矩阵族，再按齐次短方向控制变模迹同余。超奇异关联的幂节省扩至 1/5≤u<1/2，故任意 1/4<u<1/2 的 p^{u+o(1)} 族均有几乎全高结论，整非整皆可。

- [**R2119-the-auxiliary-cubic-cover-at-five-and-all-small-primes-inert-in-the-real-field**](results/R2119-the-auxiliary-cubic-cover-at-five-and-all-small-primes-inert-in-the-real-field.md) 已证明。扭五号给出不可约三次式 Y³+15Y−5(13v−14u)/(u+v)，其分裂域为射影五等分的 S₃ 商，三次环类导子恰由 u+v 中指数非三倍的 r>5 组成。对每个 q<P₀²/4 且 (5/q)=−1 均有局部根，在辅助号域分裂时完全分裂，并给出相应实二次根式的局部立方条件。

- [**R2119-the-twisted-level-five-parameter-and-the-actual-two-division-sign**](results/R2119-the-twisted-level-five-parameter-and-the-actual-two-division-sign.md) 已证明。辅助五号 L=ελ₅ 且原素 p_*≡1 mod4 时，参数满足 Q=5C^{P₀}，分母为 |C|^{5P₀}，每个分母素数 r≡ε(r) mod 5P₀；二挠号 δ=ε[−C]。整 j 时不假设立方已强制 C=−1、δ=ε，参数为相邻 Lucas 数且指标是非零的十二倍数。

- [**R2119-one-cyclotomic-coefficient-for-the-norm-one-product-and-totally-split-rank-over-the-cartan-field**](results/R2119-one-cyclotomic-coefficient-for-the-norm-one-product-and-totally-split-rank-over-the-cartan-field.md) 已证明。若 H≥C p² log p，任意至少 p^ν 个保留极化中，六个交换比值之积 U₅ 在原虚二次域 K 内，仅取在整个双切域 F 全分裂的素数赋值，秩至少为极化数乘 p^{−o(1)}，整非整均可。分离奇范数后，所有极点及实尖点的第一系数来自同一个非零分圆整数，其范数控制一切短乘法关系。

- [**R2119-the-first-two-coefficients-of-the-norm-one-free-product-recover-the-polarization**](results/R2119-the-first-two-coefficients-of-the-norm-one-free-product-recover-the-polarization.md) 已证明。每个真极点上，六个自由交换比值之积 U₅ 的剩余值有精确阶 p，且 v_q(U₅^p−1)=−v_q(j)/p。U₅+U₅⁻¹ 的剩余值与下一系数可恢复极化的两个奇范数，从而分离全部保留极化。故非整原点有 p^{1/2+o(1)} 个不同的有理迹，均来自同一实际 K 的非挠范数一元素。

- [**R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test**](results/R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md) 已证明。原素 p_*≡1 mod4 时，辅助正规化子的三种剩余符号中 L=λ、ℓ≡3 mod4 不可能；L=ελ、ℓ≡1 mod4 仅余 5，且 p_*≡5 mod12、5 在 K 惰性、v₅(j)≥4 且为 1 mod3。同号而 ℓ≡3 mod4 时强制相应环类群有指定的 2^{v₂(ℓ+1)} 阶循环商及分歧理想值。故有理立方 j 在原层超过四分之一次幂时只余同号三挠。

## 当前缺口和工作文件

整点的范数一值秩无界尚不给出支撑矛盾；非整点实部较小时缺少相应的有限极点高阶分离。

在单个奇范数上拆开椭圆因子，比较有共同范数的不同极化在真极点上的精确误差。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
