# R2112应用：双弦曲面的算术Brauer类、完整局部评价与水平Sha

**状态：已证明。** 算术Brauer精确群、局部评价和两种Selmer定位使用原实际标记；最后的水平Sha定理对所写全部非退化参数和每个素数 $\ell>37$ 成立，不预设异常表示。这里的全族指这一明确的等平凡椭圆曲线族，不是全部椭圆曲线的Serre一致性。

## 原点与结论

沿用[已证双弦正文](R2112-two-sides-of-one-horizontal-chord.md)的原假设与记号。取互素不同正整数 $u,v$，$(uv,6)=1$，置 $S=u^2-v^2$、$D=u^2+v^2$、$t=(u+v)/(u-v)$。原曲线为 $C:y^2=x^3-3S^2x+2DS^2$，且 $d(l)=2D+S(l^3+l^{-3})$。特别地，$p>37$，$C/\mathbf Q$ 是原非 CM 曲线，$A/\mathbf Q$ 是母稿指定的 $j=0$ 比较曲线。两曲线的 $p$ 阶表示绝对不可约且同构。设 $h_*$ 为 $C[p^s]$ 与 $A[p^s]$ 在 $G_{\mathbf Q}$ 下同构的最大深度，$h_*\geq1$。这一数有限。若有任意深的同构，有限层同构组成的有限分支树有一无穷分支，从而给出 $T_pC\simeq T_pA$，与 Faltings 同源定理及一条曲线有 CM、另一条没有 CM 矛盾。

记 $X$ 为母稿的光滑射影亏格三超椭圆曲线，其仿射式为
$
 y^2=S l(l^3+t)(l^3+1/t).
$
$t,S$ 取母稿的非退化值，$\iota$ 是超椭圆对合，$W=\infty\in X(\mathbf Q)$ 是七次模型的 Weierstrass 点。令 $Z$ 为 $(X\times A)/\langle\iota\times[-1]\rangle$ 的光滑射影模型。对任意 $\mathbf Q$-簇 $V$ 写 $\operatorname{Br}_1(V)=\ker(\operatorname{Br}(V)\to\operatorname{Br}(\bar V))$。对每一个 $n\geq1$，自然映射满足
$
 \frac{\operatorname{Br}(Z)[p^n]}
 {\operatorname{Br}_1(Z)[p^n]}
 \ \xrightarrow{\ \sim\ }\
 \operatorname{Br}(\bar Z)[p^n]^{G_{\mathbf Q}}
 \ \simeq\
 (\mathbf Z/p^{\min(n,h_*)}\mathbf Z)^2 .                    \tag{1}
$
两项都有在 $\mathbf Q$ 上定义、由两个具体 Kummer 曲面拉回的代表。(1) 保留代表本身的 $p^n$ 阶界。母稿将右端识别为几何函数域上相应等平凡椭圆曲线的 $\Sha[p^n]^{G_{\mathbf Q}}$。这里的算术提升是 $Z/\mathbf Q$ 的无分歧 Brauer 类。由它推出 $\mathbf Q(l)$ 各闭点处可解的算术 $\Sha$ 类尚需另证局部可解。

## 奇数阶的几何识别

令 $B=X\times A$，$\sigma=\iota\times[-1]$。在对合不动点吹起，取商可给 $Z$ 的光滑模型。不动点是两个因子不动点的乘积，在特征零几何上均为既约光滑点。对角对合在每个点的两条切向上均为 $-1$。吹起不改变光滑射影曲面的 Brauer 群。二次函数域扩张的限制与核限制保存无分歧 Brauer 类，由剩余映射与核限制的相容性可见。两个复合分别为 2 和 $1+\sigma^*$。因而对奇数 $m$，有 $G_{\mathbf Q}$-等变同构
$
 \operatorname{Br}(\bar Z)[m]\ \simeq\ \operatorname{Br}(\bar B)[m]^{\sigma}.       \tag{2}
$
也可直接在 étale 余维一剩余的核上取限制和核限制，故选取不同的光滑射影模型给出同一个同构。

写 $J_X=\operatorname{Jac}(X)$。两因子的 Künneth 分解给出 $H^2(\bar B,\mu_m)$ 的两个因子分量和一个交叉分量。单因子的次数二部分由 $W\times A$ 和 $X\times 0$ 的类给出。交叉分量由 Albanese 映射 $P\mapsto[P-W]$ 与 Weil 配对识别为 $\operatorname{Hom}(J_X[m],A[m])$。交叉代数类的整格是 $\operatorname{Hom}(\overline{J_X},\bar A)$。这是把两因子上的限制均平凡的线丛送到相应的 Picard 态射所得。母稿的 $J_X\sim C\times C^{(-3)}\times E_0$ 的三个因子均非 CM，第三个因子的 $j$ 在同一原极点不整，故此 Hom 为零。由 Kummer 列得到整个 $\operatorname{Br}(\bar B)[m]$ 等于该交叉分量。$\iota$ 在 $J_X$ 上为 $-1$，而 $[-1]$ 在 $A$ 上为 $-1$，故 $\sigma^*=1$ 于此。由 (2) 得
$
 \operatorname{Br}(\bar Z)[m]\simeq\operatorname{Hom}(J_X[m],A[m]).
                                                               \tag{3}
$

## 两个定义在有理数上的拉回

取母稿的两张 $\mathbf Q$-态射 $f_1:X\to C_1=C,\ f_2:X\to C_2=C^{(-3)}$。平移使 $f_i(W)=0$ 后，$f_i=\phi_i\circ(P\mapsto[P-W])$，其中 $\phi_i=(f_i)_*:J_X\to C_i$。于是 $f_i(\iota P)=-f_i(P)$ 在曲线上恒等成立。平移后 $\phi_i$ 不变。两张积映射 $f_i\times 1_A$ 给出定义在 $\mathbf Q$ 上的支配有理映射
$
 Z\dashrightarrow Y_i=\operatorname{Kum}(C_i\times A).
$
它们在光滑射影曲面的无分歧 Brauer 群上有良定义的拉回。

令 $m=p^n$。Skorobogatov–Zarhin 的定理 2.4 断言 Kummer 曲面与原阿贝尔曲面的 $\operatorname{Br}[m]/\operatorname{Br}_1[m]$ 在奇数 $m$ 下同构。命题 3.3 将椭圆曲线积上的此商计算成 $\operatorname{Hom}_{G_{\mathbf Q}}(C_i[m],A[m])$ 模去几何同态模 $m$ 的不变量。此处几何同态为零。因此每个 $u_i\in\operatorname{Hom}_{G_{\mathbf Q}}(C_i[m],A[m])$ 都有 $b_i\in\operatorname{Br}(Y_i)[m]$ 作为代表。在 (3) 中，拉回 $b_i$ 的几何类是 $u_i\circ\phi_i$。这一等式来自前述交叉 Künneth 分量上的函子性，在两个槽使用同一个 $A[m]$ 和同一 Weil 配对。[原论文，定理 2.4 与命题 3.3](https://arxiv.org/pdf/0911.2261)

母稿已证明
$
 (\phi_1,\phi_2,\phi_3):J_X\longrightarrow C_1\times C_2\times E_0
$
及其对偶的复合在积上为 $\operatorname{diag}([2],[6],[3])$。因 $p>37$，这给出各 $p^n$-扭点的 $G_{\mathbf Q}$-同构。$E_0$ 有有理 2-线且非 CM，母稿已由 Lemos 的定理得其模 $p$ 像是 $\mathrm{GL}_2(\mathbf F_p)$，故到 $A[p]$ 的等变同态为零。任一非零模 $p^n$ 同态除去矩阵项最大的公 $p$ 因子会给出非零模 $p$ 同态，故第三槽在每个深度都为零。由此 (3) 的每个有理不变量恰是 $u_1\phi_1+u_2\phi_2$，两个拉回同时给出满射；核按定义正是 $\operatorname{Br}_1(Z)[m]$。

在第一槽，矩阵有一项模 $p$ 非零的等变映射在模 $p$ 是同构，因源靶不可约，继而在相应深度是同构。借任一同构，等变自同态只有标量。这可由 Schur 引理模 $p$ 的情形逐层减标量再除 $p$ 得到。因此第一槽为 $\mathbf Z/p^{\min(n,h_*)}\mathbf Z$。第二槽先扭 $-3$，再用 $A^{(-3)}\to A$ 的有理 3-同源，给出相同循环群。该同源由 CM 的 $\sqrt{-3}$ 在扭后下降，且对 $p$ 为单位。两个槽独立，得 (1)。

## 两个混合 Kummer 曲面的固定格

这里 $Y_i$ 的两个椭圆因子在 $\overline{\mathbf Q}$ 上不等源。故
$\operatorname{NS}(\overline{C_i\times A})=U$，由两因子类给出；$U$ 表示双曲平面。$H^2$ 的整格为 $U^{\oplus3}$，两因子的正交补是 $U^{\oplus2}$，也可从两组一维整上同调的辛基直接计算。Morrison命题4.3给出Kummer构造将超越格的交叉型乘 2，故
$
 T(Y_i)=U(2)\oplus U(2),\qquad
 \mathrm{rank}\operatorname{NS}(\bar Y_i)=18,\qquad
 |\mathrm{disc}\operatorname{NS}(\bar Y_i)|=16.                 \tag{4}
$
最后一式由 K3 格的幺模性及超越格的本原性得到。整 Picard 格的同构类也固定。因 (4) 的超越格固定，Picard 格的符号与判别形式皆固定。Morrison 的推论 2.10(ii) 说明秩 18 时这两者唯一确定整格。[Morrison，推论 2.10(ii)、定理 4.2与命题 4.3](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf)

$Z$ 本身是以亏格三曲线和椭圆曲线构造的商。(4) 指的是为 (1) 提供算术类的两张 K3 曲面。任一 $Y_i$ 在第 $p$ 个素数的算术超越 Brauer 类已精确检测相应的 $p$ 阶同余。

## 一致有界定理的实际范围

* Cadoret–Charles 定理 1.2.1 固定一条光滑适当族的底曲线及素数 $\ell$，统一控制有界次数点上的 $\ell$-幂挠几何 Brauer 不变量。在这里可真正统一原曲线与 CM 扭：分裂 $C_i[2]$ 至多取六次扩域，选根差的平方根至多再取二次，使 $C_i$ 成为某条 Legendre 曲线；再取至多六次扩域使 $A$ 成为 $y^2=x^3+1$。于是域次数至多 $72$，两者之积的 Kummer 曲面属于同一个固定的一参数光滑族（相对吹起二挠并取商）。因 K3 的 Tate 定理在数域成立，得到每固定 $\ell$ 的统一 $\ell$-深度界。定理容许该界随 $\ell$ 变化。[Cadoret–Charles，定理 1.2.1](https://arxiv.org/abs/1801.07322)
* Bragg–Brakkee–Várilly-Alvarado 定理 1.9 写明确切的固定 $\ell$ 版本，定理 1.10 还要求一个秩 19 的原始格嵌入。文中猜想 1.6 的全素数、固定格结论若对 (4) 的 Picard 格成立，则 (1) 的任一单槽即可给出 $p^{h_*}$ 的上界。[Bragg–Brakkee–Várilly-Alvarado，§1.4](https://arxiv.org/pdf/2510.11477#page=5)
* Várilly-Alvarado–Viray 对有理 $E\times(E/D)$ 的显式界需要 $E$ 在 $\mathbf Q$ 上有相应的循环同源。这里 $C_i$ 与 $A$ 几何不等源。改用 $C\times C^{(-3)}$ 虽得到几何等源的两因子，$\operatorname{Hom}_{\mathbf Q}(C,C^{(-3)})=0$，因非 CM 曲线的几何同态格 $\mathbf Z$ 上此时有非平二号。进到 $\mathbf Q(\sqrt{-3})$ 使两因子同构后，相关的全素数断言正是原论文 (EC) 所列的阿贝尔扭点域一致性问题。勘误要求在固定高层区分可提升的阿贝尔像。[原论文及勘误](https://arxiv.org/abs/1606.09240)
* 单有 $j(A)=0$ 不能使 $Y_i$ 成为 CM 型 K3。其超越有理 Hodge 结构是 $H^1(C_i)\otimes H^1(A)$，非 CM 因子的 Hodge 群导出群 $\mathrm{SL}_2$ 仍非平凡地作用，CM 因子的交换 Hodge 群不能消去它。故 principal CM K3 的界与双 CM 因子的界没有覆盖 (4)。Skorobogatov（附Petrov附录） 的乘积定理给每对固定簇的有限指数；以不同的 $C_i$ 代入时，指数也可变化。[Monnet，定义 2.7](https://arxiv.org/pdf/2502.08723#page=8)；[Skorobogatov（附Petrov附录），原文](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/boundedness-of-the-pprimary-torsion-of-the-brauer-group-of-products-of-varieties/3FDB121F6867A88319D9E77EF88FF90E)

(1) 的算术提升与 (4) 的固定格均为无条件。对所有原 $C,A,p$ 的首层排除仍需一个对变化素数有效的输入。

## 两个算术代表在每个有理分母素处的完整评价

这一节固定双弦正文实际给出的深度 $P=p^h$、同构 $f:C[P]\to A[P]$ 以及原极点 $q\mid uv$。只在这个深度使用原 Tate 参数的 $P$ 次幂及 $P\mid v_q(uv)$。取 $f_1=f,\ f_2=\widehat\phi\circ f^{(-3)}$，其中 $\widehat\phi:A^{(-3)}\to A$ 是双弦正文的有理三同源。对每个 $C_i\times A$ 的两个投影拉回两个乘 $P$ 扭子，用 $f_i$ 和 $A[P]$ 的 Weil 配对作杯积。此类在共同取负下不变，在任一零截面上为零。在吹起后用二次下行的核限制乘 $2^{-1}\bmod P$，得到 $Y_i$ 上的算术代表；拉回 $Z$ 记作 $\beta_i$。这里固定了算术代表，不给它们再加任意代数类。

在 $d=2D+(l^3+l^{-3})S\ne0$ 的开部，$Z$ 的 $k$-点由 $l\in k^\times$ 和 $Q\in A^{(d)}(k)$ 给出，$k$ 是特征零局部域。令
$
 a_1=f^{(d)}\delta(T),\qquad
 a_2=\widehat\phi^{(d)}f^{(-3d)}\delta(H)
 \quad\in H^1(k,A^{(d)}[P]).
$
$T$ 对应 $T_0$，$H$ 对应 $T_1-T_2$；若为选 $\infty$ 作基点而减去二挠平移，其 Kummer 类为零。上述两个代表在同一点的评价为
$
 \big(\operatorname{inv}_k(a_1\cup_e\delta Q),
       \operatorname{inv}_k(a_2\cup_e\delta Q)\big).             \tag{5}
$
在 $k(\sqrt d)$ 上扭子即原乘法扭子，拉回和 Weil 配对均相容；限制后用二次核限制，因 $P$ 为奇数恢复原值。这也证明同时扭不会引入依 $d$ 变化的常数。该乘积 Kummer 评价公式亦见 Tawfik–Newton，第 2 节式 (7)–(9) 的原构造。[原文](https://link.springer.com/article/10.1007/s40993-024-00580-z)

写 $G_P=P^{-1}\mathbf Z/\mathbf Z$。对光滑射影 $Z$ 的全部局部点，
$
 (\operatorname{ev}_{q,\beta_1},\operatorname{ev}_{q,\beta_2})
     (Z(\mathbf Q_q))=
 \begin{cases}
 G_P^2,& q\text{ 在 }M=\mathbf Q(\sqrt{-3})\text{ 分裂},\\
 \{0\}\times G_P,&q\text{ 在 }M\text{ 惰性}.
 \end{cases}                                                    \tag{6}
$
其余地方的两代表均恒取零。在分裂极点处固定一个 $l$，让同一个 $Q$ 变化，即取得第一行的全部 $P^2$ 个值。惰性处的整条线也在一个纤维上取得。

为证 (6)，记 $e=1,x=v$ 于 $q\mid v$，$e=-1,x=u$ 于 $q\mid u$，$w=v_q(x)\in P\mathbf Z_{>0}$。在 $q$ 有 $eS$ 为平方单位且 $q>p+1$。原极小三次曲线的唯一节点为 $(eS,0)$。本节局部坐标 $X=x_C-eS$ 不与上文亏格三曲线 $X$ 混同。有两个整恒等式
$
 y_C^2=X^2(X+3eS)+4S^2x^2,\qquad
 d=4x^2+S(l^3+e)^2/l^3.                                      \tag{7}
$
在分裂切线的未歧扩域，节点形式邻域有 $b(X)=\sqrt{X+3eS}$。以 $U'=y_C-Xb(X),V'=y_C+Xb(X)$ 为坐标，两支满足 $U'V'=4S^2x^2$。右边赋值 $2w$，分裂节点解消给出 $I_{2w}$ 型纤维。具体地，解消 $U'V'=\text{unit}\cdot q^{2w}$ 时，沿链的坐标依次为 $U'/q^j$。若 $0<v_q(U')=j<2w$，则截面与链上第 $j$ 个分支相交，此处分支的非零剩余坐标为 $U'/q^j$。反向标号把 $j$ 换成 $-j\bmod 2w$。当 $v_q(X)=v_q(y_C)=1$ 时，$V'-U'=2Xb(X)$ 赋值为 1，乘积赋值 $2w>2$，故成分数为 $\pm1$。约化光滑的点在恒等分支。这些标号在未歧基变换下保持，至多同时反向。

取 $l$ 满足 $v_q(l+e)=1$，或者在 $q$ 裂 $M$ 时取 $l$ 满足 $v_q(l+e\zeta_3)=1$。由 (7)，$v_q(d)=2$，单位平方类为 $-1$。取平方根所需为未歧扩域。在母稿的三个 $T_j$ 中，恰一个点有 $m_j\equiv-2e\bmod q$，其余两个有 $m_j\equiv e\bmod q$，且 $v_q(m_j-e)=1$：函数 $z+z^{-1}$ 在这两个非 $\pm1$ 的根处导数是单位。后两点都有 $v_q(y_C)=1$，成分数为 $\pm1$，由 $T_0+T_1+T_2=0$ 知它们相反。在第一种选择 $T_0$ 光滑，$H$ 的成分为 $\pm2$；令 $q$ 裂 $M$ 并作第二种选择，则 $T_0$ 与 $H$ 均有成分 $\pm1$。

这里 $C^{(-3d)}$ 的乘性约化总已在 $k=\mathbf Q_q$ 分裂，因为其切线平方类为 $3eS(-3d)$，而 $d$ 的单位平方类为 $-1$。在裂 $M$ 处 $C^{(d)}$ 同样分裂。在 $d$ 中剥去一个平方 $q^2$ 所得同构只是恢复极小坐标。$A^{(d)}$ 好约化，因为 $A$ 在原极点好且该扭未歧。记 $L=\mu_P$ 为分裂 Tate 曲线在 $P$-扭内的直线，其余商为 $\mathbf Z/P$。Tate 参数为 $P$ 次，故成分数为 $\pm1,\pm2$ 的点，其 Kummer 类在惰性上的限制取遍整条 $L$：选 Tate 代表 $z$，$v_q(z)$ 为该成分数模 $2w$，取 $z^{1/P}$ 得惰性上的单位倍本原字符，且 $P\mid 2w$ 使选择代表无关。好约化目标的点模 $P$ 等于未歧 Kummer 群，即 $A^{(d)}[P]/(\mathrm{Fr}-1)$。局部 Tate 配对中，ramified Kummer class 和未歧类的杯积是其惰性剩余与未歧类的 Frobenius 值的 Weil 配对（给定同一惰性和局部互反定向可差公共单位）。也可先将 Tate 标架下 $L=\mu_P$ 的乘法 Kummer 类与商 $\mathbf Z/P$ 的未歧特征相杯，局部互反给 $v_q(z)$ 乘该特征的 Frobenius 值。两个未歧类的杯积恒零。

裂 $M$ 时 $q\equiv1\bmod P$，实际 Tate 标架显示 $A^{(d)}[P]$ 为平凡当地模。把两源经 $\sqrt{-3}$ 识别，则第一项的惰性像为 $f^{(d)}(L)$，第二项的像为 $[-\sqrt{-3}]f^{(d)}(L)$，一如母稿的 $\widehat\phi\iota$ 计算。多项式 $X^2+3$ 在 $\mathbf F_p$ 不可约，所以两本原方向构成 $\mathbf Z/P$-基。固定第二种 $l$ 后，(5) 随 $Q$ 取得全体 $G_P^2$。

惰性处 $q\equiv-1\bmod P$，第二项用分裂 Tate 曲线，其两条特征于 Frobenius 分别为 $-1,1$，故目标未歧商为自由秩一，第二项的本原剩余给满评价。第一项在开部处处为零。若 $v_qd$ 为奇数，$A^{(d)}(k)/P=0$：在二次全歧扩域恢复好约化，模 $P$ 的点由特殊纤维计算，非平自同构在该纤维上作为域作用为恒等，而在扭下降数据中为取负。若 $v_qd$ 偶，则在未歧扩域恢复原坐标。对单位 $l$，等式 $m_0=e\bmod q$ 要求 $l^2-el+1=0\bmod q$，其判别式 $-3$ 是非平方；故 $T_0$ 光滑。对非单位 $l$，$m_0$ 非整，点退到平滑的无穷远点。平滑点的 Tate 代表是单位，其 Kummer 类在最大未歧域上为零；二次未歧下降不改变此结论。目标类亦未歧，所以第一杯积总为零。最后，在平滑 $k$-簇上稠密 Zariski 开部的 $k$-点在全部 $k$-点中当地稠密（用 étale 坐标和非零正则函数的零集无内点）；Brauer 评价当地常值。因此开部的计算亦给出整个模型的 (6)。

在非极点 $r\ne p$ 处两源和靶同时潜在好，包含任意纤维的共同二次扭。过次数素于 $p$ 的扩域令其全好：如母稿所证，在 $r\ne3$ 用真实三分点域，$r=3$ 用四分点域，任何有限惰性作用都已消。好曲线的两 Kummer 类皆未歧，杯积零；限制再核限制给原域也零。于 $r=p$ 先用原 R2112 共同好化扩域（$e\le12$，次数素于 $p$），再添 $\sqrt d,\sqrt{-3}$，后者在 $p$ 至多未歧。总 $e\le24<p-1$，总次数仍素于 $p$。原标记延为好模型上的有限平坦 $P$-核同态（也可先于原共同好化扩域用 Raynaud 全忠实，再作基变换）。所有整点的 Kummer 扭子与 Weil 杯积因此定义在整数环。其 $H^2_{\rm fppf}(\mathcal O,\mu_P)=0$，由 Picard 群及有限剩余域的 Hensel 整数环 Brauer 群均零得出。再用核限制及连续性。实地方因 $P$ 奇显然为零。

## 原极点处 Selmer 定位的两种极端

固定一个原极点 $q$。选择以上节点邻域，在其余所有极点 $q'$ 上选择 $l$ 是单位且 $l^6\ne1\bmod q'$。对这些 $q'$ 两个源点皆光滑，$d$ 为单位，母稿给两传送类 $a_i$ 都在通常的好约化 Kummer 条件内。在非极点的相同好化、有限平坦论证也给它们满足 Selmer 条件（$p$ 处好模型上的 $H^1(\mathcal O,\mathcal A[P])$ 正是 Kummer 像，这由 Lang 定理及 Hensel 引理得 $H^1(\mathcal O,\mathcal A)=0$）。故这两个全局类在 $q$ 以外处处满足通常的 Selmer 条件。

令 $s\in\operatorname{Sel}_{P}(A^{(d)}/\mathbf Q)$。每个 $a_i\cup_e s$ 的有理全局互反和为零，且在 $q$ 外各局部值为零，因为椭圆曲线的当地 Kummer 子群在 Weil 杯积下自正交。在 $q$，$s_q$ 是未歧类。节点邻域上 (6) 的证明表明两条剩余在裂 $M$ 时检测该未歧商的两个坐标，在惰 $M$ 时第二条检测其唯一坐标。所以
$
 \operatorname{loc}_q\operatorname{Sel}_P(A^{(d)}/\mathbf Q)=0. \tag{8}
$
特别是所有 $A^{(d)}(\mathbf Q)$ 的像皆属 $P A^{(d)}(\mathbf Q_q)$。这和母稿在同一原曲线的**光滑**参数邻域中构造的满定位形成同一局部扭的对照：其光滑 $l$ 满足 $e l=3cA_0^2\bmod q$，$c=1$ 于分裂处、$c$ 非平方于惰性处。从 (7) 得 $d$ 的单位平方类为 $3c$，恰也为 $-1$。在裂 $M$ 处母稿两类给该未歧商的全体；在惰 $M$ 处母稿第一类给其秩一全体。两种参数都是有理 CRT 可实现的开条件；额外在一枚此前未用的良素 $r\nmid6puvSD$ 取 $v_r(l)=1$，即 $v_r(d)=-3$，逐次得到两种定位各自有无穷多不同的全局平方类。

最后，任一原极点处可在 (6) 取非零值，并在其余地方取同一有理零截面点。所得 adelic 点违反该算术类的 Brauer–Manin 条件；由局部常值及所有非极点恒等于零，这给出 $Z$ 上的真弱逼近障碍。上述有理零截面同时保证 $Z(\mathbf Q)$ 非空。这些结论需要一个原异常输入以建立标记，并没有给变化 $p$ 的一致上界。


## 一个水平二次闭点检测全部算术类

令 $F=\mathbf Q(l)$，$E=A^{(d)}$，并令 $\Sha_{\mathrm{hor}}(E/F)$ 表示对 $\mathbf P^1_{\mathbf Q}$ 全部闭点的离散赋值完备化取核，即
$
 \ker\!\left(H^1(F,E)\longrightarrow\prod_{v\in|\mathbf P^1_{\mathbf Q}|}
 H^1(F_v,E)\right).
$
对原输入有 $\Sha_{\mathrm{hor}}(E/F)[p^\infty]=0$。更广地，保留任意互素正整数 $u\ne v$、$(uv,6)=1$ 的上述曲线族，令 $A/\mathbf Q$ 是任意 $j=0$ 的椭圆曲线，**无需预先假定任何模素数同余**。则
$
            \Sha_{\mathrm{hor}}(E/F)[\ell^\infty]=0
              \qquad\hbox{对每个素数 }\ell>37.                 \tag{9}
$
在这个扩大范围内，方程与符号 $S,D,t,l,d,X,C,E_0$ 均与母稿相同，(6) 与 (8) 仍只对它们原先声明的有标记深度适用。

任取 $q\mid uv$，它存在且 $q\ge5$。$C$ 在此处有乘性约化，且 $t\equiv\pm1\bmod q$ 使
$j(E_0)=256(t^4-t^2+1)^3/[t^4(t^2-1)^2]$ 在此处有极点。因此 $C,E_0$ 均非 CM，母稿的有理雅可比同源分解及 $\operatorname{Hom}_{\bar{\mathbf Q}}(J_X,A)=0$ 不依赖任何原标记而依然成立。扭解开后，一个 $\bar{\mathbf Q}(l)$-点对应于 $X\to A$ 的反不变态射。此态射因上述同态群为零而为常数，取负条件说明常数在 $A[2]$。故常数限制映射
$
 H^1(F,E)[\ell^\infty]\longrightarrow
 H^1(\bar{\mathbf Q}(l),E)^{G_{\mathbf Q}}
$
在奇素部分单射，其核来自被 2 消掉的 $H^1(\mathbf Q,A[2])$。水平局部可解的类在常数代数闭包上属于几何 $\Sha$，因为每个几何闭点都位于某个算术闭点之上。

对 $\ell>37$，几何非分歧、奇阶计算给出
$
 \Sha(E/\bar{\mathbf Q}(l))[\ell]^{G_{\mathbf Q}}
 =\operatorname{Hom}_{G_{\mathbf Q}}(J_X[\ell],A[\ell]).
$
这里也可直接在二次覆叠 $X$ 上解扭。常数良曲线在几何闭点的 Kummer 点商为零，故 $\ell$-扭处处局部可解恰取未歧表示，来自 $H^1_{\rm et}(X,A[\ell])$。除去点 Kummer 商无贡献，因为 $A(\bar{\mathbf Q})$ 可除且 $\operatorname{Hom}(J_X,A)=0$；反不变条件由 $X$ 的超椭圆对合在 $J_X$ 上作用为 $-1$ 自动满足，分歧点处用二次限制与核限制。$E_0$ 的三条有理二线中任选一条即给有理二同源；Lemos 定理 1.1 给 $E_0[\ell]$ 满像，向 CM 模 $A[\ell]$ 的同态为零。余下两槽是 $C$ 与 $C^{(-3)}$，借有理三同源得同样的同态空间。[Lemos，定理 1.1 及命题 2.2](https://arxiv.org/pdf/1702.01985#page=2)

若第一槽非零，Furio–Lombardo 定理 1.5 给出 $C[\ell]$ 的像是全群或全部非分裂 Cartan 正规化子。两种表示均绝对不可约，非零同态 $f:C[\ell]\to A[\ell]$ 必为同构。CM 使 $A[\ell]$ 的像包含在相应分裂型的 Cartan 正规化子内，故全群不可能；若 $\ell$ 在 $M$ 分裂，所容许的正规化子阶 $2(\ell-1)^2$ 小于 $2(\ell^2-1)$，仍不可能。因而 $\ell$ 惰于 $M$，两槽各为 $\mathbf F_\ell$ 的一条线。Lemos 命题 2.2 对 $C$ 的这个乘性素直接给 $q\ne\ell$：在 $q=\ell$ 时 Tate 模的两惯性特征比为满 $\mathbf F_\ell^\times$ 的分圆号，而非分裂正规化子对这种惯性比的平方只能为 1。[Furio–Lombardo，定理 1.5](https://arxiv.org/pdf/2305.17780#page=3)

在 $q\ne\ell$，$C$ 的剩余惯性像是幺幂 $\ell$-群，$A$ 因潜在好约化的有限惯性阶素于 $\ell$，同构迫两像均平凡。$A$ 的有限惯性在模 $\ell$ 核内只能为平凡，故它在 $q$ 好。Tate 参数的赋值 $2w$ 被 $\ell$ 整除，从而 $w\ge\ell$。这一段只需未歧性，未假设原无标记族的 Tate 参数已经是 $\mathbf Q_q$ 中的 $\ell$ 次幂。

取
$
                      l_0=-e\zeta_3(1+q)\in M .
$
它在 $\mathbf P^1_{\mathbf Q}$ 上定义一个剩余域为 $M$ 的二次闭点。固定任一 $M$ 的 $q$-处 $v$，即使 $q$ 惰于 $M$ 也只是未歧二次基变换。在 $M_v$ 上 $-3$ 为平方，$v(l_0+e\zeta_3)=1$。由 (7) 和 $w>1$，此处 $d(l_0)\ne0$，其单位平方类为 $-1$，$C^{(d(l_0))}$ 为分裂乘性、$A^{(d(l_0))}$ 为好约化。$T_0,H$ 同时给 Tate 成分 $\pm1$。在最大未歧域上参数的单位部分可抽取 $\ell$ 次根，且 $\ell\mid2w$，所以对应的两个 $\ell$-Kummer 类的惰性限制原始。标记 $f$ 及第二标记 $[-\sqrt{-3}]f$ 将它们送到 $A^{(d(l_0))}[\ell]$ 的两个独立方向，因 $\ell$ 惰于 $M$。

在 $F$ 上由 $T,H,f$ 实际构造两个传送类 $\alpha_i\in H^1(F,E[\ell])$，并取它们在 $H^1(F,E)[\ell]$ 中的像。于常数代数闭包上，乘法扭子的拉回沿 $X\to C_i$ 正给 $f_i\phi_i$；这两真实类映成上面几何层的基。常数限制在奇挠上单射，故任一算术水平 $\Sha[\ell]$ 元必为二者的唯一线性组合。可是在 $l_0$ 特化后，每个非零组合在 $M_v$ 都有非平惰性限制，而好约化目标的点 Kummer 像皆未歧。这给出在 $H^1(M_v,E_{l_0})[\ell]$ 中的非零类。在水平闭点的整数环上，$d$ 为单位，曲线为阿贝尔概形，两截面及有限扭子均延拓；其像为该阿贝尔概形下的适当扭子。若扭子在水平完备化有点，适当性给出整数环上的截面，因而给出其剩余扭子的 $M$-点，与上述 $M_v$-计算矛盾。故同一水平闭点已排除所有非零组合。这证 $\Sha_{\mathrm{hor}}[\ell]=0$，进而得 (9)。

作为比较，Saïdi–Tamagawa 定理 4.1 证明等平凡情形的通常水平 $\Sha$ 有限。其证明对每一给定族排除一个随族而变的有限素数集以外的素数。命题 1.9 检测有限平坦系数 $H^1(\pi_1,A[N])$ 的有限子模；其特化仍可能来自剩余纤维的点。上面给出统一阈值 37，且使用标明的二次闭点，在除去点 Kummer 像之后仍同时检测两个槽。[Saïdi–Tamagawa，命题 1.9 与定理 4.1](https://arxiv.org/pdf/1512.00773#page=28)

若欲从 (8) 反推不存在原异常点，须另外产生同一全球平方类 $d_0$ 的目标点或 Selmer 类，并证明它在 $q$ 的定位非零。$l=\pm1$ 确给平方类 1，但此时近节点分支的接触深度为 $w$ 而非 1，且 $P\mid w$。沿任一有限多节再取迹也没有自动产生非零定位：多节的迹属于 $E(F)\subset A[2]$，在多节未分歧、各纤维良好的参数处，其特化等于各点的迹之和，仍为二挠。故要指认一个固定 $d_0$ 的反例，必须补充对该实际数域纤维的独立算术输入。

这里的水平局部试验用数域剩余纤维，几何局部试验用代数闭域剩余纤维。在原异常输入中，(1) 的两项都提升为曲面上的算术 Brauer 类，两条几何 $\Sha$ 不变量却全部被上述一个水平闭点检测。对一般非 CM 椭圆曲线的 Serre 首个异常素数问题仍然开放。



## 文献与审读记录

- A. N. Skorobogatov and Yu. G. Zarhin, *The Brauer group of Kummer surfaces and torsion of elliptic curves*, J. Reine Angew. Math. 666 (2012), 115–140，定理2.4、命题3.3及杯积构造；[原文](https://arxiv.org/pdf/0911.2261)。
- D. R. Morrison, *On K3 surfaces with large Picard number*, Invent. Math. 75 (1984), 105–121，推论2.10(ii)（印刷页112）、命题4.3（页115）；上述页及相关格定理的原扫描已直接审读。
- A. Cadoret and F. Charles, *A remark on uniform boundedness for Brauer groups*，原稿2018，定理1.2.1；它固定素数。D. Bragg, E. Brakkee and A. Várilly-Alvarado, *Moduli of lattice-polarized K3 surfaces and boundedness of Brauer groups* (2025)，猜想1.6、定理1.9–1.10仅按各自明示量词作范围比较。
- M. A. Tawfik and R. Newton, *Transcendental Brauer–Manin obstructions on singular K3 surfaces*, Research in Number Theory 11 (2025), article16，§2.2式(7)–(9)。这里复用了通用杯积评价构造，没有把双CM的数值界用于混合曲面。
- P. Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Trans. Amer. Math. Soc. 371 (2019)，定理1.1与命题2.2；L. Furio and D. Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^+(p)$*，arXiv:2305.17780，定理1.5。
- M. Saïdi and A. Tamagawa, *On the arithmetic of abelian varieties*，arXiv:1512.00773v2 (2018)，命题1.9、定理4.1。其通常Sha有限与离散Sha消失两条结论保持区分。

来源笔记完整扩展为提交 `fba8e2e49f1f032ba5fb62e9ffdd2f0855f64910`、blob `7d3f23d7d8ce3415eab8a7f5b9cc64600d1baf7d`，15,929字符已全部审读。原定理条款、局部节点坐标、共同扭的杯积、水平闭点的适当性与无原标记的表示分类均在本证明中保留。
