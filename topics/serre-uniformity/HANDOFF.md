# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cd847bdb7f524138544449413de96f2c0921930e。

## 近期已证明

- [**R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction**](results/R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md) 已证明。对 p≡3 mod 4，定向覆盖是 t²+pv²=−4p 的拉回正规化，并且 Q(Xns⁺)=Q(j,t)。由尖点展开第一修正系数逐一恢复所有几何标记。k=(p²−1)/24 时 t^p−j^k 在全部尖点精确降一阶，Pell 解同时满足 (pX)^p≡A^k mod B。

- [**R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist**](results/R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md) 已证明。对 p≡3 mod 4、实际 Cartan 域判别式 −d，由定向直线的 Siegel 半乘积在 Q(√(pd)) 中得到范数 −p 的元素。精确确定所有赋值。若 J=A/B^p，则 dY²−pX²=4B^{(p²−1)/12} 且 (XY,B)=1。整点强迫 p 上分歧理想有负范数生成元，非整点满足含全部极点深度和属特征的窄类群等式。

- [**R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight**](results/R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight.md) 已证明。对所有 p≡5 mod 8，写 J=A/B^p，ε=sgn(J−1728)。若 2 不整除 A，则 A≡−ε mod 8，若 3 不整除 A，则 A≡−ε mod 3。特别 (A,6)=1 时 A≡−ε mod 24。用 p 处剩余确定平方根的范数符号，得到有理迹平方等式，可用于惰性辅助素数。两个有理 CM 点确定二进对数导数的首位。

- [**R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three**](results/R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three.md) 已证明。写 J=A/B^p、ε=sgn(J−1728)，允许任意分母。若 2 在颜色群中为偶阶，A 奇则 A≡−ε mod 4。若 3 的阶的二部严格小于 2 的阶的二部，3 不整除 A 则 A≡−ε mod 3。特别 p≡13 mod 24 且 (A,6)=1 时 A≡−ε mod 12。把全部极点的赋值奇偶同时降为常向量，以 B 精确修正。还得到任意合适奇素数的实标记与平方类等式。

- [**R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four**](results/R2119-the-sylow-two-component-of-the-real-marking-and-the-two-ordinary-disks-at-primes-one-modulo-four.md) 已证明。对 p≡1 mod 4、J 为二进单位且分母为平方的原点，选取实路径的一端后，实际标记在颜色群的 Sylow 二分量上必等于相应 CM 标记。若 2 在颜色群中为偶阶（含 p≡5 mod 8 全部情形），或满足文中奇阶部分的反演及大小条件，则 J<1728 当且仅当 J≡1 mod 4。证明保留特征二群环中根的重数。

- [**R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four**](results/R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md) 已证明。对所有 p≡3 mod 4、J 为二进单位且分母为平方的原点，J<1728 当且仅当 J≡1 mod 4。特别充分大 p 的奇整点满足 |J|≡3 mod 4。用随 p 选取的跳点计数证明符号自相关绝无周期 7，再用判别式 −28 的有理 CM 点处理另一圆盘。

- [**R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products**](results/R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products.md) 已证明。对 p≡19,27,31,47 mod 56，原分母为平方且 J≡1 mod 4 时，无条件排除 J>1728。特别充分大 p 的此类整点必有 J<0。比较 −7 的 CM 点，证明正实尖点分支会强迫圆分单位符号的自相关以 7 为周期，与显式区间计数矛盾。另有乘法阶推广，s 为素数时确定负型的两种可能实标记。

- [**R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime**](results/R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md) 已证明。对所有充分大 p，不加类数、Bernoulli 数或 Cartan 域条件，实际全体奇数阶极点的 t≥1 元组按任意 q≡±1 混合均满足相对密度 ≤Cp⁴s^t 2^{−c p^θ} 的条件。p≡3 mod 4、5 mod 8、1 mod 8 时 θ 分别为 1/2、1/4、1/8。由有符号下降的赋值奇偶矩阵、格点覆盖和真实单位格的商证明，极点阶数可被任意高 p 幂整除。

## 当前缺口和工作文件

有理平面模型的孤立非 CM 点仍须排除。只用底层二次范数方程会遗失同一标记条件。

估计迹坐标的绝对高度，比较同一整数解与实际 Cartan 扭曲域的调节子。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
