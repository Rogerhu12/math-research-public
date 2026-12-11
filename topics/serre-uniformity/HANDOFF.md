# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c884743bdf2ed75f89f00dad75df8cee62633edf。

## 近期已证明

- [**R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field**](results/R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field.md) 已证明。对任意 p 惰性的虚二次基本判别式 D，定向直线乘积在全部理想类的带符号对数和精确等于 −w(D)h(Δ₊)h(Δ₋)R(Δ₊)/4，其中 Δ₊,Δ₋ 来自 p* 与 p*D。类数一时确定单点指数。对实际 Cartan 域，整点指数与 CM 总和之比 ≥cH/(√|D| log²(p|D|))。

- [**R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points**](results/R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points.md) 已证明。对 p≡1 mod 4 的普通二进分支，两个有理 CM 标记在 Q(√p) 中的有符号单位指数满足 ν₃=(3(2/p)−2)ν₁。对 p≡5 mod 8 的奇整点，用实际指数差精确确定两个 v₂(J−Jᵢ)，特别 2^{v₂(J−Jᵢ)}≪pH/log p。关键是二同源分布关系、p 处定号与二进单位导数。

- [**R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four**](results/R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four.md) 已证明。对所有 p≡1 mod 4，原曲线上有两个有理坐标 t,v，分别与 j 生成全函数域，满足 t²−pv²=4p。写 J=A/B^p，得到 pX²=Y²+4B^{(p²−1)/12} 和精确分母。整点强制 Q(√p) 的负范数基本单位的奇指数 n≫√p H/log p≫p^{3/2}/log p，给出其精确 p 部。无需指定 Cartan 域。

- [**R2119-a-uniform-height-for-the-oriented-trace-and-the-actual-regulator-at-integral-points**](results/R2119-a-uniform-height-for-the-oriented-trace-and-the-actual-regulator-at-integral-points.md) 已证明。对 p≡3 mod 4，定向迹的高度统一为 (p²−1)H/(24p)+O(p log p)。整点在实际实二次域 T=Q(√(pd)) 中给出正整数 n，满足 nR_T=(p²−1)H/(12p)−log p+O(p exp(−H/p))，确定奇偶及 p 部，并给出 T 的类数下界。证明按直线合并 eta 乘积后同时约化全部参数。

- [**R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction**](results/R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md) 已证明。对 p≡3 mod 4，定向覆盖是 t²+pv²=−4p 的拉回正规化，并且 Q(Xns⁺)=Q(j,t)。由尖点展开第一修正系数逐一恢复所有几何标记。k=(p²−1)/24 时 t^p−j^k 在全部尖点精确降一阶，Pell 解同时满足 (pX)^p≡A^k mod B。

- [**R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist**](results/R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md) 已证明。对 p≡3 mod 4、实际 Cartan 域判别式 −d，由定向直线的 Siegel 半乘积在 Q(√(pd)) 中得到范数 −p 的元素。精确确定所有赋值。若 J=A/B^p，则 dY²−pX²=4B^{(p²−1)/12} 且 (XY,B)=1。整点强迫 p 上分歧理想有负范数生成元，非整点满足含全部极点深度和属特征的窄类群等式。

- [**R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight**](results/R2119-a-rational-trace-square-and-the-numerator-modulo-twenty-four-for-every-prime-five-modulo-eight.md) 已证明。对所有 p≡5 mod 8，写 J=A/B^p，ε=sgn(J−1728)。若 2 不整除 A，则 A≡−ε mod 8，若 3 不整除 A，则 A≡−ε mod 3。特别 (A,6)=1 时 A≡−ε mod 24。用 p 处剩余确定平方根的范数符号，得到有理迹平方等式，可用于惰性辅助素数。两个有理 CM 点确定二进对数导数的首位。

- [**R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three**](results/R2119-removing-every-pole-from-the-real-comparison-and-a-simultaneous-numerator-test-at-two-and-three.md) 已证明。写 J=A/B^p、ε=sgn(J−1728)，允许任意分母。若 2 在颜色群中为偶阶，A 奇则 A≡−ε mod 4。若 3 的阶的二部严格小于 2 的阶的二部，3 不整除 A 则 A≡−ε mod 3。特别 p≡13 mod 24 且 (A,6)=1 时 A≡−ε mod 12。把全部极点的赋值奇偶同时降为常向量，以 B 精确修正。还得到任意合适奇素数的实标记与平方类等式。

## 当前缺口和工作文件

多理想类的 CM 总和不能代替一个约化值，实际指数也没有相应上界。须用实际约化的指数差及有理点条件继续限制。

在多个素数同时使用已确定的 CM 指数，限制全部超出首层深度的接触，并研究变动判别式。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
