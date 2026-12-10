# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：31ab32aaccacb5b1ffbd4f9bba3c3f5a6087f372。

## 近期已证明

- **R2119-the-actual-binary-sign-in-a-third-power-conductor-window-at-the-conductor-two-gross-factor**（已证明）：[完整证明](results/R2119-the-actual-binary-sign-in-a-third-power-conductor-window-at-the-conductor-two-gross-factor.md)。p≡3 mod8，θ 为原二标号去掉 p 的因子。若 θ(−1)=(−1)^b₂θ，则 cond θ≫p^{1/3−ε}，无实际商域、分母或支撑限制。进程均方经 Poisson 化为已证明的 Type I 估计。

- **R2119-a-type-i-bound-for-the-fourier-transform-of-the-split-quadratic-character**（已证明）：[完整证明](results/R2119-a-type-i-bound-for-the-fourier-transform-of-the-split-quadratic-character.md)。完成二标 Gross 平均需要的双线性估计。对 K 为 χ(x(x+1)) 归一傅里叶变换，在 MN²≥p^{1+δ} 的指定 Type I 范围有幂次节省。通过两族整数方程和所有扩域矩直接证明分层。

- **R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point**（已证明）：[完整证明](results/R2119-a-necessary-singular-residue-matrix-on-the-shifted-primes-of-a-positive-sign-integral-point.md)。p≡5 mod8、K 在二分歧、J<1728、所有奇极宽度为偶。若有奇分歧或非整，所有分裂正接触 ℓ=a²+b² 满足 p|b、ℓ≥4p²+1，且其二次剩余矩阵必奇异，含整点和任意支撑大小。

- **R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles**（已证明）：[完整证明](results/R2119-an-absolute-wild-cassels-matrix-and-simultaneous-quartic-exclusion-for-any-even-number-of-true-poles.md)。p≡5 mod8、d=−8∏qᵢ、正偶数个 3 mod4 真极，实际 K=Q(√−2)。由 Q(√p) 的正生成元和剩余符号给全交替矩阵 C，Selmer 维数为 1+nullity(C)，实际原点迫 det C=0。任意极号下都能实现非奇异的候选支撑。

- **R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants**（已证明）：[完整证明](results/R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md)。p≡5 mod8 时 K=Q(√(−2^η S_o))，S_o 为二标奇歧中非极者，η 为二赋值奇偶。实际二扭除两种野型外自带另一 Selmer 类。带号投影已触发且正号时，必有奇宽真极或 ≥p²+4 的正奇 1728 接触。

- **R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms**（已证明）：[完整证明](results/R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms.md)。同一图商曲面的几何主极化精确为 (p−(−1/p))/4 个，遍历判别式 −16p² 的非平方类模反演。Weil 限制给同一有理四维簇等量不同主极化；另有 (p−1)/2 个在 K 同构、整 Tate 模全同的有理曲面。

- **R2119-all-attained-fields-outside-the-actual-ternary-rotation-at-a-rational-cube**（已证明）：[完整证明](results/R2119-all-attained-fields-outside-the-actual-ternary-rotation-at-a-rational-cube.md)。J 为有理立方时，三挠旋转域 L 以外任意多个实际商域的全部层积 P 满足 V≫P^{2−ε}。若 L 不在所选商域合成域内则 V≫P^{4−ε}。二面体特征改由固定域 Q(√−3) 诱导。

- **R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist**（已证明）：[完整证明](results/R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md)。p≡5 mod8 的实际带号 4p 二降覆盖所有基本判别式 d、(d/p)=−1。严格核维数和根号决定全二 Selmer 维数，给出八种二进平方类的真实局部平面。正号且奇支撑全惰并为 3 mod4 时排除。

## 当前缺口和工作文件

原系数纯二标分支获得更大非消失窗口。相反根号和大导子仍开。

把进程均方与原类群上的较高旋转结合，寻求选定原阶的真实非消失。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
