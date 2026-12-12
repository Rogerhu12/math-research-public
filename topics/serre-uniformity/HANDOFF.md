# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9c5be785482b68d678b699d2ecd6ba24acd2f778。

## 近期已证明

- [**R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field**](results/R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field.md) 已证明。p≡9 mod16 时对任意多个互异的 3 mod4 非剩余素数取负平方根并添 √p，素级 Eisenstein 因子恰在 ε_p 乘偶数个负素判别特征上有秩一，其余全零。用原曲线整格和 CM 除子符号分解去掉导子因子个数限制。

- [**R2119-infinite-multiquadratic-rank-zero-for-the-prime-level-companion**](results/R2119-infinite-multiquadratic-rank-zero-for-the-prime-level-companion.md) 已证明。p≡9 mod16 时，由全部 3 mod4 非剩余素数的负平方根生成的无限多二次域上，每个素级二进 Eisenstein 因子只有有限多个点。再添 √p 后所有虚特征方向仍为零秩。一般 p≡1 mod8 时给出满足此结论的分支数下界。四个二次特征的秩表适用于所有奇类数惰性域。

- [**R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision**](results/R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision.md) 已证明。每个有理超奇异好约化的全部有框提升，在每个模 pᴺ 精度恰为同一素数 r 的一条 CM 下降同源射线上以 p^{N−1} 为周期的一整圈。允许改变初始导子时全体顶点可共用同一 CM 域和 r。所有有理轨道迹属于同一循环 Hecke 模。

- [**R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors**](results/R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors.md) 已证明。任意 p≡1 mod8 和不同的 q,r≡3 mod4 非剩余素数，全部二进 Eisenstein 提升扭以实特征 χ_{qr} 后均有单零。更一般地按分歧理想类在二类群中位置的加权和判定，含共导子；p≡9 mod16 时还强制每个素级二次扭再扭以 χ₈ 有单零。

- [**R2119-almost-quadratic-hecke-rank-at-every-true-pole-by-diamond-descent**](results/R2119-almost-quadratic-hecke-rank-at-every-true-pole-by-diamond-descent.md) 已证明。对每个充分大 p，实际点在任一真极点的有理自由 Hecke 轨道秩至少为常数乘 pφ(e)/2^{ω(e)}=p^{2−o(1)}，e=(p−1)/2。各偶主系列阶 d 的每型有 ≫d/2^{ω(d)} 个系统。牛顿恒等式找短单位频率，Fricke 乘积把不同精度的主部降到素级双尖点。

- [**R2119-a-kummer-sieve-in-both-pole-classes-at-every-cyclotomic-depth**](results/R2119-a-kummer-sieve-in-both-pole-classes-at-every-cyclotomic-depth.md) 已证明。p≡1 mod8 时在 r≡±1 mod pⁿ 两个方向、任意 n、任意固定在 p 处不分歧的辅助分裂条件下，都有正密度素数不可能是真极点。给定模 2ᵏ 惯性共轭类后，逃过固定 CM 迹 Kummer 检验的相对密度至多 2^{−d(k−O(1))}，d 分别为 2D、2D−e。

- [**R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole**](results/R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole.md) 已证明。p≡1 mod8 时在任一真极点 r，整个局部化有理 Mordell–Weil 模约化像恰等于尖点上两个显式算子像所生成的群。不同真极点的完整约化映射经尖点域上的 Galois 平移完全相同。任意好素数处也给出实际约化必须满足的 Hecke 生成检验。

- [**R2119-the-full-localized-rational-mordell-weil-module-at-two**](results/R2119-the-full-localized-rational-mordell-weil-module-at-two.md) 已证明。任意 p≡1 mod8，模二 Eisenstein 局部化后所有有理除子减次数倍尖点的自由格由任一实际点或奇类数 CM 迹在整 Hecke 环上自由生成。次数零子格恰为次数理想 I=(A−2,Tℓ−1−ℓ)，含挠的整个有理 Mordell–Weil 模为二生成一关系，确定所有系数模 I 的值。

## 当前缺口和工作文件

所有落入该域的实际虚符号特征均已知秩零。但实际 p 线轨道的非平凡二面体特征仍待约束，整 j 的情形尤其需要处理。

扩充实素判别特征，比较非交换除法域中的实际 p 线轨道和对应环类轨道的同特征投影。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
