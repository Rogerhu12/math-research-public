# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ed47b09815933d56fad267d6ee57554f521d123c。

## 近期已证明

- **R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field**（已证明）：[完整证明](results/R2119-supercuspidal-types-and-primitive-ring-class-characters-over-the-original-projective-field.md)。任意原始 K、任意分母。原射影域内每个本原超尖惯性型都给 ≫log(p+1) 个本原旋转逆对的真点及中心零。反过来每个指定本原旋转也得到这么多不同本原超尖型。单个 p+1 次原邻域的本原新秩与解析阶均 ≫φ(p+1)log(p+1)。

- **R2119-ordinary-division-fields-and-the-cm-l-functions-of-the-original-eisenstein-targets**（已证明）：[完整证明](results/R2119-ordinary-division-fields-and-the-cm-l-functions-of-the-original-eisenstein-targets.md)。K=M、p≡5 mod 12 的实际低角靶在所有好 ℓ≡13 mod 15 给普通类群范数塔的秩 sℓ−1 特征商，指定单变量 CM 函数消失阶至少 sℓ。小支撑整 J 迫 sℓ≥2，负号至少三。中央靶始终可取 13，首层是固定四次域上的六次根扩张。

- **R2119-the-real-two-division-sign-at-seven-and-nineteen-and-a-necessary-external-eisenstein-prime**（已证明）：[完整证明](results/R2119-the-real-two-division-sign-at-seven-and-nineteen-and-a-necessary-external-eisenstein-prime.md)。实际 K=M、无正奇阶 1728 接触、偶极阶。二标符号为 M 或 Q√3，后者在 7、19 处都迫使自同态环判别式 −12 和局部 [Jb]=[2]。中央外支撑为空则分母对数至少为 p^{1/16−ε}(1+X) 的常数倍。整 J 在两种符号下均须有外素，分裂者 ≥p²/4。

- **R2119-the-combined-contact-mass-across-all-eisenstein-depths-with-an-actual-fourth-order-part**（已证明）：[完整证明](results/R2119-the-combined-contact-mass-across-all-eisenstein-depths-with-an-actual-fourth-order-part.md)。实际 K=M、V>1 的任意已达层合积 P，正接触满足 UV≫εP^{2(√e+e^{2/3})/3−ε}。扣除所有所选系数素仍超一次。若 V≤P^{2√e−ε} 则 U≫εP^{2e^{2/3}/3−ε}。与 V=1 合并对所有 M 层给全支撑平方界。

- **R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class**（已证明）：[完整证明](results/R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class.md)。原 K=M 且无正奇阶 1728 接触，任意分母。所有已达层合积 P 同时满足 P²≪∏_{q≥5,3∤v_qJ}(q+1)，移走全部所选素数后仍有 R log log(4R)≫P。若正三次接触 U≤P^2.01，则除绝对有界子积外共用同一三次伴侣。

- **R2119-the-intrinsic-imaginary-three-class-obstruction-and-the-exact-radical-on-the-positive-prime-twists**（已证明）：[完整证明](results/R2119-the-intrinsic-imaginary-three-class-obstruction-and-the-exact-radical-on-the-positive-prime-twists.md)。原 K=M、p≡5 mod 12 的三条真实 p 扭，在二进好且外支撑素 q≡1 mod 3、(q/p)=−1 时给精确三同源维数和未分歧线根基，含三进非单位。镜域 Q√−3p 的三类秩零则解析秩一、三主 Sha 零，整 J 时 S_j≫p^δ。任意类数另给两侧三主群精确计算的条件。

- **R2119-exact-cassels-tate-radicals-on-the-unramified-cubic-lines-from-one-class-and-its-two-translates**（已证明）：[完整证明](results/R2119-exact-cassels-tate-radicals-on-the-unramified-cubic-lines-from-one-class-and-its-two-translates.md)。原宽六在指定局部条件下，所有未分歧三次线的 Cassels–Tate 根基由普通类群或模 9 射线类群商精确判定。p≡1 mod 9 时原二标线同时在两靶根基内或同时在外，由一个 p 上素理想决定。给三指数共同计数式及一侧精确满三 Selmer 维数。

- **R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent**（已证明）：[完整证明](results/R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent.md)。任意原 K、整或非整 J、p≡1 mod 3。原三次域上三同源 Selmer 线可提升到对偶满三 Selmer 群，当且仅当有限个迹零对角三次式之一处处可解。普通理想类检验失败即迫原线在 Cassels–Tate 根基外，三同源 Sha 至少二维，满三 Selmer 上界省二。两侧所有线皆可检验。

- **R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three**（已证明）：[完整证明](results/R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three.md)。任意实际 K、整或非整 J、p≡1 mod 3 的每个宽六靶。原二标 S₃ 线都在首侧三同源及满三 Selmer 群中，原三次域迹零范型处处表示 2s/b。秩零则原线进入 Sha[φ]，解析秩零则 Sha[3] 至少二维。

- **R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six**（已证明）：[完整证明](results/R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md)。真宽六在此前局部条件下，原二标三次域必在迹零平面表示 2/b。每条三次线的普通理想类给两侧秩上界及 Sha 下界。p≡1 mod 9 时，原域中 p 上线性素理想的类非立方即迫使同一原线同时落入两个靶的 Sha[φ]。

## 当前缺口和工作文件

对整条投影纤维按本原旋转筛选，用小除子与整格计数估计每个指定旋转所见的不同惯性型总数。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
