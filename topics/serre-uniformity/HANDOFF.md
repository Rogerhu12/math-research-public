# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f77d70714badf62dc5f194e65437b74eaddf2919。

## 近期已证明

- [**R2119-the-entire-lie-algebra-from-one-primitive-division-layer**](results/R2119-the-entire-lie-algebra-from-one-primitive-division-layer.md) 已证明。任意实际非 CM 点、任意奇辅助素数 r≠p，只要 r^{k−1}>2p(p−1)，同父靶点差的 p 进对数已张成原 Jacobian 的整个 Lie 空间，无需满像或先作 Hecke 平移。由扩大 Legendre 超奇异圆盘和积分零点计数推出，故实际层包含全部特征零系统。

- [**R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime**](results/R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime.md) 已证明。每个充分大 p 上由一个 CM 迹生成的原有理商，秩等于维数；每种允许的素数幂惯性阶 d 贡献至少 ≫_ε [Q(ζ_d+ζ_d⁻¹):Q] p^{1/2−1/(8√e)−ε} 维，p≡3 mod4 时指数 1/2。任意实际有理点在该商的投影由同一 CM 迹乘唯一的系数域元给出。

- [**R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order**](results/R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md) 已证明。任意 p 惰性的 −D 及 36D(N+1)²<p，每种允许阶 d 的至少 (N−1)[Q(ζ_d+ζ_d⁻¹):Q] 个相异新形式满足 L′(f,1)L(f⊗χ_K,1)≠0，含二幂超尖点型，仅略去 K=Q(i) 的二部。直接使用有理 CM 迹和整循环同源，无类数或对数损失。

- [**R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes**](results/R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes.md) 已证明。p 惰性于判别式 −D 的虚二次域，4DM²<p 时，全部 h_K 个最大阶 CM 点与每个 1≤m≤M 的循环 m 迹各有系数恰 w_K 的专属终点，不见于任何较小或同次的其他迹。用一致的 CM 切空间特征迫使短同源保持作用，循环核在整数环下生成全部 m 挠。

- [**R2119-rational-hecke-rank-multiplied-by-every-prime-power-of-the-level-minus-one**](results/R2119-rational-hecke-rank-multiplied-by-every-prime-power-of-the-level-minus-one.md) 已证明。原有理点的有理自由 Hecke 秩下界提升为 ≫ √p/log²p 乘各奇素数幂 s^v∥p−1 的 (s^v−1)/2 之和，另有二部贡献。任意 k 个不同有理约化点可同时用 k p^{1/4−ε}/log p 作第一因子。每一种阶分别得到强制维数，单点时为相异特征零形式数。

- [**R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order**](results/R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order.md) 已证明。每有 N 个在模 s^v（s^v∥p−1）分量中独立、已去挠的 Hecke 向量，原自由模每一种允许的 s 幂惯性阶 d 均贡献至少 N·[Q(ζ_d+ζ_d⁻¹):Q] 维。由其余阶的迹多项式投影保留完整末层，再用行列式长度，含二次扭与二幂超尖点。

- [**R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer**](results/R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md) 已证明。实际充分深原除法层亦强制所有二幂惯性系统。p≡1 mod4 时含全部素级二次扭及阶 4 至 2^{v₂(p−1)−1} 的全部主系列，p≡3 mod4 时含阶 2^{v₂(p+1)} 的全部超尖点系统；计数与惯性迹行列式长度恰相等。

- [**R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer**](results/R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md) 已证明。对每个奇 s^v∥p−1，实际满辅助除法塔每一深层必出现全部惯性阶 s^j（1≤j≤v）的主系列特征零本征形式，无一遗漏。惯性迹减二的行列式长度与菱形覆盖给出的维数恰相等，含 s=3 顶层分歧。

## 当前缺口和工作文件

坐标方向全部出现是在除法扩域中；还需控制固定可解塔中每一条线以及有理点本身的约束。

按每个 Galois 轨道计数，将结果用于 2、3 可解塔的每条单线域，并考察同一零点计数对原点的限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
