# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e2fe334299a06973517ed0790395b1be3a9960e6。

## 近期已证明

- **R2119-full-original-rotation-support-at-almost-every-squarefree-auxiliary-level-below-the-original-prime**（已证明）：[完整证明](results/R2119-full-original-rotation-support-at-almost-every-squarefree-auxiliary-level-below-the-original-prime.md)。对任意固定 δ>0，所有 d≤p^{1−δ} 的奇无平方辅助层，(d,p+1)=1、pd≡3 mod4。除 p^{o(1)} 个 d，Q√−pd 上导子 √−pd 的全部类扭同时有每个允许的 p 旋转。分母有公因子时仍能控制首项标签相撞。

- **R2119-a-single-added-split-pole-changes-the-fourth-sign-while-all-lower-tests-are-fixed**（已证明）：[完整证明](results/R2119-a-single-added-split-pole-changes-the-fourth-sign-while-all-lower-tests-are-fixed.md)。固定原 K 与一个负极号，仅添一枚 1 mod4 分裂真极参数就能保持低层不变并使四次号取两值。任意多个同型附加极也可保持全二降维数三。

- **R2119-fourth-descent-equidistribution-at-a-genuine-gaussian-shifted-prime-with-the-directed-frobenius-congruence-imposed**（已证明）：[完整证明](results/R2119-fourth-descent-equidistribution-at-a-genuine-gaussian-shifted-prime-with-the-directed-frobenius-congruence-imposed.md)。移动 ℓ=A²+B²、p|B、(A/p)=−1 的真实高斯移位分裂素。在保原二降与局部零类的指定 Frobenius 条件下，全部四次交替矩阵等分布。

- **R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph**（已证明）：[完整证明](results/R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md)。原图极化上的非零高斯权一角字符比的共同核含于 μ₄，全部奇素幂均被看见，最大角阶 ≫log p。每个原图在指定标记平移上有无界多个不同本原形式取非零值。

- **R2119-independent-fourth-descent-frobenius-conditions-at-every-prime-in-a-prescribed-simultaneous-exceptional-level**（已证明）：[完整证明](results/R2119-independent-fourth-descent-frobenius-conditions-at-every-prime-in-a-prescribed-simultaneous-exceptional-level.md)。共用真实极号与 K=Q√−r 的 s 个候选层，移动 r 可独立预置各层全部四降矩阵。单极的同时异常候选排除比例至少 1−2^{−s}。

- **R2119-exact-fourth-descent-densities-on-the-genuine-wild-binary-twists-with-all-positive-sign-dyadic-types-in-one-argument**（已证明）：[完整证明](results/R2119-exact-fourth-descent-densities-on-the-genuine-wild-binary-twists-with-all-positive-sign-dyadic-types-in-one-argument.md)。d=−4QR、−8QR 的真实野二型与正奇型共用范数方余补，变一个移位歧素时全四次矩阵等分布。可另带固定惰性移位素。

- **R2119-an-exact-fourth-descent-density-for-every-fixed-list-of-signed-true-poles-with-one-moving-cartan-ramification-prime**（已证明）：[完整证明](results/R2119-an-exact-fourth-descent-density-for-every-fixed-list-of-signed-true-poles-with-one-moving-cartan-ramification-prime.md)。固定任意奇数个 3 mod4 真实极号候选，K=Q√−r 仅移动一个歧素。全部四下降交替矩阵在相容 r 中等分布，单极时四次检验正好排一半，可同时固定未歧辅助 Frobenius 条件。

- **R2119-uniform-level-eight-openness-and-a-hasse-principle-at-every-two-power-level-of-the-actual-signed-twist**（已证明）：[完整证明](results/R2119-uniform-level-eight-openness-and-a-hasse-principle-at-every-two-power-level-of-the-actual-signed-twist.md)。真实带号二扭的二进像包含模八主同余子群，指数 6 或 12。每个二幂层 H¹、H² 满足 Hasse 原理，Sha 类在全局 Weil–Châtelet 群逐层可除。

## 当前缺口和工作文件

辅助层已能逼近 p。缺口是将广泛支撑变为原点上的排除，尤其当辅助素数的射影像都满时。

在原标记域上的多个辅助表示中比较不同旋转商的秩，利用辅助层可预先指定若干因子这一点。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
