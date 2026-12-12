# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2f82e40810bc639fc0759bdfa57bd29c2d1ec42e。

## 近期已证明

- [**R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists**](results/R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists.md) 已证明。所有小惯性原点都满足 M≥(1/4−o(1))log p/log log p。对 p≡2、5 mod 9 分别取 v_p(n)≡2、1 mod 3，B 为 6p 外 n 赋值非三倍的素数积。若 972B²≤(1−δ)log p/log log p，充分大 p 时 y²=x³+n 与任一有理椭圆曲线的模 p 同余必来自素于 p 次的有理同源。包括所有相应 p²、p 族和任意二次扭，不排除例外分母素数。

- [**R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product**](results/R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md) 已证明。小惯性实际导子 M<p 时，原有理点复高度 O(p^{3/2}√M log p)。整点满足 M·|disc K|·log⁴(2|disc K|) ≫ p/log² p，特别 M≫√p/log³ p。不是挑选另一个复尖，而是保留同一尖上一半独立 Fourier 系数，逐个投掉较早行，在同一圆分范数中合计损失。

- [**R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once**](results/R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once.md) 已证明。在严格小惯性分支，M 为实际三次 Artin 导子，R=floor(sqrt((p−1)/M))≥1，则 log den(j)^{1/p}≤(p−1) log((p−2)(2p+2)/(9(p−1)))/(2R(R+1))≤M log p。全部真极点同时计入。类数一原非整点因此必须有 M≥(1/d−o(1)) log p/log log p，真实 CM 比较时可取 d=1。

- [**R2119-unimodular-initial-fourier-coefficients-for-the-actual-small-inertia-cubic-period**](results/R2119-unimodular-initial-fourier-coefficients-for-the-actual-small-inertia-cubic-period.md) 已证明。小惯性三次商的实际 Artin 导子 M<p 时，所有对应秩零系统张成的空间中，前 R=floor(sqrt((p−1)/M)) 个 Fourier 系数可同时任意指定为整数，所得形式及 Fricke 变换在 p 外整。使用每个导子 fn 的主类作为第 n 个坐标，允许 n 含 2、3、导子素数及重复素因子。

- [**R2119-large-prime-divisors-of-the-moving-sign-field-from-iterated-character-differences**](results/R2119-large-prime-divisors-of-the-moving-sign-field-from-iterated-character-differences.md) 已证明。在 log 总根基≤(log X)²/(log log X)³ 内，允许实际域判别式到 X^{cδ log log X}。除 O_{ε,δ}(X^ε) 个素数外，原判别式要么有一个大于 X^{4√e−δ} 的素因子，要么至少有两个大于 X^{2√e−δ} 的素因子。结合总量界，判别式还要超过 X^{8√e−δ}。用随 X 增长的差分次数控制坏移位。

- [**R2119-subpower-exceptional-level-count-through-the-eight-root-e-discriminant-range**](results/R2119-subpower-exceptional-level-count-through-the-eight-root-e-discriminant-range.md) 已证明。若 log 总根基≤(log X)²/(log log X)³ 且实际符号域判别式≤X^{8√e−δ}，则区间 [X,2X] 中有这类原反例的素数对每个 ε>0 只有 O_{δ,ε}(X^ε) 个。用 Burgess 消去所有小素数后的二次特征，直接得到接近 Hasse 阈值的惰性调和质量。域和曲线同时可变。

- [**R2119-an-unconditional-sparse-set-of-levels-for-moving-curves-of-superpolynomial-radical**](results/R2119-an-unconditional-sparse-set-of-levels-for-moving-curves-of-superpolynomial-radical.md) 已证明。令 L=log X，L≤B≤L^{3/2}/log L。对 X 至 2X 的实际异常素数，允许逐个重新选择原曲线、Cartan 域和全部极点，若正接触素数与真极点的总根基≤exp B，则这样的素数只有 O(X exp(−c L²/B)) 个。特别每个固定幂次界都有幂节省。用三次与一次 L 函数两种不同宽度的零点密度界。

- [**R2119-linear-in-the-additive-radical-after-level-lowering-with-arbitrary-original-poles**](results/R2119-linear-in-the-additive-radical-after-level-lowering-with-arbitrary-original-poles.md) 已证明。辅助特征 r≥5 降层后，符号纤维上的原层乘积严格小于 20736 S c_r ∏(q+1)，只计 r 不整除其深度的真极点，r 不整除 S 时 c_r=1，否则 c_r=r+1。若用另一实际异常特征，所有真极点均免费。多个域有好辅助特征时得到全乘积 O(S²)，单域在 13 或 17 无极点余项时有 O(S)。

## 当前缺口和工作文件

仍允许小惯性导子较大，或满惯性且没有上述三次特征的情形。二挠标记与 p 挠标记的联合字符有时仍可在 p 消去惯性。

检验在同一个 Cartan 域与二挠符号域上的混合轨道，把上述插值推广到部分满惯性情形。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
