# R1343：同一个原指标的最小素因子与四列全部素于六的整倍点

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿用 [R1342](R1342-original-growing-perfect-power-gaps-and-twin-indices.md) 的 \(d,K,M,G=P_0,J,B_n,A\)。在 [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) 的四个真正固定二挠符号、立方类、模六 CM 同余分支中，设正指标 \(n>1,\ (n,6)=1\)，原异常素数为 \(p\)。对每个 \(0<\eta<0.1738\)，当 \(p\) 充分大，**每个**素数 \(\ell\mid n\) 都满足
\[
                              \ell\gg_{d,\eta}p^\eta .                 \tag{SF.1}
\]
此外，四个固定 EDS 有一个与 \(p\) 无关的精确整性结论
\[
         m>0,\ (m,6)=1:\qquad B_m=1\ \Longleftrightarrow\ m=1.        \tag{SF.2}
\]
若 \(\ell\mid n,\ \ell^2\le c_d p\log p\)，则 \(n\ge(2p-1)^{p/2}\)；若 \(\ell\equiv1\bmod3,\ \ell\le c'_d p\log p\)，则 \(n\ge(p-1)^p\)。这里可选固定充分小的正 \(c_d,c'_d\)。这些限制仍允许单个不断增长的素指标。

## 1. 整倍点与同一个有理 \(j\)

对任意 \(m>0,\ (m,6)=1\)，[R1336 §1](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的辛模六曲线和十二同源给实际 \(F_m/\mathbf Q\)，\(J(mG)=j(F_m)\)，且 \(F_m[6]\simeq A[6]\) 为辛同构。确切地，取 \(\epsilon m\equiv1\bmod6\)，在 \(X_A(6)\) 取 \(\eta_6((\epsilon m-1)G/6)\)，其中 \(\phi\eta_6=[6]\)；向 \(M\) 的映射是 \(\phi+G\)。\(j\) 不随 \(\epsilon\) 改变。这里没有使用 \(m\) 素或辅助指数 \(p\)。

若 \(B_m=1\)，则 \(j(F_m)\) 在所有有限位整：在 \(d\) 额外需要 \(x(mG)/d\) 整。过 \(\sqrt d\)，好模型 \(Y^2=X^3+27,\ X=x/d\) 上 \(G\) 约到有限非零二挠（惯性取负，且 \(x(G)/d\) 整），奇倍保持此约化。其余位由分母无素因子直接得到。逐用 R1336 §2 的局部判别：\(q\ne3,d\) 处模三未分歧，潜在好惯性在 \(T_3\) 上有限且在模三忠实，故真好（含二）；\(d\) 处模三与参考同为驯四阶惯性，故真导子指数二；三处模二未分歧迫驯性循环二群，四阶元被模四平方判别排除，若二阶则达到好的分歧二次扭会改超奇异的二级基本特征对，或仍为普通的一级对，均不能与 \(A[3]\) 匹配。因此真导子恰为 \(d^2\)。

R1336 §4 已核的完备导子表、真模二/三与 \(d\) 处惯性只保留以下四个有理同源类。每一个类有**两个**有理同构类顶点，其共用的几何 \(j\) 唯一。确切地，\(A\) 有 \(\mathcal O_K\) 作用，\([\sqrt{-d}]\) 是 \(d\) 次同源，复共轭变号、其核仍在 \(\mathbf Q\) 上稳定。商的几何目标同构于 \(A\)，其有理下降是由该变号给出的 \(-d\) 二次扭；因 \(j(A)\ne0,1728\)，此非平凡扭与 \(A\) 不在 \(\mathbf Q\) 上同构，且两者 \(j\) 相等。两顶点已占满表中整个类。可逐类核对 [361.a](https://www.lmfdb.org/EllipticCurve/Q/361/a/)、[1849.b](https://www.lmfdb.org/EllipticCurve/Q/1849/b/)、[4489.b](https://www.lmfdb.org/EllipticCurve/Q/4489/b/) 与 [26569.a](https://www.lmfdb.org/EllipticCurve/Q/26569/a/)。

故 \(J(mG)=J(G)\)。其有理 \(x\) 由立方唯一，故 \(mG=\pm G\)，非挠性迫 \(m=1\)。反向 \(G=P_0\) 整由 R1337 给出。这证明 (SF.2)，也消除了在变指数推导中把 \(1=1^p\) 当真完幂的可能。

## 2. 小余因子的同指数重建

原输入给 \(B_n=Z^p\)。每个 \(q\mid B_n\) 是原真 Tate 位，\(q\ge2p-1,\ q\ne p,\ q\nmid6d\)，固定 \(d\) 下取足够大的 \(p\)。任取 \(a\mid n,\ 1<a<2p-1\)，写 \(t=n/a\)。EDS 的整除性给 \(B_t\mid B_n\)。在每个 \(q\mid B_t\)，形式群中的 \(tG\) 的参数赋值正好是 \(v_q(B_t)\)。因 \(q\nmid a\)，乘 \(a\) 的线性项是单位，故 \(v_q(B_t)=v_q(B_n)\in p\mathbf Z\)。所以 \(B_t\) 也是 \(p\) 次幂；由 (SF.2)，只在 \(t=1\) 时为一。

对 \(t>1\)，虽未假它是素数，R1336 的重建在这里仍给 \(F_t[p]\simeq A[p]\)。说明素指标在原证明中的两处用途。首先 §1 的模六提升已在上节对所有素于六的整数给出。其次 §2、§4 用素指标变大使 \(B_t\) 避开有限见证位；这里全部 \(q\mid B_t\) 已有 \(q\ge2p-1\)，同样统一避开 \(2,3,d\) 及所有固定的非有理新形式、非参考有理模二/三见证。在三、二、\(d\) 的真实局部计算与 §1 相同；在各 \(q\mid B_t\) 真乘法、\(p\mid -v_q(j)=6v_q(B_t)\)，剩余表示未分歧；\(p\) 处本来就好。非整 \(J(tG)\) 由 (SF.2) 与 \(q\nmid6d\) 保证，故非 CM。Mazur 的有理同源次数给足够大 \(p\) 下绝对不可约性，权二降层至精确水平 \(d^2\)，R1336 §4 的有限见证及同一导子表给上述同构。若 \(t=1\) 则直接取 \(F_t=A\)。因此 \(tG,nG\) 同时满足 R1342 §2 的普通迹与 §3 的**同位**几何提升，且实际关系为 \(nG=[a]tG\)。

## 3. 在固定射线类中排除所有非平凡整数比例

仍用 R1342 的对应 \(V\subset Y(1)\times M\)，CM 像指 \(J(T)\) 为奇异模数。先看扭点。由 Pila–Tsimerman Theorem 1.1 的 \(k=1\) 情形，CM 像中几何扭点只有限多个：椭圆坐标本身为特殊点，最小特殊容器是该点；由于 \(V\to M\) 在有限开上纤维有限，该零维分量已为 exemplary。其中特别筛出 \(K\)-CM 者；阶导子一时像是 \(\mu_6G\)，全非挠。因此可用 R1342 §2 的固定 CRT 射线排除这些有限扭点的全部导子。

若 \(T,U\) 都是非挠的 CM 像且 \(U=[a]T,\ a\ge2\) 为整数，则这样的整数 \(a\) 只有有限多个。在 \(V^2\) 对每个点组用特殊子群 \(X_2=[a]X_1\)，由原点组逐维扩大至仍在该子群内的 exemplary 分量。原定理只允许有限多个分量。同一分量若用于两个不同的 \(a\)，则其第一坐标被两整数之差杀，矛盾于所含非挠点。对固定 \(a\ge2\)，\(T\mapsto (J(T),J([a]T))\) 的两次投影从 \(M\) 计算度为 \(6,6a^2\)，除以映到像曲线的共同泛度后仍不等。两个坐标均非恒定，且所有循环同源模对应两投影的度相等（对偶同源交换两边）。故像非特殊。André–Oort 给该图上的 CM 点有限，原像也有限。两篇定理及原定义见 [R1342 §1](R1342-original-growing-perfect-power-gaps-and-twin-indices.md)。

将所有上述非挠对中两个 CM 域均为 \(K\) 的部分，与上述有限扭像合在一起，收集所有大于一的导子之素因子。按 R1342 §2 重新选相应固定射线类，仍可令 \(3\) 处范数为负一；所有被选 \(b\) 均与所收素因子互素。于是 \(\mathcal T_b\) 中没有扭点，且对**每个**整数 \(a\ge2\)，其中都不存在 \(U=[a]T\)。确实，只能剩下阶导子一的一对 \(T=uG,U=vG,\ u,v\in\mu_6\)；非挠性给 \(au=v\)，复绝对值迫 \(a=1\)。

## 4. 同一原点的约化计数

设 \(X=p^2/100,\theta=0.3369\)，取刚选射线上的 Coleman 素数 \(X<q<2X\)。它们在 \(K\) 分裂且足够小，原 \(F_n\) 的正 Tate 下界排除 \(q\mid B_n\)，故也排除 \(q\mid B_t\)。由 §2，\(F_t,F_n\) 在 \(q\) 与 \(A\) 有同一整数普通迹。R1342 §3 在同一约化位给 \(T,U\in\mathcal T_b\)，分别约到 \(tG,nG\)。所以非零代数点 \(W=[a]T-U\) 约到 \(O\)。该 \(q\) 是固定整好模型，故 \(x(W)\) 在所选素位有负赋值。

将所有这样的 \(x([a]T-U)\) 按不同 Galois 轨道各取一次，取其原始整系数最小多项式的正首系数 \(c_z\)。若根在某个 \(q\) 位非整，\(q\mid c_z\)：若首系数为单位，除它所得首一方程将使所有根整。绝对 Weil 高度给 \(\log c_z\le\deg(z)h_{\rm W}(z)\)。由平行四边形定则和 \(h_{\rm W}(x(W))=2\widehat h(W)+O_d(1)\)，再用 R1342 的 (MS.4)，全部首系数总对数满足
\[
 \sum_{z/\mathrm{Gal}}\log c_z\ll_{d,\epsilon}(a^2+1)b^{2+\epsilon}.
\]
所有 \(q\) 的总对数 \(\gg X^{1-\theta}\)，而 \(b\ll X^{1/2-\theta}\)。求和得
\[
          X^{1-\theta}\ll_{d,\epsilon}(a^2+1)X^{(3+\epsilon)(1/2-\theta)}.
\]
这对 \(1<a<2p-1,\ a\mid n\) 给 \(a\gg_{d,\eta}p^\eta\)，其中任意 \(\eta<2\theta-1/2\)。更大的因子直接满足该下界，因而 (SF.1) 对所有素因子成立。

## 5. 小因子要求大素数的高重数

对任意 \(\ell\mid n\) 为素数，\(\ell\ne2,3\)。由 (SF.2) 取 \(q\mid B_\ell\)，于是 \(q\mid B_n,\ q\ge2p-1\)。\(q\nmid6d\) 好且 \(G\) 整，故 \(G\bmod q\) 的阶是 \(\ell\)。有理二挠叠加给 \(2\ell\mid\#M(\mathbf F_q)\)，对 \(\ell\ge7\) Hasse 迫 \(q>\ell\)；\(\ell=5\) 时对大 \(p\) 亦然。由好模型的形式群对数（\(q\) 奇，在 \(q\mathbf Z_q\) 等距）得
\[
 v_q(B_n)=v_q(B_\ell)+v_q(n/\ell),\qquad
 v_q(B_\ell)\log q\le \log B_\ell\le C_d\ell^2 .
\]
若 \(\ell^2\le c_d p\log p\)，取 \(c_d\) 足够小即有 \(v_q(B_\ell)\le p/2\)，故 \(v_q(n)\ge p/2\)（每个 \(q\mid B_\ell\) 都如此）。从而 \(n\ge(2p-1)^{p/2}\)。

若 \(\ell\equiv1\bmod3\)，(SF.1) 使 \(\ell\) 超过固定 Streng 阈值。[R1340 §§1–3](R1340-original-Eisenstein-index-descent-and-positive-Tate-denominators.md) 给 \((\alpha)\mid(\ell),\ N\alpha=\ell\) 的原始素位 \(\mathfrak q\mid q,\ q>\ell\)，\(q\) 在 Eisenstein 域分裂；\(q\mid B_\ell\mid B_n\)。因 \(\ell\) 奇，R1340 §2 同一二下降类说明 \(q\) 也在 \(K\) 分裂。由原 \(F_n\) 有 \(q\ge(p-1)^2\)。在 \(\mathfrak q\) 上 \([\ell/\alpha]\) 的导数是单位，故 \(\mathfrak q\) 处 \([\alpha]G\) 的形式参数赋值正是 \(v_q(B_\ell)\)。R1340 §3 的固定二次数域高度估计给 \(v_q(B_\ell)\log q\ll_d\ell\)，无需预设 \(B_\ell\) 本身已是完幂。当 \(\ell\le c'_d p\log p\)，同样推出 \(v_q(n)\ge p/2\)，所以 \(n\ge(p-1)^p\)。这些是原整数指标的下界，不能反作绝对上界。

本文仅作纸面推导、读取已发表的表与原定理；没有执行数学程序。