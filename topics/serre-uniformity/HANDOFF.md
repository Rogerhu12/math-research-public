# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ec8a41f4b6fb15201ac439126ca85d6913dbc966。

## 近期已证明

- **R2119-the-fixed-fermat-quadratic-twist-excludes-the-cube-class-four-at-the-actual-integral-eisenstein-point**（已证明）：[完整证明](results/R2119-the-fixed-fermat-quadratic-twist-excludes-the-cube-class-four-at-the-actual-integral-eisenstein-point.md)。整 J、实际 K=M 时 [zb]=[4] 这一整支绝对排除，适用于 z=J 及可用的 U,V，无须 9∣p+1。第五有理靶为固定 Fermat 曲线的 p* 二扭；二下降与 CM 逆定理给解析秩一，辅助扭控制归一导数分母，得到 Reg≪εp^{7/8+ε} 和任意分母 X≪εp^{15/8+ε}log(2p(1+H))。

- **R2119-full-height-from-bounded-multiplicity-at-any-single-actual-eisenstein-angle**（已证明）：[完整证明](results/R2119-full-height-from-bounded-multiplicity-at-any-single-actual-eisenstein-angle.md)。实际 K=M 时任何一个非零角的重数 ≤R 即有全高 h(J)≪ᵣp²log(2p)，含所有有理分母和低角有理秩。用全迹坐标、等权二次关系和逐项截短的 Wronskian 控制首项后固定窗口；x=z,z/b 各自给无符号近线性支撑界或同一全高界。 即使非整也排同 p 二层。

- **R2119-rank-uniform-regulator-bounds-on-the-original-gaussian-and-eisenstein-twists**（已证明）：[完整证明](results/R2119-rank-uniform-regulator-bounds-on-the-original-gaussian-and-eisenstein-twists.md)。原高斯三条有理四次扭曲（立方支另三条）及艾森斯坦每套五条，均有 X≤exp(C(r+1)²log(2r+2)) p log(2p(1+H)) Reg。整点逐曲线强制 Reg≥p^{1−ε} 或秩至少为 √(log p/log log p) 量级；有界秩下 Reg≫ᵣ p/log p。

- **R2119-a-threefold-period-for-the-enhanced-character-of-the-original-cartan-graph**（已证明）：[完整证明](results/R2119-a-threefold-period-for-the-enhanced-character-of-the-original-cartan-graph.md)。任意有理 J 同一实际 K：由 Cartan 图商 B 的增强商 B[m]→A[m] 构造生成三维的周期。相对 12 月 7 日旧三维式 (10) 提升 (m/n)^{2/3}，m=n 浅层为已有界；类数＞1 有有效 n^{2/3}m^{5/3}≪εH_J D^{5/6+ε}。正号整小支撑的有效下界为 D≫εp^{18/5−ε}。

- **R2119-the-reduced-denominator-selects-the-weil-multiplier-on-the-five-odd-cm-levels**（已证明）：[完整证明](results/R2119-the-reduced-denominator-selects-the-weil-multiplier-on-the-five-odd-cm-levels.md)。五个奇素判别式 −d 的真实 CM 比较，无需共同二标：约分后分母的平方自由核 s 单独决定奇层 Weil 乘子的额外因子 2，判据为 (d/s)=−1。p≡3 mod 8 的负扭点必须有奇数个特定奇阶极点，且 s≫n^{12/5+η}，n 为同时匹配的惰性奇层乘积（素因子＞3）。

- **R2119-the-deeper-original-cardano-side-at-two-and-its-own-conductor-bound**（已证明）：[完整证明](results/R2119-the-deeper-original-cardano-side-at-two-and-its-own-conductor-bound.md)。实际双符号域均为 M 的整 J：按原 Weil 符号定向，四标 halving 和局部互反确定 r_U=0、r_V=2，v₂J≥13 且 v₂U=4、v₂V=v₂J−4；3∤v₂J 时仅深因子的立方支撑就给 p≪η(1+R_V)^{1+η}。D 或 e 退化时两侧还各有单独的三进单位与负符号检验。

- **R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation**（已证明）：[完整证明](results/R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md)。实际 K=M 的五种低阶有理靶 B 各有 log⁺|J|≪ᵣp log(2p(1+h(J))) Reg B。整 J 时 Reg B≫ᵣp/log p。9∣p+1 且某个 zb∼4 时，Y²=X³+p²/4、Y²=X³+p⁴/4 均恰秩一，所有非挠有理点标准高度都 ≫p/log p。

- **R2119-the-odd-squareclass-and-symplectic-type-of-the-original-gaussian-quartic-target**（已证明）：[完整证明](results/R2119-the-odd-squareclass-and-symplectic-type-of-the-original-gaussian-quartic-target.md)。实际 K=Q(i)，高斯四次靶的奇平方类恰为原分母的平方自由核 s，p 处四次支撑消失。p≡7(8) 时反向 R(x) 的模 p 非平方素数恰为宽度非四倍的惰性极；p≡3(8) 用系数素处 Weil 乘子从 s 和二进位确定全局符号。给三个实际有理秩与支撑图的必要条件。

- **R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime**（已证明）：[完整证明](results/R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime.md)。实际 K=k₂=M、整 J，取 Z=U,V 及 x=Zb^h（h=0,±1）。存在统一分配 {r_U,r_V}={0,2}；除 e₃(A_x) 奇、W₃(A_x)(−3/R_x)=+ 且 v₂(4^{1−h}x)≡2r_Z 三者同时成立，皆有 p≪η(1+R_x)^{1+η}。v₂b≢2 时每侧至少两行。

- **R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets**（已证明）：[完整证明](results/R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets.md)。原 K=k₂=M 整 J：D=Jb/4 与 L=4ⁿp·(J/(4b))^{−n} 在对侧支撑逐素为立方，n=(p+1)/3。9∣p+1 时所有反向 U 素数使 −p 成六次幂；D 非立方则两个实际靶 F=Dp^{±1} 的三同源 Selmer 同含平面 ⟨D,p⟩。

- **R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module**（已证明）：[完整证明](results/R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md)。实际 K=k₂=M、整 J，无须同二挠：在三处定出同一个全局辛乘子。按 Δ=−3s²、[s]=1 或 −3 定序 U、V。R_{Jb} 中来自 U 的素数全裂于 Q(√−p)，来自 V 的全有 (q/p)=1；在 M 分裂者 4q≥p²。p≡5(12) 时 R_{J/b} 的 U 侧全为 1(4)。 即使三倍赋值，任意 q≡7(12) 整除 U 也有 4q≥p²；同向分裂素还强制 Jb/4 局部立方。

## 当前缺口和工作文件

把同余数曲线的解析导数整性用于高斯半接触；继续处理剩余立方类及变化旋转域。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
