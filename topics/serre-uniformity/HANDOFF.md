# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ed0313caf75a0c89ffeae7018ecb3e93c762b0b4。

## 近期已证明

- [**R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch**](results/R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md) 已证明。二挠 S₃ 与 p 旋转三商共用 K，2 在 K 惰性，任一混合三次 θ 在 p 分歧而在 2 未歧。写原始导子 pc，M=Dc²。上篇 N≥3 即迫使原 j 为整数，特别 M≤c₀p/log²p 即可。所有有序 p 线对的轨道使主系列投影不损失，全部 α 在同一真尖首项的乘法反演给出矛盾。

- [**R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime**](results/R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) 已证明。K 在 2、p 惰性，三次环类字符原始导子 pc，(c,2p)=1。M=Dc²。在每个正则主系列 α、每个二处符号中，中心值非零的准确层 2p² 复系统数在 (p/M)^{1/4}/√log(2M) 趋于无穷时至少为其绝对常数倍。二处分歧四元数全 p 标记上，四次多项式模的 Weil 界给任意两条不同取向环面投影的相关界。

- [**R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series**](results/R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series.md) 已证明。对 2p² 层 p 处正则主系列和在 p 分歧的实际三次环类特征，逐项核对已发表的秩零定理。一次中心值非零即消去整个简单商上两个三次特征的有理点分量。允许二处 Steinberg，且共同分歧 p 无需互素推论。

- [**R2119-power-growth-after-cancellation-of-full-cubic-inertia-by-the-binary-marking**](results/R2119-power-growth-after-cancellation-of-full-cubic-inertia-by-the-binary-marking.md) 已证明。二挠符号域等于 Cartan 域、p 挠旋转三商与二挠三商在 p 均分歧时，用唯一抵消方向得 M³D log³(2D) ≫ p/log³ p，整点有 MD log⁴(2D) ≫ p/log² p。3 恰除 p+1 时，右端所需导子支撑只来自同向相加的非三倍正接触。包括两个三商独立的满惯性。

- [**R2119-binary-and-rotation-cubic-cancellation-with-all-true-pole-multiplicities**](results/R2119-binary-and-rotation-cubic-cancellation-with-all-true-pole-multiplicities.md) 已证明。二挠 S₃ 域与 p 旋转三商共用 K 时，对任一个在 p 未歧的混合三次特征 θ 置 M=D fθ²。4M<p 时 log den(j)^{1/p} ≤ 2(p−1)log(p+1)/(R(R+1))，R=⌊√((p−1)/M)⌋−1。有限二线同时给单位，乘法二线的四倍项通过倒序递推全部回收。包括满惯性、两个三商独立及 θ 平凡。

- [**R2119-a-power-lower-bound-for-every-small-inertia-conductor-at-arbitrary-rational-height**](results/R2119-a-power-lower-bound-for-every-small-inertia-conductor-at-arbitrary-rational-height.md) 已证明。同一原点在复高度或分母占优两侧分别用二、三维周期。所有小惯性实际导子满足 M³D log³(2D) ≫ p/log³ p，因而 M≫p^{1/4}/log^{3/2} p，固定 K 得 M≫_K p^{1/3}/log p。上篇两族 Frey–Mazur 排除扩大到 B≤c p^{1/6}/√log p，整点可取 B≤c√p/log p。

- [**R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists**](results/R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists.md) 已证明。所有小惯性原点都满足 M≥(1/4−o(1))log p/log log p。对 p≡2、5 mod 9 分别取 v_p(n)≡2、1 mod 3，B 为 6p 外 n 赋值非三倍的素数积。若 972B²≤(1−δ)log p/log log p，充分大 p 时 y²=x³+n 与任一有理椭圆曲线的模 p 同余必来自素于 p 次的有理同源。包括所有相应 p²、p 族和任意二次扭，不排除例外分母素数。

- [**R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product**](results/R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md) 已证明。小惯性实际导子 M<p 时，原有理点复高度 O(p^{3/2}√M log p)。整点满足 M·|disc K|·log⁴(2|disc K|) ≫ p/log² p，特别 M≫√p/log³ p。不是挑选另一个复尖，而是保留同一尖上一半独立 Fourier 系数，逐个投掉较早行，在同一圆分范数中合计损失。

## 当前缺口和工作文件

仍须排除该范围内的整点。涉及 X₀(2p²) 的真实极限尖未必有理，必须同时控制尖差和实际除子。

在该支应用分型的短整 Hecke 对应，在复尖处同时杀掉有界次挠点和有理圆分尖差，比较两维周期。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
