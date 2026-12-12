# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：669a1827c850427554c123d636f7f4dc50d66685。

## 近期已证明

- [**R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve**](results/R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) 已证明。所有 p≡1 mod8 时，1728 上被四阶自同构保持的各非分裂标记按旋转奇偶恰给出两个独立二次 Kummer 特征。即使预先规定全部高斯射影除法数据及任意有限个有理二次符号，完全分裂类仍排除恰 1/4，符合条件的反射类排除恰一半。整 j 时反射素因子的允许值只剩三个共同符号参数。

- [**R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings**](results/R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md) 已证明。全射影标记模曲线有一个几何上等于 X(p) 的有理模型，CM 标记仍在同一个导子 p 环类域上。取 5 处 Frobenius 精确杀挠，以单个下降 5 同源靶点排除主除子抵消。由此 h_K=o(p³) 已强制某个非二次实际旋转特征有非挠 CM 投影，h_K≤p^{3−ε} 可取满阶 m。

- [**R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet**](results/R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet.md) 已证明。实际 p>37 取 b 为 p≡3 mod4 时的因子 2 与 p≡2 mod3 时的因子 3 之积。m=(p+1)/b 阶旋转子扩张包含于导子 p 环类域，p 处全分歧。若 4b h_K/w_K 小于 X₀(p) 的 gonality，则不假定导数非零便有非二次实际旋转特征可用配对对数检验。更给出指定阶 d 的判据，h_K≤p^{1−ε} 时可取满阶 m。

- [**R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field**](results/R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field.md) 已证明。固定实际射影除法域的非二次旋转特征，若相应素级 Heegner 投影非挠，两项相反 Fourier 对数与固定 Heegner 对数的行列式必须为零。其微分在每个满基分支非恒零，所有尖点均为简单零，给出真极点归一深度的局部显式上界。

- [**R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions**](results/R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md) 已证明。p≡1 mod8 时给出任意有理点对的有理二挠 Kummer 平方类。符号由实周期两端决定，p 指数由有理超奇异类在二类群中模四的位置决定。特别 p≡17 mod24 时，整 j 也须在每个 v_r(j) 非三倍的 r≥5、r≠p 上满足同一个显式二次检验。

- [**R2119-exact-inert-prime-traces-and-all-principal-dyadic-twist-ranks**](results/R2119-exact-inert-prime-traces-and-all-principal-dyadic-twist-ranks.md) 已证明。p≡1 mod8，原曲线模二 Eisenstein 局部化中每个 2ʲ 阶主系列恰有 2^{j−2}(e−1) 个嵌入。对每个 r≡1 mod4 且为 p 的非平方，v₂(a_r−1−r)=2^{2−j}，含四次型；任意多个这样的素数给出的每个实扭都恰为秩一。利用剩余表示与普通二进格去掉模八限制。

- [**R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs**](results/R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs.md) 已证明。所有 p≡1 mod8 的实际真极点 r，其实四次子域中四个指定圆单位的二次剩余符号不能交替。这个可直接计算的禁式在 r≡±1 mod p 两类中各排掉恰 1/8。记录实际尖点时，由实分支唯一确定必须同号的相邻两项。

- [**R2119-twist-ranks-from-a-single-local-valuation-on-every-eisenstein-branch**](results/R2119-twist-ranks-from-a-single-local-valuation-on-every-eisenstein-branch.md) 已证明。对每个 p≡1 mod8 和原曲线上任一模二 Eisenstein 提升 f，任取有限个奇素数 r≠p 满足 v₂(a_r(f)−r−1)≤1，其素判别特征乘积对应的扭曲恰有解析秩为奇偶性所迫的最小值。包含非二次局部型、非整闭 Hecke 环与等号边界。条件可在实际曲线之前检验。

## 当前缺口和工作文件

这约束了 j−1728 每个奇重素因子，但不能保证存在取到禁号的素数。需把剩余条件与 j、分母及 p 处同一射影标记相联。

把高斯标记特征写成显式类域条件，并把三次 gonality 范围内的 CM 投影转为实际满标记微分约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
