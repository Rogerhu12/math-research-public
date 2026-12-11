# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7a5c52efe4e8346a8c8e22406adaaa30e30794c9。

## 近期已证明

- [**R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing**](results/R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing.md) 已证明。用 Poincaré 线丛比较两个小除点，在排除高重根后合计同一理想上所有亏秩方向的极质量，去掉分裂二挠极点的熵项。对固定几何数据及大饱和范数，承载固定高度比例的分裂真极几乎全在近乎整个饱和理想上有恒等 Frobenius。

- [**R2119-all-elementary-divisors-of-the-actual-undivided-translation-image**](results/R2119-all-elementary-divisors-of-the-actual-undivided-translation-image.md) 已证明。对原始未饱和整球标记，完整计算联合平移像的全部初等因子与任意 p^a 深度的精确次数。关键是可除 p^i 后仍缺失的乘法投影恰等于半径 M−2i 与前一球饱和商之差。

- [**R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion**](results/R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion.md) 已证明。在原曲线全部挠点与所有基本混合线性塔的合成域上，整球饱和标记的除点平移格精确为 T 的 B 份和另一稳定格 T′ 的 D−B 份。所有加法导数仍独立。任意有限批好辅助层可同时取，无须好扭或最大异常素数。

- [**R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand**](results/R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand.md) 已证明。非循环末层按每个兄弟型计，外部新秩的幂零部分必为 (p+1)(p−1)p^(m−2) 的倍数，半单部分必为 (p−1)p^(2m−4) 的倍数。相对 Sha 商不足且低于半单门槛时，全部新秩在纯横向平面均非平凡。

- [**R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles**](results/R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md) 已证明。分裂二挠真极的两行约化核确定饱和分母理想的一个因子，Frobenius 在该因子上恒等。损失的加权平均对数由核分布熵和显式高度项控制。因此在固定商常数下要么逼近恒等，要么必须出现幂级多不同的射影方向。

- [**R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis**](results/R2119-a-uniform-external-rank-cost-on-every-terminal-plane-containing-the-axis.md) 已证明。对 m≥4 以及末层每一个包含非分裂轴的二维子群 P，给出共同的相对 Sha 商。在每一 P 上，除去旧标记后 P 非固定的新秩除以 p−1 加该商的维数至少为每个兄弟型复制 (j+O(1))p^(m−3)。

- [**R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots**](results/R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots.md) 已证明。奇纯三次单位线的正反两套方程须用同一批立方根。反向分裂素数处 p 非立方时相应变量由正向特征唯一决定，正向惰性缺陷则强迫反向元素为局部立方。证明在中心辨别两种变参数带来的不同平移。

- [**R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles**](results/R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md) 已证明。同一饱和分母理想逐素幂控制所有真极。未能整除 q+1−a_q 的损失有加权上界，非分裂无分歧二次对另须整除 q+1+a_q。给出有限数据上的显式估计和依赖参考点高度的饱和下界。

## 当前缺口和工作文件

高度常数仍随 p 和商改变，几何对象固定时的大参数结论本身并不排除单个任大 p。

寻找独立于 p 的低层曲线及其同点小除点，或对相应辅助截面与极大理想给出显式的常数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
