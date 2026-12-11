# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7246dee03bf6c2517fbfae6ab3f60ad3cd0dd7b4。

## 近期已证明

- **R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences**（已证明）：[完整证明](results/R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md)。任意有理非 CM 曲线，满射影标记及其正规商的逐分支零次挠关系，整数系数总长至少为几何指标的常数倍（固定两个层外素数）。依次用两次 Eichler–Shimura 消挠，最高同源次数项保证非零，不限制标记域或惯性。

- **R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole**（已证明）：[完整证明](results/R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole.md)。真极、二标 S₃ 且符号域与 K 不同。每个预先指定的高阶主系列 p² 新形式，至少 ≫√p 对旋转迫超额解析阶。二标虚时逐对四维正号至少二阶零；实号时或此或原负号至少三阶。无 J 立方或分裂域线性无交假设。

- **R2119-the-complete-wild-and-dyadic-corrections-for-every-ternary-rotation-in-the-independent-case**（已证明）：[完整证明](results/R2119-the-complete-wild-and-dyadic-corrections-for-every-ternary-rotation-in-the-independent-case.md)。K≠M、J 非立方，三标主系列去掉旋转洁净性限制。根号精确等于两项校正之积。3 处两野三次投影同核，2 处三惯且二标未歧。仅 ν 在 T[3] 非平凡时需要校正。

- **R2119-formal-immersion-and-uniqueness-in-each-matched-eisenstein-sign-disk**（已证明）：[完整证明](results/R2119-formal-immersion-and-uniqueness-in-each-matched-eisenstein-sign-disk.md)。Eisenstein Cartan 匹配的 j=0 sign 盘，q≥5 且 q∤p(p−(−1/p)) 时高斯平方商形式浸入；每个几何盘至多一个 Q(i) 点。用判别式三四元数序的邻点计数处理三阶稳定子。

- **R2119-a-genuine-auxiliary-unipotent-mordell-weil-direction-for-every-newform-at-a-pole**（已证明）：[完整证明](results/R2119-a-genuine-auxiliary-unipotent-mordell-weil-direction-for-every-newform-at-a-pole.md)。真极 q，阶 pM，满像 d 且 1+d<q^M。在 p²d² 的每个因子层的新形式上实际 U_d 非平凡秩至少是 Hecke 域加 ζ_d 的次数。包括单素域上的 d 环类形式。

- **R2119-the-totally-real-cubic-neighbour-and-an-excess-order-alternative-for-positive-rational-cubes**（已证明）：[完整证明](results/R2119-the-totally-real-cubic-neighbour-and-an-excess-order-alternative-for-positive-rational-cubes.md)。正实 J>1728 为有理立方且二标 S₃ 时，用全实三次基变换比较实际秩。新四维正号中心至少二阶零，或老二面中心超出符号的最小阶；3 在 K 未歧时后者至少三阶。

- **R2119-all-cusps-of-the-binary-sign-curve-are-detected-by-the-gaussian-rank-zero-quotient**（已证明）：[完整证明](results/R2119-all-cusps-of-the-binary-sign-curve-are-detected-by-the-gaussian-rank-zero-quotient.md)。高斯秩零商在全部二标尖点形式浸入。若 J−1728 是正负有理平方则 J 必为整数。一般真极强迫同一个 4p² 新形式的标准和 −4 扭中心均非零、实际二标扭正秩且中心零。

- **R2119-positive-sign-irreducible-rankin-zeros-from-the-three-actual-two-isogeny-neighbours-of-a-cube**（已证明）：[完整证明](results/R2119-positive-sign-irreducible-rankin-zeros-from-the-three-actual-two-isogeny-neighbours-of-a-cube.md)。p>3000、J 立方、二分裂域 S₃ 且其二次域与 K 为不同虚二次域时，三个实际 2 邻点给出 9p² 非 CM 主系列扭四维不可约 Artin 表示的正号中心零。

## 当前缺口和工作文件

能按有限型选择，但尚不能用同样小的整数算子孤立任意单个 Hecke 包。

在满二标的旧空间使用此界，将三邻点的超额零推广至整 J。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
