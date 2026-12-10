# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7640709311d9e10bbc3fe8ab8072c080cdb75d1c。

## 近期已证明

- **R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime**（已证明）：[完整证明](results/R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime.md)。p≡5 mod8 的带号 4p 系统，对任意奇基本判别式 d、(d/p)=−1，整个二 Selmer 空间由实二次域 Q(√p) 的平方类绝对确定，允许任意分裂型和素数个数。

- **R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp**（已证明）：[完整证明](results/R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp.md)。任意实际域上缺某 m≥p^{1/2+ε} 的允许阶，则 log⁺|J|≪p^{1/2+η}。因而所有整 J 大 p 在每个指定 CM 系统上都出现每个这样的大阶，含本原阶；非整缺大阶则分母占全高的比例趋一。

- **R2119-class-by-class-reciprocity-for-integral-periods-of-a-varying-cm-system**（已证明）：[完整证明](results/R2119-class-by-class-reciprocity-for-integral-periods-of-a-varying-cm-system.md)。对每一普通理想类截出的 CM theta 行，任意同一整周链上的归一化周期在 k 上按 Artin 理想平移；一行非零便给所有类周期上界的几何平均下界 exp(−O(log N+√D log²D/h))。对类群满轨可在最优商上直接使用。

- **R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube**（已证明）：[完整证明](results/R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md)。J 非有理立方时任意选取全部实际商域和层深，合积 P 迫正奇 1728 接触与非三倍零极的总根积 ≫P^{2−ε}；删尽所选系数素后仍 ≫P^{1−ε}。S₄ 的三维单项表示配平凡表示，复共轭使所有层同时付给同一整数。

- **R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants**（已证明）：[完整证明](results/R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants.md)。任意实达 p 若一个指定 CM 系统缺允许阶，则所有奇非裂深度合积 Λ 满足 Λ/p≪p^ε，包括整 J。每条曲线至多一个充分大 p 可缺阶。满支撑时剔去 T[6] 得只在 p 处分歧的 K 上循环商，类群导子 p，秩下界线性于其次数及 CM 维数之积。

- **R2119-the-original-binary-sign-alone-in-a-quarter-power-window-with-no-restriction-on-the-cartan-field**（已证明）：[完整证明](results/R2119-the-original-binary-sign-alone-in-a-quarter-power-window-with-no-restriction-on-the-cartan-field.md)。p≡3 mod 8，θ 为二标号 δ 去掉可能的 χ_{−p} 因子。若 θ(−1)=(−1)^{b₂(θ)}，必有 cond θ≫p^{1/4−ε}。使用二次多项式在外导子上的均方、模 p 平移及四次矩，无预设 K、极点、整性或角阶条件。

- **R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support**（已证明）：[完整证明](results/R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support.md)。在带号 Steinberg 真极二降中纳入任意多个 ℓ≡1 mod 4 且 (ℓ/p)=1 的二标分裂素，显式确定两侧同源 Selmer 群和 p 行。一极时给出直接可判的秩零排除。

- **R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field**（已证明）：[完整证明](results/R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md)。若 J=t³，三挠四线的实际二次域 L 与原 K 不同，则不计类数，rad(6D_K D_L)≫P^{4−ε}，P 可取同一 K 全部深度积。K 为 Eisenstein 域时更有 |D_L|≫P^{8−ε}。

## 当前缺口和工作文件

Selmer 维一即排除实际正秩投影。野二型及实际商域对矩阵的制约仍需结合。

落实二处分歧的 Kummer 像及严格核，检验原接触与极点相容性。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
