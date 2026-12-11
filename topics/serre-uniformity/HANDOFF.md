# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d8b8bebc5108ce5fd16eac525d999e03cab9be9f。

## 近期已证明

- [**R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles**](results/R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md) 已证明。同一饱和分母理想逐素幂控制所有真极。未能整除 q+1−a_q 的损失有加权上界，非分裂无分歧二次对另须整除 q+1+a_q。给出有限数据上的显式估计和依赖参考点高度的饱和下界。

- [**R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level**](results/R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) 已证明。非循环第二层以上，每一层 m≥3 的新加法 Selmer 空间内典范嵌入低一层有限乘法投影。除去其像后，外部新秩除以 p−1 与相对 Sha 维数之和每个兄弟型复制至少为 (j+O(1))p^(m−2)，并给出精确整数下界。

- [**R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles**](results/R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles.md) 已证明。对任意真极子集和任一实际二挠新商，以标准平面饱和格上一个同时约化为零的短向量控制全部深度。上界不含支撑素数大小及三次域常数，也无须标准重数一。任意承载固定高度比例的子集须保留两方向饱和商的有界指数像。

- [**R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology**](results/R2119-fundamental-torsion-and-all-actual-translations-after-adjoining-elliptic-division-towers-and-their-cohomology.md) 已证明。同时加入全部原曲线和有理 CM 椭圆曲线的挠点、p 惯性指数整除十二的所有正规域的阿贝尔闭包及其椭圆 p 主上同调后，所有基本混合商仍有完整行列式一像。再加入这些混合线性塔，p^a 次根的核恰由各辅助素数的 p^(a−1) 次幂生成。全部非平凡型实际除点平移仍满。

- [**R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime**](results/R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime.md) 已证明。奇纯三次单位线且 3 恰除 p+1 时，另一三分之一点的范数代表要求反向支撑上每个素数满足一行线性剩余方程，只有分裂素数各一个变根变量。同一组根还须满足六次单位互反和 p 处消去中心后的局部立方条件。

- [**R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower**](results/R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md) 已证明。非循环第二层的任意 m≥2 上，给出全部局部有限的乘法投影及精确维数。末两行矩支撑由加法表平移两位计算。导数次数模 p−1 为一时需保留对数导数的 p 次幂项。

- [**R2119-a-product-bound-for-the-depth-of-all-true-poles-on-a-common-standard-line**](results/R2119-a-product-bound-for-the-depth-of-all-true-poles-on-a-common-standard-line.md) 已证明。标准重数一时，全体真极阶数的对数总和满足关于参考点的典范高度、支撑及分裂型的乘积上界。用 q+1−T_q 把乘法标签的参考点送入形式群，避免对超越对数比直接使用乘积公式。

- [**R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line**](results/R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line.md) 已证明。二挠标准重数一时，真极点处由同一参考点各嵌入对数比恢复 Tate 参数。用有限群角色投影的迹逐嵌入刻画首项分母，无任一嵌入可恢复的极点总质量至多 p(p−1)log(p(p+1)/(p−1))。

## 当前缺口和工作文件

若参考高度很大或饱和指数很小，此项约束未迫使矛盾。分裂真极处两因子相同，须利用两标签的剩余独立性。

用任意子集同时约化为零的格，估计分裂极点上 Frobenius 必须接近恒等的总权重。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
