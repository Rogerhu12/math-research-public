# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4155c3f64e7848414d02c3a4854f5c9927b2ac29。

## 近期已证明

- [**R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles**](results/R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md) 已证明。分裂二挠真极的两行约化核确定饱和分母理想的一个因子，Frobenius 在该因子上恒等。损失的加权平均对数由核分布熵和显式高度项控制。因此在固定商常数下要么逼近恒等，要么必须出现幂级多不同的射影方向。

- [**R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis**](results/R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis.md) 已证明。对 m≥4 以及末层每一个包含非分裂轴的二维子群 P，给出共同的相对 Sha 商。在每一 P 上，除去旧标记后 P 非固定的新秩除以 p−1 加该商的维数至少为每个兄弟型复制 (j+O(1))p^(m−3)。

- [**R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots**](results/R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots.md) 已证明。奇纯三次单位线的正反两套方程须用同一批立方根。反向分裂素数处 p 非立方时相应变量由正向特征唯一决定，正向惰性缺陷则强迫反向元素为局部立方。证明在中心辨别两种变参数带来的不同平移。

- [**R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles**](results/R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md) 已证明。同一饱和分母理想逐素幂控制所有真极。未能整除 q+1−a_q 的损失有加权上界，非分裂无分歧二次对另须整除 q+1+a_q。给出有限数据上的显式估计和依赖参考点高度的饱和下界。

- [**R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level**](results/R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) 已证明。非循环第二层以上，每一层 m≥3 的新加法 Selmer 空间内典范嵌入低一层有限乘法投影。除去其像后，外部新秩除以 p−1 与相对 Sha 维数之和每个兄弟型复制至少为 (j+O(1))p^(m−2)，并给出精确整数下界。

- [**R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles**](results/R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles.md) 已证明。对任意真极子集和任一实际二挠新商，以标准平面饱和格上一个同时约化为零的短向量控制全部深度。上界不含支撑素数大小及三次域常数，也无须标准重数一。任意承载固定高度比例的子集须保留两方向饱和商的有界指数像。

- [**R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology**](results/R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology.md) 已证明。同时加入全部原曲线和有理 CM 椭圆曲线的挠点、p 惯性指数整除十二的所有正规域的阿贝尔闭包及其椭圆 p 主上同调后，所有基本混合商仍有完整行列式一像。再加入这些混合线性塔，p^a 次根的核恰由各辅助素数的 p^(a−1) 次幂生成。全部非平凡型实际除点平移仍满。

- [**R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime**](results/R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime.md) 已证明。奇纯三次单位线且 3 恰除 p+1 时，另一三分之一点的范数代表要求反向支撑上每个素数满足一行线性剩余方程，只有分裂素数各一个变根变量。同一组根还须满足六次单位互反和 p 处消去中心后的局部立方条件。

## 当前缺口和工作文件

参数随 p 改变时商常数与饱和范数未获统一控制，且许多不同方向仍可能共同出现。

比较所有核方向与同一原曲线的极点相位及尖点标签，限制同时出现的范围。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
