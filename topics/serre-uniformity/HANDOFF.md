# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：575c88eadc9260c852500bb77bc9c12e7141b408。

## 近期已证明

- [**R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set**](results/R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md) 已证明。固定 k 个不同超奇异约化的有理点，同时独立的有理 Hecke 迹素数个数提高到 ≫_k √p/log²p，且包含 k−1 个点差；Hom 四元格最短二平面内用二次型表示数，平面外用三阶 Gram 行列式整除 p。

- [**R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer**](results/R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md) 已证明。实际非 CM 点的每个满辅助 r≥5 的深层循环除法靶点差，自由 Hecke 作用整满射到全分量商作用，含全部剩余素级次数系统以外的系统。每层在一条 rⁿ 线定义域中贡献秩至少 g(X₀(p))，r=13 对所有充分大实际 p 可用。

- [**R2119-the-integral-good-hecke-image-on-the-full-component-quotient**](results/R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md) 已证明。记 g₀=g(X₀(p))。全分量商 C_p 的好 Hecke 像作为加法群恰为 (Z/(p−1))^{g₀−1} 加 Z/gcd(12,p−1)，模 2 维数为 g₀。用满 p 基上展开的横截变换排除只支持 p 倍数的剩余尖点形式，含特征 2、3。

- [**R2119-the-full-supersingular-relation-for-tame-isogeny-targets**](results/R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md) 已证明。原曲线上实际点的任意素于 p 的同源靶点差，在同一 p 处专化得到 B⁰ 模 p−1 再除以 (12/w_x) 的 Hecke 映射。由正则模型各链解出精确关系，适用于分歧的单个靶点，不乘局部次数，模 2 给出整个 B⁰/2 作为分量目标。

- [**R2119-no-new-torsion-in-any-full-projective-auxiliary-tower**](results/R2119-no-new-torsion-in-any-full-projective-auxiliary-tower.md) 已证明。任意满射影辅助素数 r≥5 的全部幂次射影域之合成上，原 Jacobian 无任何新增挠点。对任一满足好素数 Eichler–Shimura 关系的有理模 Jacobian 或商，挠点至多降到行列式二次域合成。用行列式一的对合与幺幂元分别处理奇部与二部。

- [**R2119-all-positive-rational-torsion-on-the-one-line-curve-away-from-six**](results/R2119-all-positive-rational-torsion-on-the-one-line-curve-away-from-six.md) 已证明。整个单线 Jacobian 的正号有理挠在 6 外恰为 D₊ 生成的循环群。两处满基上的变换与尖点首项比较给出 Borel 空间维数上界，无需预设 U_r 本征值。

- [**R2119-excluding-positive-r-new-eisenstein-systems-in-characteristic-p**](results/R2119-excluding-positive-r-new-eisenstein-systems-in-characteristic-p.md) 已证明。任意辅助 r≥5、r≠p，正号 r-new 的 r 与 rp² 权二新形式均无剩余特征 p 的次数系统。由中间尖点严格分母界和 Hasse 除法推得；从而对偶新核正号在 6 外全部有理挠阶恰为 gcd(e,r+1)′。

- [**R2119-exact-positive-dual-new-torsion-away-from-six-p**](results/R2119-exact-positive-dual-new-torsion-away-from-six-p.md) 已证明。所有辅助素数 r≥5、r≠p 的对偶新核正号有理挠除 6p 外恰由 D_b 生成，阶为 gcd((p−1)/2,r+1) 去 6 部。把惯性迹关系搬到满射影基上的对数微分，经 (t−1)e_U 单射到 Borel 不变微分；r 部用两分支模型排除。

## 当前缺口和工作文件

k 依赖尚不能用于全体有理超奇异点，尤其是 k 随 p 增长时。所得秩尚小于环境维数。

把碰撞同源与 Frobenius 共轭合成，计数反交换二元格中偏离最短直线的向量，消去起点数损失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
