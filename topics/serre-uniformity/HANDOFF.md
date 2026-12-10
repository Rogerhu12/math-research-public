# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c77be66faaa9b84245917d939e7218f41e21451e。

## 近期已证明

- **R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point**（已证明）：[完整证明](results/R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point.md)。p≡5 mod8、K 在二分歧、J<1728、所有奇极宽度为偶。若有奇分歧或非整，所有分裂正接触 ℓ=a²+b² 满足 p|b、ℓ≥4p²+1，且其二次剩余矩阵必奇异，含整点和任意支撑大小。

- **R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles**（已证明）：[完整证明](results/R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles.md)。p≡5 mod8、d=−8∏qᵢ、正偶数个 3 mod4 真极，实际 K=Q(√−2)。由 Q(√p) 的正生成元和剩余符号给全交替矩阵 C，Selmer 维数为 1+nullity(C)，实际原点迫 det C=0。任意极号下都能实现非奇异的候选支撑。

- **R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants**（已证明）：[完整证明](results/R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md)。p≡5 mod8 时 K=Q(√(−2^η S_o))，S_o 为二标奇歧中非极者，η 为二赋值奇偶。实际二扭除两种野型外自带另一 Selmer 类。带号投影已触发且正号时，必有奇宽真极或 ≥p²+4 的正奇 1728 接触。

- **R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms**（已证明）：[完整证明](results/R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms.md)。同一图商曲面的几何主极化精确为 (p−(−1/p))/4 个，遍历判别式 −16p² 的非平方类模反演。Weil 限制给同一有理四维簇等量不同主极化；另有 (p−1)/2 个在 K 同构、整 Tate 模全同的有理曲面。

- **R2119-all-attained-fields-outside-the-actual-ternary-rotation-at-a-rational-cube**（已证明）：[完整证明](results/R2119-all-attained-fields-outside-the-actual-ternary-rotation-at-a-rational-cube.md)。J 为有理立方时，三挠旋转域 L 以外任意多个实际商域的全部层积 P 满足 V≫P^{2−ε}。若 L 不在所选商域合成域内则 V≫P^{4−ε}。二面体特征改由固定域 Q(√−3) 诱导。

- **R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist**（已证明）：[完整证明](results/R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md)。p≡5 mod8 的实际带号 4p 二降覆盖所有基本判别式 d、(d/p)=−1。严格核维数和根号决定全二 Selmer 维数，给出八种二进平方类的真实局部平面。正号且奇支撑全惰并为 3 mod4 时排除。

- **R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime**（已证明）：[完整证明](results/R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime.md)。p≡5 mod8 的带号 4p 系统，对任意奇基本判别式 d、(d/p)=−1，整个二 Selmer 空间由实二次域 Q(√p) 的平方类绝对确定，允许任意分裂型和素数个数。

- **R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp**（已证明）：[完整证明](results/R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp.md)。任意实际域上缺某 m≥p^{1/2+ε} 的允许阶，则 log⁺|J|≪p^{1/2+η}。因而所有整 J 大 p 在每个指定 CM 系统上都出现每个这样的大阶，含本原阶；非整缺大阶则分母占全高的比例趋一。

## 当前缺口和工作文件

矩阵奇异时不能仅靠二降排除。整点且 K=Q(√−2) 未由带号投影触发，需另证。

在高斯剩余条件和原符号的共同限制下研究更深提升。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
