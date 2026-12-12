# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：80532825d509238b8d783ab766908690d3dd947b。

## 近期已证明

- [**R2119-exact-original-binary-module-and-an-etale-torsor-on-the-hyperelliptic-model**](results/R2119-exact-original-binary-module-and-an-etale-torsor-on-the-hyperelliptic-model.md) 已证明。有理亏格三模型的八个 Weierstrass 点恰按 Cartan 两点集乘原 E[2] 变换。二挠域等于 K Q(E[2])，二挠模辛分解成平凡双曲平面及交换的两份原二挠模。配套的亏格五曲线又是亏格二曲线上的原 E[2] 主齐性覆盖。

- [**R2119-a-rational-hyperelliptic-jacobian-in-the-exact-cubic-isogeny-class**](results/R2119-a-rational-hyperelliptic-jacobian-in-the-exact-cubic-isogeny-class.md) 已证明。五点完全交取带权坐标后得到有理亏格三超椭圆曲线。其 Jacobian 与原三次域限制标量之间有次数 64 的有理同源，精确分解为两次次数 8 的同源。改变 Cartan 符号只在亏格一商上平移一个二挠点。

- [**R2119-a-sharp-rational-dimension-threshold-for-the-three-tate-towers**](results/R2119-a-sharp-rational-dimension-threshold-for-the-three-tate-towers.md) 已证明。在三对曲线模 ℓ≥5 联合像满的全部 ℓ 上，即使合成所有有理阿贝尔曲面的一切挠点域，仍保留完整联合特殊线性像。对每一实际输入仅有限多个 ℓ 例外，加入有理三维簇则这些挠点全部出现。由共轭迫使一个曲面同一素数层提供三个简单商。

- [**R2119-an-exact-cubic-model-and-a-simple-rational-threefold-for-two-root-torsion**](results/R2119-an-exact-cubic-model-and-a-simple-rational-threefold-for-two-root-torsion.md) 已证明。由原二挠三次域上的 v 得到 s=P_{24d}(v)，曲线 y²=x(x²−sx+1) 在标记域上精确实现两根曲线；其 −1 扭有有理四阶点。限制标量给出有理单三维簇，End_Q=Z，三组完整 Tate 模都在其中实现。

- [**R2119-uniform-geometric-monodromy-for-moving-covers-on-the-full-elliptic-tower**](results/R2119-uniform-geometric-monodromy-for-moving-covers-on-the-full-elliptic-tower.md) 已证明。允许覆盖次数任意大、分支集随 p 移动且基数有界。对原三标记任意固定零和指数 a，其商单项式在全部椭圆挠点级有提升的连通覆盖只能是次数整除 16 gcd(a) 的幂。利用椭圆 theta 极限的竖直弧和中点的局部逆支，构造含全部给定分支值的开圆盘截面。

- [**R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion**](results/R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion.md) 已证明。每个原始剖面三对根及任意固定有限个正幂，在加入全部有理椭圆曲线的一切挠点域后，任意固定有限组 ℓ≥7 的联合特殊线性像仍开。相同射影剩余核只容许有限多个有理 j，若像不开则其李代数被迫来自其中一条有理曲线，与几何不同源矛盾。

- [**R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves**](results/R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves.md) 已证明。同一实际剖面上任意预先固定有限个不同正幂和三对根的全部曲线两两几何不同源。不同幂的稳定高度主项相差线性量，次数有界的定义域上同源定理仅允许对数差。这也覆盖二挠的循环三次情形。

- [**R2119-all-fixed-covers-admitting-lifts-of-a-raw-pair-on-the-elliptic-torsion-tower**](results/R2119-all-fixed-covers-admitting-lifts-of-a-raw-pair-on-the-elliptic-torsion-tower.md) 已证明。对整个原椭圆挠点塔，原始有序对商能沿无界 p 提升的固定连通覆盖恰为次数整除 16 的幂映射。对相容十六次根则只有一次覆盖，所有固定 Galois 覆盖保持全群。三个局部极限均为指数函数的 Möbius 变换且遗漏值交集为空。

## 当前缺口和工作文件

低层的共同域精确到二挠。高层能否有与原素数 p 关联的共同约束仍未知。

比较原曲线全扭点域跟三标记给出的三次根式，限制可能消失的独立维数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
