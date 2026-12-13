# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：da31dba7c5946b0e0ebf5888f326a914d608c397。

## 近期已证明

- [**R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients**](results/R2119-a-single-pattern-for-all-omitted-ramification-outside-the-coefficients.md) 已证明。分点塔非阿贝尔子域若漏掉任何系数外的参与分歧，则所有参与系数均三模四，漏掉的每个素数引起相同非空分歧型，且不同塔的中心像给出固定的向量值二次角色关系

- [**R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield**](results/R2119-one-entire-rotation-discriminant-survives-in-every-nonabelian-division-subfield.md) 已证明。任意多个异常大素数全塔的任意非阿贝尔正规闭包子域，判别式必承受至少一个完整实际域的分歧根。全为中心残余时每个参与系数本身及其全部旋转分歧均保留，关键为两个惯性群的换位子

- [**R2119-common-ramification-survives-in-all-nonabelian-division-subfields**](results/R2119-common-ramification-survives-in-all-nonabelian-division-subfields.md) 已证明。一枚充分大异常素数下，任取若干异常大素数的完整分点塔，任意非阿贝尔正规闭包的子域判别式被所有实际域的公共分歧根整除。无需二次号独立，含二次扭，双行列式临界时该根超任意幂

- [**R2119-actual-radicals-at-an-unrelated-small-quadratic-value**](results/R2119-actual-radicals-at-an-unrelated-small-quadratic-value.md) 已证明。ψ 可与原曲线无关。若实际乘积 λ、Wλ 达固定幂，除 λ 和 ψ 外的所有实际域、非立方的 T（λ 非 Eisenstein 时）、dU 或 k∈{λ,ψ} 的 UV_{m−1} 都超任意幂。双行列式临界两原域及公共分歧同样超任意幂

- [**R2119-a-common-involution-coset-in-all-bounded-adelic-quotients**](results/R2119-a-common-involution-coset-in-all-bounded-adelic-quotients.md) 已证明。任意小归一化值 ψ 加多项式导子的实际乘积 λ、Wλ≥X^ν，在所有有界次多项式判别式射影分点商中，ψ=λ=−1 的共同陪集全为平方一，公共核阿贝尔。模数可含全部检测素数，线性商模中心亦然

- [**R2119-a-second-order-obstruction-from-the-integral-ramified-central-symbol**](results/R2119-a-second-order-obstruction-from-the-integral-ramified-central-symbol.md) 已证明。角向第一提升核 K 在中央扭符号 Z 的约化零化子上满足任意提升 xyZ∈p²T。由积分双 Shintani 配对得维数≤Smith 阶至少二的数目加阶一数目的一半向下取整

- [**R2119-why-the-ordered-four-block-test-duplicates-the-half-line-test**](results/R2119-why-the-ordered-four-block-test-duplicates-the-half-line-test.md) 已证明。纠正四块检验的独立性预期。满级对称基下的单线测试落在二次剩余自对偶码，两个相邻半和恒为 0 和原半和。p 的首项匹配保 Weil 配对，故原比较自动推出两列比较

- [**R2119-the-dyadic-half-line-test-by-a-weight-one-theta-derivative**](results/R2119-the-dyadic-half-line-test-by-a-weight-one-theta-derivative.md) 已证明。p≡7 mod 8 的二进单线形式坐标等于 γ⁻¹(h₁(ΠL)+res(a/2)·h₀(ΠL))，h₀,h₁ 只用特征二权一 theta 形式，在深盘只需其一阶项

## 当前缺口和工作文件

该关系可能同时涉及多个系数的行列式及另一些系数的旋转号，需限制原曲线对它的实现

在实际超奇异系数之间检验必要的中心抵消，并处理系数自身处的分歧

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
