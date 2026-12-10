# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b137d89efc3b8381744d997ac395b9223aa5e83e。

## 近期已证明

- **R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent**（已证明）：[完整证明](results/R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent.md)。任意原 K、整或非整 J、p≡1 mod 3。原三次域上三同源 Selmer 线可提升到对偶满三 Selmer 群，当且仅当有限个迹零对角三次式之一处处可解。普通理想类检验失败即迫原线在 Cassels–Tate 根基外，三同源 Sha 至少二维，满三 Selmer 上界省二。两侧所有线皆可检验。

- **R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three**（已证明）：[完整证明](results/R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three.md)。任意实际 K、整或非整 J、p≡1 mod 3 的每个宽六靶。原二标 S₃ 线都在首侧三同源及满三 Selmer 群中，原三次域迹零范型处处表示 2s/b。秩零则原线进入 Sha[φ]，解析秩零则 Sha[3] 至少二维。

- **R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six**（已证明）：[完整证明](results/R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md)。真宽六在此前局部条件下，原二标三次域必在迹零平面表示 2/b。每条三次线的普通理想类给两侧秩上界及 Sha 下界。p≡1 mod 9 时，原域中 p 上线性素理想的类非立方即迫使同一原线同时落入两个靶的 Sha[φ]。

- **R2119-a-single-gaussian-quadratic-twist-family-at-every-attained-layer**（已证明）：[完整证明](results/R2119-a-single-gaussian-quadratic-twist-family-at-every-attained-layer.md)。旧有共同高斯三标题第 1 项与小三循环素定理的显式推论。U=1 时全 P≤64D、同组 m≤16√D。共同二扭族及渐近幂次此前已证，不计新增覆盖。

- **R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves**（已证明）：[完整证明](results/R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md)。任意原 K、p≡1 mod 3 的真宽六靶，在指定局部条件下双方三同源 Selmer 维数由一个实际类群三秩及 b mod 9 确定。原二标域给出首侧非零线。维数 (1,0) 时秩一等价于在原三次域迹零平面表示 2s/b，且秩一时两曲线的三主 Sha 消失。

- **R2119-a-fricke-trace-at-108-for-both-signs-of-the-original-prime-discriminant**（已证明）：[完整证明](results/R2119-a-fricke-trace-at-108-for-both-signs-of-the-original-prime-discriminant.md)。B 为 y²=x³+4。所有 p>37、p≡2 mod 3 都有 B^(p*) 解析秩恰一。实际旋转域 M 的 [zb]=2 因而有 X≪εp^{15/8+ε}log(2p(1+h(J)))，大整点全排，含二标域 M 的两个附加角。

- **R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module**（已证明）：[完整证明](results/R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module.md)。实际 K=M，q≥5 无正奇阶 1728 接触。任意已达 m=pʰ 都有 m²≤128∏(q+1)，积只遍历 3∤v_qJ 的 q≥5，各用一次。各原深度积 P 同时满足 P^{2/3}≤128∏(q+1)，同三次伴侣可取 P²。含任意分母。

- **R2119-a-relation-among-the-cassels-tate-pairings-of-three-actual-mordell-curves-at-the-same-eisenstein-level**（已证明）：[完整证明](results/R2119-a-relation-among-the-cassels-tate-pairings-of-three-actual-mordell-curves-at-the-same-eisenstein-level.md)。原 K=k₂=M、9∣p+1 的整点：三条二扭共用两个 Selmer 空间，两侧 Cassels–Tate 配对各为 j 的仿射函数；两维均偶时 Pfaffian 积被 t³−t 整除。未扭两条由下层一次下降控制，原两侧总维一即同时秩一。另给任意分母的局部判据。

- **R2119-a-common-opposite-contact-and-the-binary-class-group-of-the-original-eisenstein-cubic-target**（已证明）：[完整证明](results/R2119-a-common-opposite-contact-and-the-binary-class-group-of-the-original-eisenstein-cubic-target.md)。原 K=k₂=M：任意分母排 x=Jb 在 19 的 [2] 和 43 的 [9] 两个局部槽。大整点三支撑必有共同真素；R=R_{Jb}<cp^δ 则 2+2a≤dim Sel₂(A_x)≤1+dim Cl(Q∛x)[2]。R=1 的任意分母只余 4、12 两类，且分母高度占比趋于一。

- **R2119-the-original-binary-standard-representation-and-a-degree-eight-zero-at-each-principal-cusp-type**（已证明）：[完整证明](results/R2119-the-original-binary-standard-representation-and-a-degree-eight-zero-at-each-principal-cusp-type.md)。真极与实际 S₃ 二标：每个剩余阶＞4 的主系列提升还有原二标标准表示的投影，η(2)≠±1 时仍在层 9p^{2a}。两符号域为不同虚二次域且 J 非立方，得八维中心零值；二标域 M 时两种三次方向各有零值。

## 当前缺口和工作文件

把不同实际三次曲线的第二次下降放进同一个普通类群及局部三次剩余矩阵。

类数 2、3、4 已排除；类数一和至少五未全清。非挠投影及中心乘积零仍需在实际激活的同一系统上给出足够的消失或非零定理。极点同余尚不能排除全部分母。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)，证明路径如上。
