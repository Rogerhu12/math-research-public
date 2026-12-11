# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c9aee2ebca027fc38e68a24395b8d9a2b95aacb3。

## 近期已证明

- [**R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion**](results/R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion.md) 已证明。在原曲线全部挠点与所有基本混合线性塔的合成域上，整球饱和标记的除点平移格精确为 T 的 B 份和另一稳定格 T′ 的 D−B 份。所有加法导数仍独立。任意有限批好辅助层可同时取，无须好扭或最大异常素数。

- [**R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand**](results/R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand.md) 已证明。非循环末层按每个兄弟型计，外部新秩的幂零部分必为 (p+1)(p−1)p^(m−2) 的倍数，半单部分必为 (p−1)p^(2m−4) 的倍数。相对 Sha 商不足且低于半单门槛时，全部新秩在纯横向平面均非平凡。

- [**R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles**](results/R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md) 已证明。分裂二挠真极的两行约化核确定饱和分母理想的一个因子，Frobenius 在该因子上恒等。损失的加权平均对数由核分布熵和显式高度项控制。因此在固定商常数下要么逼近恒等，要么必须出现幂级多不同的射影方向。

- [**R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis**](results/R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis.md) 已证明。对 m≥4 以及末层每一个包含非分裂轴的二维子群 P，给出共同的相对 Sha 商。在每一 P 上，除去旧标记后 P 非固定的新秩除以 p−1 加该商的维数至少为每个兄弟型复制 (j+O(1))p^(m−3)。

- [**R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots**](results/R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots.md) 已证明。奇纯三次单位线的正反两套方程须用同一批立方根。反向分裂素数处 p 非立方时相应变量由正向特征唯一决定，正向惰性缺陷则强迫反向元素为局部立方。证明在中心辨别两种变参数带来的不同平移。

- [**R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles**](results/R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md) 已证明。同一饱和分母理想逐素幂控制所有真极。未能整除 q+1−a_q 的损失有加权上界，非分裂无分歧二次对另须整除 q+1+a_q。给出有限数据上的显式估计和依赖参考点高度的饱和下界。

- [**R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level**](results/R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) 已证明。非循环第二层以上，每一层 m≥3 的新加法 Selmer 空间内典范嵌入低一层有限乘法投影。除去其像后，外部新秩除以 p−1 与相对 Sha 维数之和每个兄弟型复制至少为 (j+O(1))p^(m−2)，并给出精确整数下界。

- [**R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles**](results/R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles.md) 已证明。对任意真极子集和任一实际二挠新商，以标准平面饱和格上一个同时约化为零的短向量控制全部深度。上界不含支撑素数大小及三次域常数，也无须标准重数一。任意承载固定高度比例的子集须保留两方向饱和商的有界指数像。

## 当前缺口和工作文件

原始未饱和标记的各阶次数还需把乘法投影的核与全部初等因子放在同一个基下。

逐层计算原格可除 p^i 后得到的乘法坐标数，给出原始标记集合全部有限深度的精确次数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
