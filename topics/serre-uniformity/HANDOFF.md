# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：70bc47848f9c23c44b4c0dfe57e7ad451f1bb4db。

## 近期已证明

- [**R2119-full-specialization-of-fixed-regular-covers-at-the-raw-theta-values**](results/R2119-full-specialization-of-fixed-regular-covers-at-the-raw-theta-values.md) 已证明。原始两两商及 z_i 对任何固定且在 0、∞ 不分歧的正则 Galois 覆盖，在十六次根生成的次数至多六的域上保持全群，在标记域上指数至多二。极大子群商经十六次拉回后亏格至少 15(n−1)，原始性把 Faltings 论证推广到合数次数。

- [**R2119-adjacent-rotation-obstructions-in-two-actual-quadratic-class-groups**](results/R2119-adjacent-rotation-obstructions-in-two-actual-quadratic-class-groups.md) 已证明。相邻退化给出的两列三秩分别下推到 K 和 K_{εδ} 的真极点分裂类群商。仅可能另损失二挠三阶惯性素数个数及绝对常数，第二列仅损失其中 q≡1 mod3 者；p≡1 mod3 时此项全无。

- [**R2119-successive-rotation-coincidences-force-unramified-cubic-rank-in-the-original-field**](results/R2119-successive-rotation-coincidences-force-unramified-cubic-rank-in-the-original-field.md) 已证明。原始 r,z,r³,z³,… 相邻两组三次旋转都退化为单一立方类时，后一组在 L 中三以外全部不分歧。固定长度下所有这样的 z 列、r 列分别独立，二挠符号非平凡时两列直和。扣除三上局部维数后均进入真极点全分裂的无分歧类群商。

- [**R2119-a-second-cubic-field-in-each-dimension-of-the-raw-rotation-module**](results/R2119-a-second-cubic-field-in-each-dimension-of-the-raw-rotation-module.md) 已证明。三种旋转模维数全部给出第二个独立三次域，在每个真极点有局部一次因子。维数一和三的二次符号为 εδ，维数二为 ε。维数一时判别式随 p 一致趋于无穷；一和二的新增三次分歧强迫三个比值同时约化为三次单位根。

- [**R2119-one-common-four-point-halving-torsor-for-the-two-rational-companions**](results/R2119-one-common-four-point-halving-torsor-for-the-two-rational-companions.md) 已证明。正号三分点与负号有理点在二挠识别下有同一二分 Kummer 类。四个半点组成相同 Galois 集，恰为显式四次式 W 的四根；两者同时可二分当且仅当 t 落在同一个四次有理映射的像内。

- [**R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields**](results/R2119-independent-cubic-radicals-of-one-raw-profile-over-all-abelian-fields.md) 已证明。单个原始剖面的 z_i 同一标签上，任意预先固定的互异正整数 d 给出 W(z_i^d) 在标记域合成全部阿贝尔数域及固定 M 后仍模立方独立。利用十六次根和 ≥32 个分支点，再以 Cartan 负号排除中心扩张；真极点却全部局部分裂。

- [**R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair**](results/R2119-independent-odd-power-classes-for-every-fixed-list-of-shifts-of-a-raw-pair.md) 已证明。固定任一奇素数 l、固定数域及有限个互异非零常数 a，原始同一有序对 r 的全部 r−a 在标记域合成固定域上模 l 次幂独立，还可除去固定有限生成子群。十六次根次数至多六，任两移位给出至少 32 个分支点；单移位用取逆和再开根处理。

- [**R2119-the-rotation-norm-of-the-three-raw-radicals-is-the-trace-third-descent**](results/R2119-the-rotation-norm-of-the-three-raw-radicals-is-the-trace-third-descent.md) 已证明。原始三分点的三同源下降类正是三个非立方元旋转范数的逆。该类非零时在负号固定扩域上仍非零，三类独立并给出 81 阶的 C₃≀C₃ 扩张。范数为零时仍有一维或二维，所有真极点在相对根式扩张中分裂。

## 当前缺口和工作文件

足以排除任何这种固定覆盖的额外有理提升。尚须找出异常模源强迫的提升，或证明相关变化覆盖具有一致的有界次数点结论。

检查实际模函数的内部分歧，再分析固定奇级 Legendre 系统与原曲线的局部和全局相容性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
