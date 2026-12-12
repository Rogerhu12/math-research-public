# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6d2bb6ede18443f4ba5fd8c79f02c353e5cb941e。

## 近期已证明

- [**R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields**](results/R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md) 已证明。单个原始剖面的 z_i 同一标签上，任意预先固定的互异正整数 d 给出 W(z_i^d) 在标记域合成全部阿贝尔数域及固定 M 后仍模立方独立。利用十六次根和 ≥32 个分支点，再以 Cartan 负号排除中心扩张；真极点却全部局部分裂。

- [**R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair**](results/R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md) 已证明。固定任一奇素数 l、固定数域及有限个互异非零常数 a，原始同一有序对 r 的全部 r−a 在标记域合成固定域上模 l 次幂独立，还可除去固定有限生成子群。十六次根次数至多六，任两移位给出至少 32 个分支点；单移位用取逆和再开根处理。

- [**R2119-the-rotation-norm-of-the-three-raw-radicals-is-the-trace-third-descent**](results/R2119-the-rotation-norm-of-the-three-raw-radicals-is-the-trace-third-descent.md) 已证明。原始三分点的三同源下降类正是三个非立方元旋转范数的逆。该类非零时在负号固定扩域上仍非零，三类独立并给出 81 阶的 C₃≀C₃ 扩张。范数为零时仍有一维或二维，所有真极点在相对根式扩张中分裂。

- [**R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields**](results/R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields.md) 已证明。任意固定数域 M 上，当 p 充分大，三个原始 w_i=ω²(r_i−ω)/(r_i−ω²) 在 M K Q(E[2],ω) 中都不是立方。否则给出同一条亏格 15 三角曲线的有界次数点；由 Faltings 和二倍闭点除子的极点次数排除所有不在同一纤维的三次点。

- [**R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values**](results/R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) 已证明。原三个 theta 比值的所有两两商有相容的十六次根，恰按原二挠标签置换和 Cartan 符号取逆。根加倒数在遗漏标签的三次子域内生成该域，且高度一致 ≫H/√p。两个图上相同的八级标记消去全部 theta 乘子。

- [**R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters**](results/R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters.md) 已证明。所有实际 λ_r 同时由两个固定的可分二元三次型表示，一个可约，另一个不可约且分裂域恰为原二挠域。等式定义同一光滑三次曲面，系数高度 ≪1+log N_E，曲面有有理 Eckardt 点，其切平面截出三条共轭直线。

- [**R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks**](results/R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks.md) 已证明。每个全异标记的两图比值在 K 分裂而二挠为对换时都是单位，普通及超奇异均成立。用固定椭圆投影与其共轭的提升深度相等，并用特征向量排除交换两平面上同时奇。加权族全高度的半次幂秩只余 F 全分裂和负号对换两类。

- [**R2119-all-distinct-mark-rank-in-the-binary-standard-representation**](results/R2119-all-distinct-mark-rank-in-the-binary-standard-representation.md) 已证明。用全异标记中指定二挠标签所在的坐标赋权 (1,2,−3)。在 F 的赋值向量上任意高度保留 M p^{−o(1)} 的秩，完全排除含三循环的分解群。有限处只须固定一个覆盖至少三分之一质量的环面标签；无穷处原行列式只乘非零整数。

## 当前缺口和工作文件

所获扩张并未与原曲线分点域的任何必然包含关系冲突。需找出模来源强制其落入受限扩张的机制，或独立限制其分歧。

比较 r 与 z 两组乘法下降的范数和共同分歧，处理两组旋转都降到一维的可能。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
