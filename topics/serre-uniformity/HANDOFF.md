# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：54fa7cf00c02092f596dc3957d3f276ad9271d23。

## 近期已证明

- [**R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line**](results/R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line.md) 已证明。二挠标准重数一时，真极点处由同一参考点各嵌入对数比恢复 Tate 参数。用有限群角色投影的迹逐嵌入刻画首项分母，无任一嵌入可恢复的极点总质量至多 p(p−1)log(p(p+1)/(p−1))。

- [**R2119-the-inert-cubic-cm-direction-from-a-differential-in-characteristic-two**](results/R2119-the-inert-cubic-cm-direction-from-a-differential-in-characteristic-two.md) 已证明。二惰性复三次域的 CM 方向模二恰为普通分支微分比值在带号 CM 约化和上的平方。模 2^n 的方向向量由同一微分前 (4n+7)p(p²−1)/24 个尖点系数决定。该公式无须假定原始性。

- [**R2119-two-laurent-residues-of-the-full-ramified-cubic-cm-orbit-and-the-shell-of-valuation-thirteen**](results/R2119-two-laurent-residues-of-the-full-ramified-cubic-cm-orbit-and-the-shell-of-valuation-thirteen.md) 已证明。全分歧复三次域的整个二挠 CM 比较方向模八，由各下降同源细圆环的第 1、5、7 个正 Laurent 系数和目标形变模八决定，允许 Frobenius 不固定的 p 标记。CM 首坐标和指定粗斜率均为单位时，同方向且 v₂J>12、3 不除 v₂J 的原点只能有 v₂J=13，至多一个参数并须 A/m 模二为零或一。

- [**R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower**](results/R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower.md) 已证明。在第二层非循环的三种横跳上，求得任意 m≥3 的全部加法有限方向。逐个 p 进位去掉末轴差分，精确阈值及两个临界行的矩支撑由 m−2 模六决定。每个兄弟重数的有限维数为 n(pa−a−k−1)+|I|+|S|。同一公式在所有 p 上方同时成立，并保留前层 Weil–Châtelet 限制。

- [**R2119-the-last-coefficient-test-for-the-iterated-additive-descent**](results/R2119-the-last-coefficient-test-for-the-iterated-additive-descent.md) 已证明。三种非循环横跳统一在第二层计算归一不变导数。Weil 特征给出 D^p=D₀^(p−1)D，正阶导数除以配对系数后按 p−1 周期化。商积坐标在三个跳跃都有足够精度，普通下降阶乘消失后的下一项由 Hasse 首项检出。

- [**R2119-full-joint-translations-for-the-actual-line-divisors-over-all-fundamental-coefficient-torsion**](results/R2119-full-joint-translations-for-the-actual-line-divisors-over-all-fundamental-coefficient-torsion.md) 已证明。对任意有限多个满射辅助线层及不同类型的二挠原点和 CM 检测，加入各层全部系数挠点后，实际 Kummer 平移仍同时取满各自的二秩系数格。每层取 d_r 个独立值，模 π_r 的 a_r 次幂之联合相对次数为 p 的 2Σa_r d_r 次幂。

- [**R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels**](results/R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels.md) 已证明。固定 p，任意有限多个不同的基本分裂辅助层同时看，在共同模 π 表示和圆分行列式之外，所有高阶矩阵完全独立。每个 r 处惯性在联合像中正规生成该层整个 SL₂ 第一同余核，每升一级 π 贡献 p³。即使系数位分歧亦然。

- [**R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding**](results/R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding.md) 已证明。分裂 Steinberg 新形式商任意一组在系数域上线性无关的代数点，在每个有限位同一系数嵌入上的对数值均在代数数上线性无关。任一非挠三次标准点仅有一个二进位时，两坐标之比在每个嵌入超越。允许 p 在三次域分歧和内扭。

## 当前缺口和工作文件

可恢复的素数仍须合计控制。每个局部方向能算出深度并不能限制可能出现的素数。

用 Eichler–Shimura 关系在各真极把相应比较点送入形式群，以代数点代替对数比值做乘积公式。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
