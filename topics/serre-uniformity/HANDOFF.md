# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a5cb0d33e7f08c3f5776631cf95891eead84873e。

## 近期已证明

- [**R2119-exact-positive-dual-new-torsion-away-from-six-p**](results/R2119-exact-positive-dual-new-torsion-away-from-six-p.md) 已证明。所有辅助素数 r≥5、r≠p 的对偶新核正号有理挠除 6p 外恰由 D_b 生成，阶为 gcd((p−1)/2,r+1) 去 6 部。把惯性迹关系搬到满射影基上的对数微分，经 (t−1)e_U 单射到 Borel 不变微分；r 部用两分支模型排除。

- [**R2119-exact-rational-cusp-images-and-rational-polarization-kernels**](results/R2119-exact-rational-cusp-images-and-rational-polarization-kernels.md) 已证明。以原曲线全部有理挠与退化注入计算单线新商两号的有理尖点像。负号 D、Z 投影独立且阶 e′/m、n′，正号阶 m₊/m。对偶新核到新商极化在有理点上两号核分别恰为 m、gcd(m,r+1) 阶。

- [**R2119-independent-rational-hecke-traces-at-every-large-level**](results/R2119-independent-rational-hecke-traces-at-every-large-level.md) 已证明。任取原正规化子曲线上 k 个在 p 处超奇异 j 两两不同的有理点，其 k−1 个点差与各点全部短素数 Hecke 度零迹（留两素数）在有理自由群里同时独立，秩至少 ≫ k p^{1/8}/log p。由正则模型非特殊链交数直接读出模 p−1 的系数差，不要求 Merel 公因子非平凡。

- [**R2119-simultaneous-separation-from-all-rational-supersingular-vertices**](results/R2119-simultaneous-separation-from-all-rational-supersingular-vertices.md) 已证明。每个有理超奇异起点 x，固定 ℓ=101 或 103，每个 q 在 cp^{1/8} 到两倍之间，有一个终点在 T_{ℓq}[x] 中系数恰为 w_x，且在任一别的有理起点或别的 1、ℓ、q′、ℓq′ 级均无贡献。将跨起点碰撞同源与 Frobenius 共轭比较，迫使小自同态交换。

- [**R2119-the-three-primary-eisenstein-exponent-and-all-odd-rational-torsion**](results/R2119-the-three-primary-eisenstein-exponent-and-all-odd-rational-torsion.md) 已证明。3 主部指数和循环性也准确落到有理尖点子群，故原 J_ns⁺(p) 的全部奇数阶有理扭点均来自尖点。由权二 Hasse 不变量和相反留数排除最高一层，降一层后在 étale 钻石覆盖上控制指数，并在特征三处理野分歧稳定子。

- [**R2119-pairing-arbitrary-local-points-on-the-original-normalizer**](results/R2119-pairing-arbitrary-local-points-on-the-original-normalizer.md) 已证明。任意两个 X_ns⁺(p)(Q_p) 点之差的普通 Kummer 配对为 p^{−3log(Φ₁/Φ₂)} 模 m 次幂。无特征零同源和原域好约化要求。利用 p 级惯性排除形变参数赋值小于一，再在闭圆盘上比较。全局有理点对给出所有相遇素数上的幂剩余条件。

- [**R2119-the-rational-cusp-invariants-including-two-and-three**](results/R2119-the-rational-cusp-invariants-including-two-and-three.md) 已证明。计入 2、3 后原曲线的几何尖点子群有理不动部分仍为循环群，精确阶 gcd(e/d,dθ′(1))，d=12/gcd(12,p+1)，θ 为 Carlucci 元。由主除子模的余不变量及分母精确阶得到。

- [**R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared**](results/R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md) 已证明。对每个 p≥5，权二平凡特征 p² 新形式不存在模 p 迹 T_q≡1+q 的系统。控制中间尖点的严格分母，再以低于 Hasse 滤过的权作一级迹。故 p>37 时原 Jacobian 的全部素于六有理扭点恰为阶 m 的有理尖点循环群。

## 当前缺口和工作文件

剩余特征 p 的正号挠不能由 p 处异特征惯性迹约束排除。

在 rp² 到 r 的迹上控制中间尖点分母，排除剩余特征 p 的正号次数特征。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
