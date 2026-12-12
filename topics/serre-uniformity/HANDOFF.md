# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：978ee875dfe18e8fbc260b7fd06c21b5a90ef894。

## 近期已证明

- [**R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer**](results/R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md) 已证明。对每个奇 s^v∥p−1，实际满辅助除法塔每一深层必出现全部惯性阶 s^j（1≤j≤v）的主系列特征零本征形式，无一遗漏。惯性迹减二的行列式长度与菱形覆盖给出的维数恰相等，含 s=3 顶层分歧。

- [**R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p**](results/R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p.md) 已证明。单线 Jacobian 负号全部有理挠在 6p 外恰为已知 D、Z 两个尖点因子，且均属对偶新核，含剩余特征 r。把除去 J₀(r) 后的类提升，(t−1)e_U 消去提升歧义并给出迹零 Borel 类。

- [**R2119-quarter-power-separation-simultaneously-from-all-rational-supersingular-sources**](results/R2119-quarter-power-separation-simultaneously-from-all-rational-supersingular-sources.md) 已证明。同时允许任意多个不同有理超奇异约化点，原有理 Jacobian 的自由秩下界提高到 ≫_ε k p^{1/4−ε}/log p。若要求每个起点同一整段素数均可用（留一素数），可取指数 1/6−ε。用 Frobenius 反交换格从碰撞同源恢复源核。

- [**R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set**](results/R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md) 已证明。固定 k 个不同超奇异约化的有理点，同时独立的有理 Hecke 迹素数个数提高到 ≫_k √p/log²p，且包含 k−1 个点差；Hom 四元格最短二平面内用二次型表示数，平面外用三阶 Gram 行列式整除 p。

- [**R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer**](results/R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md) 已证明。实际非 CM 点的每个满辅助 r≥5 的深层循环除法靶点差，自由 Hecke 作用整满射到全分量商作用，含全部剩余素级次数系统以外的系统。每层在一条 rⁿ 线定义域中贡献秩至少 g(X₀(p))，r=13 对所有充分大实际 p 可用。

- [**R2119-the-integral-good-hecke-image-on-the-full-component-quotient**](results/R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md) 已证明。记 g₀=g(X₀(p))。全分量商 C_p 的好 Hecke 像作为加法群恰为 (Z/(p−1))^{g₀−1} 加 Z/gcd(12,p−1)，模 2 维数为 g₀。用满 p 基上展开的横截变换排除只支持 p 倍数的剩余尖点形式，含特征 2、3。

- [**R2119-the-full-supersingular-relation-for-tame-isogeny-targets**](results/R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md) 已证明。原曲线上实际点的任意素于 p 的同源靶点差，在同一 p 处专化得到 B⁰ 模 p−1 再除以 (12/w_x) 的 Hecke 映射。由正则模型各链解出精确关系，适用于分歧的单个靶点，不乘局部次数，模 2 给出整个 B⁰/2 作为分量目标。

- [**R2119-no-new-torsion-in-any-full-projective-auxiliary-tower**](results/R2119-no-new-torsion-in-any-full-projective-auxiliary-tower.md) 已证明。任意满射影辅助素数 r≥5 的全部幂次射影域之合成上，原 Jacobian 无任何新增挠点。对任一满足好素数 Eichler–Shimura 关系的有理模 Jacobian 或商，挠点至多降到行列式二次域合成。用行列式一的对合与幺幂元分别处理奇部与二部。

## 当前缺口和工作文件

这是实际的大扩域自由秩约束，原有理点轨道一般只给出分量商的一部分。还需将原有理输入与指定因子联系或证明扩域秩障碍。

处理二幂惯性特征并对原有理点和任意多个有理约化点量化各个惯性阶必需的维数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
