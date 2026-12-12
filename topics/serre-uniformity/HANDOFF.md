# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：311b0944a08ccaa788d7a581c9ba382c902e0e41。

## 近期已证明

- [**R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime**](results/R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) 已证明。任意固定 0<δ<1/7，在每个充分大原例外 p 及每个 (log p)^δ 到两倍之间的素数 r 上，实际自由负号精确 rp² 级有商 Z/n_r，n_r|(p−1)/2 且 log n_r≫_δ r。无高度及辅助满像假设。用同一 Frobenius 配不同平方分圆剩余将全部扭点损失控制在绝对常数内。

- [**R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes**](results/R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes.md) 已证明。任意充分大 r 及 p>r²，在每条有限域迹零椭圆曲线上，r 直线 Frobenius 轨道乘积生成群的阶 N 满足 log p≪r⁷log r·N^{1/d}，d=⌊cr/log r⌋。故 r 在 (log p)^δ 到两倍之间，0<δ<1/7 时 log N≫_δ r。全标记范数重数同时控制元组域次数及高度。

- [**R2119-a-uniform-small-order-count-for-every-supersingular-fibre-at-thirteen**](results/R2119-a-uniform-small-order-count-for-every-supersingular-fibre-at-thirteen.md) 已证明。在 (X,2X] 中存在任一超奇异曲线使十四条直线轨道乘积的联合阶 ≤B 的素数只有 O(B³/log X) 个。每个阶 m 对应一个对数大小 O(m²) 的非零整数。故密度一的 p 上实际 13 新负号自由模数 ≥p^{1/3−o(1)}。

- [**R2119-rational-cuspidal-torsion-on-the-thirteen-new-quotient**](results/R2119-rational-cuspidal-torsion-on-the-thirteen-new-quotient.md) 已证明。13 新商有阶为 p(p−1)/2 的素于六部分的有理循环扭点群，由尖点差的像生成。其提升在 13 处分支群上恰好同构到该部分。好 Hecke 按次数作用，w₁₃ 为负。用两个退化拉回之差及严格半稳定模型计算。

- [**R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime**](results/R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md) 已证明。原 r≥13 射影满时，以几何好约化上所有直线 Frobenius 轨道乘积生成群的阶 N 为输入，实际自由负号的精确 rp² 级支撑有 Eisenstein 商 Z/n，n|(p−1)/2 且 N|48 num((r−1)/12) n。用 Mazur 素级指数及同步 Frobenius 近似去掉 p 旧分量。

- [**R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen**](results/R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen.md) 已证明。固定 13 级的自由负号范数商 n≫(log p)²，适用于所有原点。任一特征零曲线上，七对或六对加两个单点的所有轨道乘积模根单位秩至少二。有限及无穷对数向量没有相反射线，乘积公式排除秩一。

- [**R2119-the-ambient-thirteen-new-space-has-every-required-odd-inertia-order**](results/R2119-the-ambient-thirteen-new-space-has-every-required-odd-inertia-order.md) 已证明。整个 13 新负号 Hecke 代数总有 T_q↦q+1 的模 p(p−1)/2 商。用判别式 13 的单类 Brandt 集及对合不动点构造。每个 s|(p−1) 的奇主部所有允许的 s 幂阶都出现在该 Eisenstein 局部化，不能以全空间缺少某阶排除原点。

- [**R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support**](results/R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md) 已证明。实际 13 新负号自由 Hecke 商若 s^b 整除检测阶，奇 s 至少有 b 种互异 s 幂阶的偶主系列出现在实际支撑且在相应素位 Eisenstein 同余。二部至多损失两阶。各自贡献标准秩 ≥13φ(s^j)/2，并有两个降到 13p 的普通候选扭。

## 当前缺口和工作文件

很多级同时非零，仍需证明这些实际点不能在所有级达到如此多特征系。各级皆作用在同一原曲线上。

量化不同 r 的原线差及其所需特征系的总秩，分析它们在共同标记覆盖上的独立性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
