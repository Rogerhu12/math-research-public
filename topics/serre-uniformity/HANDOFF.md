# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：25c3c9cb18c61738e7b01cfdb926f966ac37b6f1。

## 近期已证明

- [**R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition**](results/R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition.md) 已证明。好超奇异二扭分支的全精度 Hilbert 测度条件不需要 j 整。每个真极点上方所有素位的 tame 符号和逐个为零，含任意接近有理轴的成对方向。非水平项对本原行的斜率乘积在整数上抵消，水平项用实际局部反射配对。

- [**R2119-a-single-integral-generator-for-the-entire-scalar-hilbert-measure-test**](results/R2119-a-single-integral-generator-for-the-entire-scalar-hilbert-measure-test.md) 已证明。每个好超奇异有理局部提升上，所有倍点归一化差在标量 Iwasawa 代数上有同一个显式整生成元。由二至 p−2 倍的二阶差生成整个权二消没理想。全精度加权积分的所有检验等价于单个函数 f₂² f₃ 的自配对，任意逼近有理轴也成立。

- [**R2119-full-precision-hilbert-identities-arbitrarily-close-to-the-scalar-directions**](results/R2119-full-precision-hilbert-identities-arbitrarily-close-to-the-scalar-directions.md) 已证明。在原 j 整、好超奇异二扭分支，所有非有理单位 α 都满足全精度加权互反式，积分圆盘深度为 h+v_p(α−ᾱ)。先取极限再消去非单位重数，因此可任意逼近有理方向。

- [**R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one**](results/R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md) 已证明。原曲线在 p 二次扭后好超奇异时，归一化坐标差函数的 p^d 阶 Hilbert 符号组成整数值测度。整 j 在每个非实剩余方向上的加权积分精确为零，即使原非裂深度仅一也有无限精度。给出单条同源商及任意分母的真实修正。

- [**R2119-exact-rational-adelic-image-and-the-intersections-of-any-two-division-levels**](results/R2119-exact-rational-adelic-image-and-the-intersections-of-any-two-division-levels.md) 已证明。一枚充分大异常素数下，整个有理 adelic 像相对于实际各局部像直积，仅受二挠符号与每个奇非裂外号的行列式关系限制。给出任意两层分点域的精确交。大异常 p 的整塔与全部补塔恰交于 K_p，缺陷四时恰交于 K_p(√−p)。二次扭的整个像不变。

- [**R2119-all-division-towers-are-simultaneously-independent-over-the-abelian-closure**](results/R2119-all-division-towers-are-simultaneously-independent-over-the-abelian-closure.md) 已证明。存在绝对 B。只要非 CM 有理曲线有一个超过 B 的非满素数，它在阿贝尔闭包上的全部分点像就是各个素数塔像的直积，二、三及所有小素数均无例外。最后用三处局部分歧区别二挠三次域和九挠切线三次域。

- [**R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level**](results/R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level.md) 已证明。存在一枚充分大异常素数时，在阿贝尔闭包上，完整二进塔、各奇素数剩余层以及大于 37 的全部完整塔同时独立。通过实际配对及小级曲线的亏格，去掉共同二商和剩余的三次关系。

- [**R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders**](results/R2119-the-entire-adelic-congruence-subgroup-forced-by-the-gcd-of-true-pole-orders.md) 已证明。若一枚异常素数充分大且 j 非整，令 d 为全部极点阶的最大公约数。原阿贝尔闭包像包含特殊线性群模 2d 的整个主同余核，二处首层还含全部转向差。若 d 奇且每个素幂都达到非裂层，给出整个原有理 adelic 像及精确指数。

## 当前缺口和工作文件

局部条件已对任意分母成立，尚需判断是否在一般局部提升上非平凡。缺陷三、四、六仍需其他输入。

检验角积分中可能存活的高阶分量，并确定各素数塔实际局部指数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离。当前须处理单塔的局部互反、变动导子与高度比较。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
