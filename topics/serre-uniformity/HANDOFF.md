# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ce6e84d3a8c298d106203af327e6003c3bb0f2d5。

## 近期已证明

- [**R2119-rational-hecke-rank-multiplied-by-every-prime-power-of-the-level-minus-one**](results/R2119-rational-hecke-rank-multiplied-by-every-prime-power-of-the-level-minus-one.md) 已证明。原有理点的有理自由 Hecke 秩下界提升为 ≫ √p/log²p 乘各奇素数幂 s^v∥p−1 的 (s^v−1)/2 之和，另有二部贡献。任意 k 个不同有理约化点可同时用 k p^{1/4−ε}/log p 作第一因子。每一种阶分别得到强制维数，单点时为相异特征零形式数。

- [**R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order**](results/R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order.md) 已证明。每有 N 个在模 s^v（s^v∥p−1）分量中独立、已去挠的 Hecke 向量，原自由模每一种允许的 s 幂惯性阶 d 均贡献至少 N·[Q(ζ_d+ζ_d⁻¹):Q] 维。由其余阶的迹多项式投影保留完整末层，再用行列式长度，含二次扭与二幂超尖点。

- [**R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer**](results/R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md) 已证明。实际充分深原除法层亦强制所有二幂惯性系统。p≡1 mod4 时含全部素级二次扭及阶 4 至 2^{v₂(p−1)−1} 的全部主系列，p≡3 mod4 时含阶 2^{v₂(p+1)} 的全部超尖点系统；计数与惯性迹行列式长度恰相等。

- [**R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer**](results/R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md) 已证明。对每个奇 s^v∥p−1，实际满辅助除法塔每一深层必出现全部惯性阶 s^j（1≤j≤v）的主系列特征零本征形式，无一遗漏。惯性迹减二的行列式长度与菱形覆盖给出的维数恰相等，含 s=3 顶层分歧。

- [**R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p**](results/R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p.md) 已证明。单线 Jacobian 负号全部有理挠在 6p 外恰为已知 D、Z 两个尖点因子，且均属对偶新核，含剩余特征 r。把除去 J₀(r) 后的类提升，(t−1)e_U 消去提升歧义并给出迹零 Borel 类。

- [**R2119-quarter-power-separation-simultaneously-from-all-rational-supersingular-sources**](results/R2119-quarter-power-separation-simultaneously-from-all-rational-supersingular-sources.md) 已证明。同时允许任意多个不同有理超奇异约化点，原有理 Jacobian 的自由秩下界提高到 ≫_ε k p^{1/4−ε}/log p。若要求每个起点同一整段素数均可用（留一素数），可取指数 1/6−ε。用 Frobenius 反交换格从碰撞同源恢复源核。

- [**R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set**](results/R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md) 已证明。固定 k 个不同超奇异约化的有理点，同时独立的有理 Hecke 迹素数个数提高到 ≫_k √p/log²p，且包含 k−1 个点差；Hom 四元格最短二平面内用二次型表示数，平面外用三阶 Gram 行列式整除 p。

- [**R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer**](results/R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md) 已证明。实际非 CM 点的每个满辅助 r≥5 的深层循环除法靶点差，自由 Hecke 作用整满射到全分量商作用，含全部剩余素级次数系统以外的系统。每层在一条 rⁿ 线定义域中贡献秩至少 g(X₀(p))，r=13 对所有充分大实际 p 可用。

## 当前缺口和工作文件

这仍不足以超过原有理秩的可用上界。同一约化点可能已有 CM 类产生这些贡献，需控制非 CM 点与其相关性。

将分量独立和逐阶放大用于惯性二次域的 CM 迹，直接强制大量有理解析秩一因子。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
