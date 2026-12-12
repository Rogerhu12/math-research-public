# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d00c3dd219c774d905832078850cf947c228346e。

## 近期已证明

- [**R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level**](results/R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md) 已证明。在任意无平方复合标记 n 的全部行列式分支上，对单个有限型内 t 个实际秩零系统，证明原实尖高度至多 n^{2+o(1)}/t 加上首系数代价。允许任意实际标记子群及其二次角色、二处旧 Steinberg，辅助尖系的中心投影直接消去每个尖点。

- [**R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types**](results/R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types.md) 已证明。任意多大奇素数的乘积 M，在 2 指定符号型、在每个奇素数指定正则主系。实际二次扭除去 M 后的导子 D₀≤M^{1/2−η} 且总根数为正时，至少有 M^{1−o(1)}/D₀ 个中心非零的不同复系统。另给只靠短条带与素数平方的较弱幂次下界。

- [**R2119-the-exact-supersingular-mass-of-the-isogeny-translations**](results/R2119-the-exact-supersingular-mass-of-the-isogeny-translations.md) 已证明。超奇异点上一阶同源平移项的范数加权总和恰为 −(ℓ−1)q_p(ℓ)/24，其中 q_p 是 Fermat 商。用 p 同源曲线两支的交点和判别式模单位算出所有 ℓ≠p 的公式。总有一个 ℓ<p 使它非零。

- [**R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor**](results/R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md) 已证明。若另一原非裂素数 r≥5 在原大素数 p 的 Cartan 域中分歧，且去 r 后的判别式小于 (pr)^{1/2−η}，则 j 必整。更一般地控制多素数的实际外号乘积。无需各二次域相同，也无需实二次关系。

- [**R2119-a-single-matrix-transfer-for-the-entire-transverse-smoothed-symbol**](results/R2119-a-single-matrix-transfer-for-the-entire-transverse-smoothed-symbol.md) 已证明。在椭圆曲线平方上，用一张行列式为 p 幂的矩阵推前 Sharifi–Venkatesh 的基本边，得到到任一较低层的整系数转移公式。横向 p 挠偏移的所有平滑符号在任意深度逐值自动为零，不仅其上同调类为零。

- [**R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point**](results/R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md) 已证明。只要有一个充分大异常素数，则所有达到的非裂正规化子素数幂层（包括小素数）在阿贝尔闭包和任一互素本原点之上同时给出完整范数一群。各单点域的最大阿贝尔子域恰为范数角色域。全部大素数的完整塔也同时保留各自在阿贝尔闭包上的像。

- [**R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime**](results/R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md) 已证明。存在绝对常数 B。若有理非 CM 曲线有一枚超过 B 的非满素数，则在每一个正整数 n 的所有本原挠点上同时传递，不论 j 是否有分母。每个单点域、横坐标域和循环子群域均达到最大次数。证明在同一真实尖以投影交项的精确平均排除所有辅助层失败。

- [**R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character**](results/R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character.md) 已证明。固定 m>1，非整 j 的大异常素数迫使原 Galois 像在每个真实 Tate 标架下所有偶中心的 m 阶本原协向量不变函数，其仿射本原加法 Fourier 系数精确为零。采用对偶标记，使中心与模曲线上的钻石算子相符。

## 当前缺口和工作文件

需要把二次及三次共同商分别落实为首系数不小的局部型，并在同一实际原点取得足够多的秩零系统。

先用二处符号及同时主系处理共同二次商，再在三处用有限尖系消除反射项抵消。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
