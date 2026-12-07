# 双弦曲面的算术 Brauer 类与秩十八的 Kummer 格

## 原点与结论

沿用 [双弦母稿](./2026-12-07-two-sides-of-one-horizontal-chord-on-the-original-curve.md) 在提交 `50a40e8352028a4a5272949ed132a00873396927` 的全部原假设。特别地，\(p>37\)，\(C/\mathbf Q\) 是原非 CM 曲线，\(A/\mathbf Q\) 是母稿指定的 \(j=0\) 比较曲线。两曲线的 \(p\) 阶表示绝对不可约且同构。设 \(h_*\) 为 \(C[p^s]\) 与 \(A[p^s]\) 在 \(G_{\mathbf Q}\) 下同构的最大深度，\(h_*\geq1\)。这一数有限。若有任意深的同构，有限层同构组成的有限分支树有一无穷分支，从而给出 \(T_pC\simeq T_pA\)，与 Faltings 同源定理及一条曲线有 CM、另一条没有 CM 矛盾。

记 \(X\) 为母稿的光滑射影亏格三超椭圆曲线，其仿射式为
\[
 y^2=S l(l^3+t)(l^3+1/t).
\]
\(t,S\) 取母稿的非退化值，\(\iota\) 是超椭圆对合，\(W=\infty\in X(\mathbf Q)\) 是七次模型的 Weierstrass 点。令 \(Z\) 为 \((X\times A)/\langle\iota\times[-1]\rangle\) 的光滑射影模型。对任意 \(\mathbf Q\)-簇 \(V\) 写 \(\operatorname{Br}_1(V)=\ker(\operatorname{Br}(V)\to\operatorname{Br}(\bar V))\)。对每一个 \(n\geq1\)，自然映射满足
\[
 \frac{\operatorname{Br}(Z)[p^n]}
 {\operatorname{Br}_1(Z)[p^n]}
 \ \xrightarrow{\ \sim\ }\
 \operatorname{Br}(\bar Z)[p^n]^{G_{\mathbf Q}}
 \ \simeq\
 (\mathbf Z/p^{\min(n,h_*)}\mathbf Z)^2 .                    \tag{1}
\]
两项都有在 \(\mathbf Q\) 上定义、由两个具体 Kummer 曲面拉回的代表。(1) 保留代表本身的 \(p^n\) 阶界。母稿将右端识别为几何函数域上相应等平凡椭圆曲线的 \(\Sha[p^n]^{G_{\mathbf Q}}\)。这里的算术提升是 \(Z/\mathbf Q\) 的无分歧 Brauer 类。由它推出 \(\mathbf Q(l)\) 各闭点处可解的算术 \(\Sha\) 类尚需另证局部可解。

## 奇数阶的几何识别

令 \(B=X\times A\)，\(\sigma=\iota\times[-1]\)。在对合不动点吹起，取商可给 \(Z\) 的光滑模型。不动点是两个因子不动点的乘积，在特征零几何上均为既约光滑点。对角对合在每个点的两条切向上均为 \(-1\)。吹起不改变光滑射影曲面的 Brauer 群。二次函数域扩张的限制与核限制保存无分歧 Brauer 类，由剩余映射与核限制的相容性可见。两个复合分别为 2 和 \(1+\sigma^*\)。因而对奇数 \(m\)，有 \(G_{\mathbf Q}\)-等变同构
\[
 \operatorname{Br}(\bar Z)[m]\ \simeq\ \operatorname{Br}(\bar B)[m]^{\sigma}.       \tag{2}
\]
也可直接在 étale 余维一剩余的核上取限制和核限制，故选取不同的光滑射影模型给出同一个同构。

写 \(J_X=\operatorname{Jac}(X)\)。两因子的 Künneth 分解给出 \(H^2(\bar B,\mu_m)\) 的两个因子分量和一个交叉分量。单因子的次数二部分由 \(W\times A\) 和 \(X\times 0\) 的类给出。交叉分量由 Albanese 映射 \(P\mapsto[P-W]\) 与 Weil 配对识别为 \(\operatorname{Hom}(J_X[m],A[m])\)。交叉代数类的整格是 \(\operatorname{Hom}(\overline{J_X},\bar A)\)。这是把两因子上的限制均平凡的线丛送到相应的 Picard 态射所得。母稿的 \(J_X\sim C\times C^{(-3)}\times E_0\) 的三个因子均非 CM，第三个因子的 \(j\) 在同一原极点不整，故此 Hom 为零。由 Kummer 列得到整个 \(\operatorname{Br}(\bar B)[m]\) 等于该交叉分量。\(\iota\) 在 \(J_X\) 上为 \(-1\)，而 \([-1]\) 在 \(A\) 上为 \(-1\)，故 \(\sigma^*=1\) 于此。由 (2) 得
\[
 \operatorname{Br}(\bar Z)[m]\simeq\operatorname{Hom}(J_X[m],A[m]).
                                                               \tag{3}
\]

## 两个定义在有理数上的拉回

取母稿的两张 \(\mathbf Q\)-态射 \(f_1:X\to C_1=C,\ f_2:X\to C_2=C^{(-3)}\)。平移使 \(f_i(W)=0\) 后，\(f_i=\phi_i\circ(P\mapsto[P-W])\)，其中 \(\phi_i=(f_i)_*:J_X\to C_i\)。于是 \(f_i(\iota P)=-f_i(P)\) 在曲线上恒等成立。平移后 \(\phi_i\) 不变。两张积映射 \(f_i\times 1_A\) 给出定义在 \(\mathbf Q\) 上的支配有理映射
\[
 Z\dashrightarrow Y_i=\operatorname{Kum}(C_i\times A).
\]
它们在光滑射影曲面的无分歧 Brauer 群上有良定义的拉回。

令 \(m=p^n\)。Skorobogatov–Zarhin 的定理 2.4 断言 Kummer 曲面与原阿贝尔曲面的 \(\operatorname{Br}[m]/\operatorname{Br}_1[m]\) 在奇数 \(m\) 下同构。命题 3.3 将椭圆曲线积上的此商计算成 \(\operatorname{Hom}_{G_{\mathbf Q}}(C_i[m],A[m])\) 模去几何同态模 \(m\) 的不变量。此处几何同态为零。因此每个 \(u_i\in\operatorname{Hom}_{G_{\mathbf Q}}(C_i[m],A[m])\) 都有 \(b_i\in\operatorname{Br}(Y_i)[m]\) 作为代表。在 (3) 中，拉回 \(b_i\) 的几何类是 \(u_i\circ\phi_i\)。这一等式来自前述交叉 Künneth 分量上的函子性，在两个槽使用同一个 \(A[m]\) 和同一 Weil 配对。[原论文，定理 2.4 与命题 3.3](https://arxiv.org/pdf/0911.2261)

母稿已证明
\[
 (\phi_1,\phi_2,\phi_3):J_X\longrightarrow C_1\times C_2\times E_0
\]
及其对偶的复合在积上为 \(\operatorname{diag}([2],[6],[3])\)。因 \(p>37\)，这给出各 \(p^n\)-扭点的 \(G_{\mathbf Q}\)-同构。\(E_0\) 有有理 2-线且非 CM，母稿已由 Lemos 的定理得其模 \(p\) 像是 \(\mathrm{GL}_2(\mathbf F_p)\)，故到 \(A[p]\) 的等变同态为零。任一非零模 \(p^n\) 同态除去矩阵项最大的公 \(p\) 因子会给出非零模 \(p\) 同态，故第三槽在每个深度都为零。由此 (3) 的每个有理不变量恰是 \(u_1\phi_1+u_2\phi_2\)，两个拉回同时给出满射；核按定义正是 \(\operatorname{Br}_1(Z)[m]\)。

在第一槽，矩阵有一项模 \(p\) 非零的等变映射在模 \(p\) 是同构，因源靶不可约，继而在相应深度是同构。借任一同构，等变自同态只有标量。这可由 Schur 引理模 \(p\) 的情形逐层减标量再除 \(p\) 得到。因此第一槽为 \(\mathbf Z/p^{\min(n,h_*)}\mathbf Z\)。第二槽先扭 \(-3\)，再用 \(A^{(-3)}\to A\) 的有理 3-同源，给出相同循环群。该同源由 CM 的 \(\sqrt{-3}\) 在扭后下降，且对 \(p\) 为单位。两个槽独立，得 (1)。

## 两个混合 Kummer 曲面的固定格

这里 \(Y_i\) 的两个椭圆因子在 \(\overline{\mathbf Q}\) 上不等源。故
\(\operatorname{NS}(\overline{C_i\times A})=U\)，由两因子类给出；\(U\) 表示双曲平面。\(H^2\) 的整格为 \(U^{\oplus3}\)，两因子的正交补是 \(U^{\oplus2}\)，也可从两组一维整上同调的辛基直接计算。Kummer 构造将超越格的交叉型乘 2，故
\[
 T(Y_i)=U(2)\oplus U(2),\qquad
 \mathrm{rank}\operatorname{NS}(\bar Y_i)=18,\qquad
 |\mathrm{disc}\operatorname{NS}(\bar Y_i)|=16.                 \tag{4}
\]
最后一式由 K3 格的幺模性及超越格的本原性得到。整 Picard 格的同构类也固定。因 (4) 的超越格固定，Picard 格的符号与判别形式皆固定。Morrison 的推论 2.10(ii) 说明秩 18 时这两者唯一确定整格。[Morrison，推论 2.10 与定理 4.2](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf)

\(Z\) 本身是以亏格三曲线和椭圆曲线构造的商。(4) 指的是为 (1) 提供算术类的两张 K3 曲面。任一 \(Y_i\) 在第 \(p\) 个素数的算术超越 Brauer 类已精确检测相应的 \(p\) 阶同余。

## 一致有界定理的实际范围

* Cadoret–Charles 定理 1.2.1 固定一条光滑适当族的底曲线及素数 \(\ell\)，统一控制有界次数点上的 \(\ell\)-幂挠几何 Brauer 不变量。在这里可真正统一原曲线与 CM 扭：分裂 \(C_i[2]\) 至多取六次扩域，选根差的平方根至多再取二次，使 \(C_i\) 成为某条 Legendre 曲线；再取至多六次扩域使 \(A\) 成为 \(y^2=x^3+1\)。于是域次数至多 \(72\)，两者之积的 Kummer 曲面属于同一个固定的一参数光滑族（相对吹起二挠并取商）。因 K3 的 Tate 定理在数域成立，得到每固定 \(\ell\) 的统一 \(\ell\)-深度界。定理容许该界随 \(\ell\) 变化。[Cadoret–Charles，定理 1.2.1](https://arxiv.org/abs/1801.07322)
* Bragg–Brakkee–Várilly-Alvarado 定理 1.9 写明确切的固定 \(\ell\) 版本，定理 1.10 还要求一个秩 19 的原始格嵌入。文中猜想 1.6 的全素数、固定格结论若对 (4) 的 Picard 格成立，则 (1) 的任一单槽即可给出 \(p^{h_*}\) 的上界。[Bragg–Brakkee–Várilly-Alvarado，§1.4](https://arxiv.org/pdf/2510.11477#page=5)
* Várilly-Alvarado–Viray 对有理 \(E\times(E/D)\) 的显式界需要 \(E\) 在 \(\mathbf Q\) 上有相应的循环同源。这里 \(C_i\) 与 \(A\) 几何不等源。改用 \(C\times C^{(-3)}\) 虽得到几何等源的两因子，\(\operatorname{Hom}_{\mathbf Q}(C,C^{(-3)})=0\)，因非 CM 曲线的几何同态格 \(\mathbf Z\) 上此时有非平二号。进到 \(\mathbf Q(\sqrt{-3})\) 使两因子同构后，相关的全素数断言正是原论文 (EC) 所列的阿贝尔扭点域一致性问题。勘误要求在固定高层区分可提升的阿贝尔像。[原论文及勘误](https://arxiv.org/abs/1606.09240)
* 单有 \(j(A)=0\) 不能使 \(Y_i\) 成为 CM 型 K3。其超越有理 Hodge 结构是 \(H^1(C_i)\otimes H^1(A)\)，非 CM 因子的 Hodge 群导出群 \(\mathrm{SL}_2\) 仍非平凡地作用，CM 因子的交换 Hodge 群不能消去它。故 principal CM K3 的界与双 CM 因子的界没有覆盖 (4)。Skorobogatov–Petrov 的乘积定理给每对固定簇的有限指数；以不同的 \(C_i\) 代入时，指数也可变化。[Monnet，定义 2.7](https://arxiv.org/pdf/2502.08723#page=8)；[Skorobogatov–Petrov，原文](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/boundedness-of-the-pprimary-torsion-of-the-brauer-group-of-products-of-varieties/3FDB121F6867A88319D9E77EF88FF90E)

(1) 的算术提升与 (4) 的固定格均为无条件。对所有原 \(C,A,p\) 的首层排除仍需一个对变化素数有效的输入。