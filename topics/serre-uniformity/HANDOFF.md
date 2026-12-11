# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b364e27a7416138dbf2154bacf0c25613717fed5。

## 近期已证明

- [**R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight**](results/R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight.md) 已证明。两枚非 Wieferich 辅助素数均非 ±1 模 p 时，权 p−1、剩余迹 1+ℓ⁻¹ 的两素数层尖点代数若非零就是全分歧离散赋值环。由此任一特征零重数一的稳定整格都只有一维同时剩余特征空间。权二对应的 1+ℓ 尖点系统不存在。

- [**R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole**](results/R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole.md) 已证明。每个正号分母素数 q 的额外尖点层在去旧商及其对偶上给两个确切有理 p 阶点。两者配对为 [q] 的非零倍，原点上的整个检测也由同一对偶点给出。高阶自配对在 p 处恰有 p² 阶。

- [**R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime**](results/R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime.md) 已证明。对每个 q≡1 模 p 的实际分母素数，q 层的原点差在 p^{1+v_p(q−1)} 阶尖点配对中给出完整的秩 q 增广模。去掉经典 X₀(q) 旧部后仍有模 p 注入，并有真正精确层 q p² 的非挠标准分量，a_q=1。允许 p 整除辅助伽罗瓦群阶。

- [**R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality**](results/R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md) 已证明。无界性问题可等价限制到每条非 CM 曲线的最大异常素数 p。对这种全部原点，区间 [p⁸,2p⁸] 内除零比例外的每个预选辅助素数 r 都给同一个事先确定的基本型新形式商上的实际、p 饱和且在 p 处可检测的标准分量。无整性、高度、分母或类群限制。

- [**R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors**](results/R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md) 已证明。双零原点的 A、B、A−1728B 三项中，各自除 o(H) 外的质量都在实际射影 p 分点域全分裂。A 的主质量还满足 q≡1 模 3 且 q³≡1 模 p，A−1728B 的主质量满足 q≡1 模 12 且 q≡±1 模 p。每个真极点有 2、3 两个局部 p 次幂条件。

- [**R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor**](results/R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor.md) 已证明。固定满像的 r>37 后，在所有 r^{n−2}≥p⁵ 的层，实际末边除子的整个新置换分量同时注入 p 处的局部单位模 p 次幂，并在同一个 Y_r 雅可比的 Eisenstein 自由格中生成 p 饱和子格。对固定 r 和充分大异常 p 同时覆盖整、非整原点。

- [**R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer**](results/R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer.md) 已证明。任意 p 处潜在超奇曲线、任意 r≠0,±1 模 p 和 r^{n−2}≥p⁵，在同一个长度 n−1 的实际循环同源链后必能找到两条不回头的 r 末边，使其单位比在 p 处非 p 次幂。这排除了浅层继承的解释，无需满像或非 Wieferich。

- [**R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc**](results/R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md) 已证明。对 p 处任意潜在超奇曲线，任意素数 r≠p 及 r^n≥p⁸，必有两个实际循环 r^n 核的判别式单位之比在 p 处非 p 次幂。无需 Wieferich 条件、辅助满像或高度界，亦覆盖全部一般超奇剩余圆盘。证明比较同源图上的两个模 p² 标记并计算微分。

## 当前缺口和工作文件

还须在带射影标记的半稳定特殊纤维中落实此重数界，确定两份实际剩余挠点在同一混合层的相交。

继续处理两枚辅助素数的交换同源方格与其实际尖点下降。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
