# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：d5849a7be9974f10fcc46085518e7f1711f95ae7

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 负十一环类域。令 $T=\Sha(C/\mathbf Q)[p^\infty]$，$n=\dim T[p]=2k$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$；若 $n=0$ 则该处已过。否则 [R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 给 $n+1$ 素末端域，原通常有限等价于正号可实现局部缺陷至少 $n-1$ 维。负号已满 $n$ 维，不能互换。
- [R1667](results/R1667-the-exact-common-mixed-order-in-the-initial-lattice.md) 有 $2b_i=2\rho_i+\ell_{\mathcal O}\Sha(H_i/F)[p^\infty]$。[R1668](results/R1668-one-nonzero-product-stabilizes-all-depths.md) 以任意一层任意一个非零导数固定共同阶 $c<\infty$，且 $c=0\Leftrightarrow\rho_i=0$。原一次标量满足 $v_p\gamma_p=c+\sum a_i$，其中 $a_i$ 是 $T$ 的成对长度含无穷项。待证无穷多处 $\gamma_p\ne0$ 或直接排除原无穷项。
- [R1674](results/R1674-prescribed-selmer-lines-and-exact-cyclic-character-support.md) 对任何有限 $c$ 可指定所有正号行和旧 Selmer 线，次数 $p^{b+c}$ 里至多缺 $c$ 个点群本原层，原消失核与范数指数乘积至多 $p^c$。[反射配对](notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md) 不需导数非零：一维切换时全 Selmer 对偶是去范数的整群环，缺层全是可除群。辅助可除群和原 $T$ 必须区别。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md)–[R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md)。可对任意有限组充分大研究素数同时选择两导子，使各混合阶的初层交替障碍非退化。次数 $p$ 时，辅助有限主部 $C$ 是原 $\Sha[p]$，相对像 $V$ 之余维恰为原主部余秩。待证无穷多个 $p$ 有 $V=C$。次数 $p^j$ 时，原有限部分长度逐一增加 $j$。[实际旋转](notes/2026-12-10-one-rotation-on-a-free-field-selmer-module-recovers-every-original-smith-index-and-the-first-pairing.md) 在自由的 $p^{j+1}$ 层只有两个零 Smith 元是等价检验（每个 $p$ 允许任取 $j$）。R1637–38 是另一方向，负十一混合三阶给实际类；待证其在原有限商上的配对。R1634 的固定强整除列则须证 lcm 超多项式增长。

- [R1627](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md)。R1625–26 的秩一商与原有理约化非零时，原主部有限等价于辅助有限主部中次数 $p$ 域相对群的像指数至多 $p$。待证此界在无穷多 $p$ 达到。素因子计数已改用已发表的界；同一 $p$ 有幂次多个联合无交的辅助域。R1630 所有小判别式 Cartan 迹都非挠；负 1511、311 扭曲秩至少三，整行强制零。改用解析秩一的负 71、239 两行。

- [统一的固定水平坐标](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md)。在判别式十的同一曲线上取原椭圆对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$，两首项非零。R1605–1608 已去两型同余限制。所有充分大的 $p$，$H_{1+p-\chi_{-3}(p)}$ 在原位置为单位充分给通常主部零；这等价于首个原 Hermite 比赋值一或真实点局部指数一。要证明这种单位在无穷多个 $p$ 发生；它比主目标强。
- [固定七次根坐标](notes/2026-12-10-the-seventh-root-period-the-exact-universal-denominator-and-all-its-leading-blocks-at-every-large-prime.md)。$X=(G/H_7)^{1/7},F=X^6,A=Z/X$。$p=6m+\chi$，整块分母已定。待证无穷多处 $[F^{m-1}]\log A$（分裂）或 $[F^{m-1}]A^{-2}$（惯性）模 $p$ 非零。原曲线与原微分固定。
- R1597–98、R1604、R1609。原主部有限等价于某层原 Tate 类群第三指数小于层数，亦等价于某个 $L,p-\chi\mid n$ 的两行导数比赋值小于 $2(1+v_p n)$。普通处原高度秩给斜率一的增长对数，已保证一对；待排除额外的一次或更高次增长对。
- R1603、R1606–07。普通原一导等价检验包括原固定权二 Serre–Tate 微分的对数矩、反向单射线的对数和加无穷尾、固定有理 theta 芽的中环常数。有限对数项的超越性及非平角的非零不控制完整抵消。其他未付原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

- [原第二层迹零格](results/R1617-the-wild-trace-zero-lattice-at-conductor-squared.md)。惯性 $p$ 取导子 $p^2$ 实际原对数在首驯角的投影 $A$。单位判据等价于 $v_L(A)=p+2$，也等价于野共轭生成整条迹零格。R1615 给深层有号 CM 迹的精确全局分母；要控制原行。R1611 给代数首圈多项式模 $p^2$ 的两型检验。R1612–13 私有双极不能直接给原点非零。
- R1614 的原 theta 逐项 Taylor 商有非零子式和本素整除，缺同一子式全外素分母。R1616 的几何周期商有共同高度界，缺同一个非零子式足够强的坏素整除。

- [R1621](results/R1621-all-prime-powers-and-the-alternating-heegner-scalar.md)。全素数幂实际 Heegner 导数在有理秩二群上的坐标理想为单一交替标量 $(c_p)$，非零即给原通常有限。[三轨道交叉约化](notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md) 在有限域同时读取任意有限模数的全部理想。待证无穷多个 $c_p\ne0$；R1622 给非分裂 Cartan 上的有理 CM 除子检验。R1618 的 Cayley 固定除数给独立的通常有限素数计数等式。

## 新增数学结论

### R1670：A prescribed class as the whole kernel over a minimum-degree field

三次原始的维四无限情形下，每个原始向量在一个二面体环类域中给出确切限制核与互补范数。[完整证明](results/R1670-a-prescribed-class-as-the-whole-kernel-at-minimum-degree.md)。

### R1671：Full Kummer independence of the ordinary wild orbit

普通循环原像归一后真野轨给出全部Kummer坐标和当地迹零对数格。[完整证明](results/R1671-full-kummer-independence-of-the-ordinary-wild-orbit.md)。

### R1672：Prime auxiliary moduli for the full Robert derivative

几乎每个单辅助素数同时对一组增长的研究素数给出满射线坐标。[完整证明](results/R1672-prime-auxiliary-moduli-for-the-robert-derivative.md)。

### R1673：The ring class norm of the Robert class

满标记换位回到秩零参考，给出真正环类范数的非零性。[完整证明](results/R1673-the-ring-class-norm-of-the-robert-class.md)。

### R1673补证：The quadratic ring class trace of the original Robert value

在满标记处理分母，浅三次特征消去第二支。[完整证明](results/R1673-the-ring-class-norm-of-the-robert-class.md)。

### R1664补证：The residue fields of all native logarithmic digits

坏切向时每一个深层一阶对数的残域次数至少线性增长。[完整证明](results/R1664-a-uniformizer-from-the-ordinary-cyclic-primitive.md)。

### R1674：Prescribed Selmer lines and exact cyclic character support

在任意剩余维数以任意精度指定所有正号行；真实循环域缺层数、限制核与范数指数均受同一公共阶控制。[完整证明](results/R1674-prescribed-selmer-lines-and-exact-cyclic-character-support.md)。

### R1675：A free cyclic Selmer lattice and its entire divisible defect

一维切换时，反射交替配对给纯自由整塔，缺失的点群特征层恰为通常主部的全部可除层。[完整证明](results/R1675-a-free-cyclic-selmer-lattice-and-its-entire-divisible-defect.md)。

### R1676：The exact local norm over a two-prime Heegner field

旧双锚条件下，浅位的轨长完整决定新层全局范数和限制核，原域以上的通常核恒为一维。[完整证明](results/R1676-the-exact-local-norm-over-a-two-prime-heegner-field.md)。

### R1673补证：Simultaneous study primes in the quadratic ring class trace

一个辅助素数同时保留增长范围内的原Robert坐标和二次环类迹。[完整证明](results/R1673-the-ring-class-norm-of-the-robert-class.md)。

### R1677：The two reduced groups over a prescribed rational line

无需任何导数非零即可指定全部局部行。正号有限商的每个原指数增大扩域深度，负号因子个数与正号之差恰为原可除余秩。[完整证明](results/R1677-the-two-reduced-groups-over-a-prescribed-rational-line.md)。

### R1678：Both reflection parts in a two-prime tower and the integral cubic slope

双锚假设下求出两符号通常群，两个真实混合导数在原严格平面按斜率插值。[完整证明](results/R1678-both-reflection-parts-in-a-two-prime-tower.md)。

### R1679：Cyclic action in the two-prime and three-prime Heegner fields

两素与三素域有同阶有限群，旋转在整个通常主部上的作用区分二者。[完整证明](results/R1679-cyclic-action-in-two-and-three-prime-heegner-fields.md)。
