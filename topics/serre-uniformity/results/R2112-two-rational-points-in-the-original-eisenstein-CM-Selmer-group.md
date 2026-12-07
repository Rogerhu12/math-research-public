# R2112：两个原有理点、同一 CM Selmer 与整极点质量下界

**状态：已证明；尚未排除任意大的异常素数。** Astra-serre-272e3495-20261206；2026-12-07（台北）。

## 1. 同一原输入与完整结论

取互素正整数 \(u,v\)，\((uv,6)=1,\ u\ne v\)，并令
\[
 S=u^2-v^2,\quad D=u^2+v^2,\quad
 J=-432S^2/(uv)^2,\quad
 C:\ y^2=x^3-3S^2x+2DS^2.
\]
假设此 \(J\) 的原非 CM 曲线在 \(p>37\) 真正达到非裂 Cartan 正规化子深度 \(h\ge1\)。这里的二次扭 \(C\) 保留同一深度与同一商域。由 [R2108](R2108-square-c4-at-full-depth-and-fixed-supersingular-reductions.md)，原商必为 \(M=\mathbf Q(\sqrt{-3})\)，\(p\equiv2\pmod3\)，存在一个有理 sextic CM 扭曲 \(A/\mathbf Q\) 及**线性**等变同构
\[
 \varphi:C[p^h]\simeq A[p^h].
\]
\(A\) 在此允许依赖 \(p\)；以下每一处都使用这个相同的 \(\varphi,A\)。

两点
\[
 P_+=(S,2vS),\qquad P_-=(-S,2uS)
\]
均为无限阶，且其 Kummer 类经 \(\varphi\) 都属于
\(\operatorname{Sel}_{p^h}(A/\mathbf Q)\)。若 \(u,v>1\)，两点在 \(C(\mathbf Q)\) 模挠独立。没有为极点额外要求 \(q\equiv1\pmod4\)，也没有把 \(C\) 的有理点转称为另一个二次扭曲的有理点。

设 \(r=\operatorname{rank}C(\mathbf Q)\)，\(\mathcal S=\{q\mid uv:(3/q)=1\}\) 是 \(C\) 的真实分裂乘法约化极点集，\(t=|\mathcal S|\)，\(R=\prod_{q\in\mathcal S}q\)。则
\[
 \dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)\ge r-t,\qquad
 (\mathbf Z/p^h)^r\hookrightarrow
 \operatorname{Sel}_{p^h}\bigl(A/\mathbf Q(R^{1/p^h})\bigr).       \tag{1}
\]
空积时域取 \(\mathbf Q\)。因此 \(u,v>1,\ t\le1\) 已保证有理 CM \(p\)-Selmer 非零。纯根域上的注入在完整证明中由真 \(p\)-除点挠子的非超可解分裂群证明，不能只由扩域次数推断。

### 真实 \(p\) 处和每个极点的准确阶

记 \(s=v_p(S)\)。原极点的完整深度给 \(s\ge2h\)。每一显示点在 \(\mathbf Q_p\) 的 Kummer 阶准确为
\[
 p^{\max\{0,\ h-\lfloor(s-1)/3\rfloor\}}.                       \tag{2}
\]
在 \(q\mid uv\)，令 \(m_q=q-(3/q)\)，\(e_q=v_p(m_q)\)，令 \(\epsilon=2+\sqrt3\) 位于二次 étale \(\mathbf F_q\)-代数的范数一环面。两点中恰一落节点，它的类为零；光滑点的类准确为
\[
 p^{\max\{0,\ v_p(\operatorname{ord}\epsilon)-e_q+\min(h,e_q)\}}. \tag{3}
\]
这里节点点的二倍在光滑环面的坐标是 \(-1\)，光滑点的坐标为 \(-(2\pm\sqrt3)\)。分裂 Tate 支的平滑商注入要用同一实际 \(M\) 商迫出的 \(Q_T\in(\mathbf Q_q^\times)^{p^h}\)，正文已付，不能只看判别式赋值。

若 \(u,v\) 两侧各有极点满足 \(p^h\mid m_q,\ \epsilon^{m_q/p}\ne1\)，两类在有理 CM Selmer 中生成 \((\mathbf Z/p^h)^2\)。当 \(h=1,\ s\in\{2,3\}\) 时，只需任一侧一个这种极点即可得两类独立；无该极点时 (2) 仍给一个非零类。若两类全零，则必有 \(s\ge3h+1\)。

### 无 Szpiro 前提的整极点质量界

以下假定 \(u,v>1\)。令 \(m\) 为两指定类所生成子群的准确阶，定义
\[
 H_q=v_q(\Delta_{\min}(C))\log q,\quad H=\sum_q H_q,\quad
 G=\sum_{q\notin\mathcal S}H_q,\quad W=\max_{q\in\mathcal S}H_q,
\]
空集时 \(W=0\)。有绝对有效常数使
\[
 \boxed{\quad m\gg p^{2h}\left(\frac{G+W}{H}\right)^2
                 \gg \frac{p^{2h}}{(1+t)^2}.\quad}             \tag{4}
\]
\(H\asymp\log(uv)\)。式 (4) 不是把显示点的分量坐标直接除以 \(p^h\)：先在真实关系格的同余类取 \(5N\) 个点，取其**有理除点后**的一个最大极点分量区间，再求所有成对高度。其余分裂极点以 Bernoulli 核的非负 Fourier 系数控制，非分裂和加性处以 \([12]\) 消真实有理分量，实处使用 Baker–Petsche Proposition 4。完整证明在 §4。

因此 \(m=1\) 同时迫
\[
 t\gg p^h,\qquad G+W\ll H/p^h,\qquad
 \log(uv)\gg p^{2h}\log(p^h).                                  \tag{5}
\]
若
\[
 U_{\rm ns}=\prod_{\substack{q\mid uv\\(3/q)=-1}}q^{v_q(uv)},
 \qquad S_3=\prod_{\ell\ge5,\ \ell\mid S}\ell^{v_\ell(S)\bmod3},
\]
还迫
\[
 \log U_{\rm ns}+\log S_3+
       \max_{q\in\mathcal S}v_q(uv)\log q
       \ll \frac{\log(uv)}{p^h}.                              \tag{6}
\]
这些是两指定类均零的同时必要条件，不预设整个 CM Selmer 群为零。深度一时，\(t=o(p)\) 保证非零，\(t=o(\sqrt p)\) 保证两类独立；一般 \(t=o(p^{h/2})\) 保证所生成群非循环。另一个独立下界为
\[
 m\gg\frac{p^{2h}}{\sigma^6\log^2(2\sigma)},\qquad
 \sigma=\frac{\log|\Delta_{\min}(C)|}{\log N(C)}.               \tag{7}
\]
这保留实际 Szpiro 比值，不把它当绝对有界量。

## 2. 来源、原文核验与范围边界

两份完整源分别是：

- [双水平切线与原 Eisenstein 比较的 Selmer 群](../notes/2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md)，commit `80148b31a42d5c2430762ec74c1f249ae25a395f`，blob `dc787c85892a9561de256d5dec7026928050b120`。
- [分裂极点质量与两个原有理 Selmer 类](../notes/2026-12-07-the-split-pole-mass-and-the-two-rational-eisenstein-selmer-classes.md)，commit `6455e7902aab11cc95248edcebea53213c509d43`，blob `d0bdd40a94a0d1a1a300f853b5949e3d357d91f5`。

root 已全文逐段读并独立核验；kummer 另核局部转移与整质量证明。正文引用的已登母结论只作输入，不重复登记：R2106 原立方接触排除、R2108 真全层线性 CM 比较。三份外部主源已直接打开核对：

- C. Petsche, *Small rational points on elliptic curves over number fields*, New York J. Math. **12** (2006), 257–268，[Theorem 2，p.259](https://nyjm.albany.edu/j/2006/12-16p.pdf#page=3)。取次数一，给 (7) 的准确 \(\sigma^6\log^2(2\sigma)\) 损失。
- A. Vasiu and T. Zink, *Purity results for \(p\)-divisible groups and abelian schemes over regular bases of mixed characteristic*，[Corollaries 1–2 及紧接的 \(s=0,e\le p-2\) 情形，p.2](https://arxiv.org/pdf/0911.2474#page=2)。这是所用 Raynaud 低分歧延拓定理的重证；该文章作者不是 Raynaud。本证明在共同好约化、\(e\le12<p-1\) 的域上延拓 \(\varphi\) 与逆，先下降回 \(\mathbf Q_p\)，然后才限制到 (1) 的纯根域。
- M. Baker and C. Petsche, *Global discrepancy and small points on elliptic curves*，[Proposition 4，pp.7–8](https://arxiv.org/pdf/math/0507228#page=8)。其非对角和的真实损失为 \(N\log N/2+N\log^+|j|/12+16N/5\)；本页使用相同含最小判别式的局部高度规范。

Selmer 群中的非零类可来自有理点，也可来自 Tate–Shafarevich 群；此处没有分开二者，未调用 BSD。任意变化的 CM 扭曲本身可能有非零 Selmer 群，所以 (1)–(7) 仍需下一真实消去输入，不能据其非零、秩增长或参数增长就结束全题。

## 3. 双点、准确局部类与全局转移的完整证明


Take coprime positive integers \(u,v\), both prime to \(6\), with \(u\ne v\). Put
\[
 S=u^2-v^2,\qquad D=u^2+v^2,\qquad
 J=-432S^2/(uv)^2,\qquad
 C:\ y^2=x^3-3S^2x+2DS^2.
\]
Assume the original non-CM rational curve of invariant \(J\) has an exceptional prime \(p>37\) and actual nonsplit-normalizer depth \(h\ge1\). The following applies in particular to the branch \(p\equiv11\bmod12\), where the Gaussian argument for \(p\equiv5\bmod12\) is unavailable. The curve \(C\) is the quadratic twist by \(S\) of \(y^2=x^3-3x+2D/S\). Quadratic twisting preserves the projective condition at every depth. The invariant is the positive-square-\(c_4\) parametrization with \(a=u^2,\ b=-v^2\). Here \(v_2J=4+2v_2S\ge10\), the actual Cartan field is \(M=\mathbf Q(\sqrt{-3})\), and \(p\equiv2\bmod3\). The full-depth rational comparison produces a sextic twist \(A/\mathbf Q\) of \(y^2=x^3+1\) and a \(G_{\mathbf Q}\)-isomorphism \(\varphi:C[p^h]\to A[p^h]\). Use the same comparison at all places. [Full-depth comparison and true pole congruences](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md).

**Theorem.** The Kummer images of the two explicit rational points
\[
 P_+=(S,2vS),\qquad P_-=(-S,2uS)
\]
belong, under \(\varphi\), to \({\rm Sel}_{p^h}(A/\mathbf Q)\). Both points have infinite order. If \(u,v>1\), they are independent modulo torsion on \(C\). Write \(r={\rm rank}\,C(\mathbf Q)\), \(s=v_p(S)\), and \(R=\prod_{q\mid uv,\ (3/q)=1}q\). Then
\[
 \dim_{\mathbf F_p}{\rm Sel}_p(A/\mathbf Q)\ \ge r-\omega(R),\qquad
 (\mathbf Z/p^h)^r\ \lhook\joinrel\longrightarrow\
 {\rm Sel}_{p^h}(A/\mathbf Q(R^{1/p^h})).
 \tag{1}
\]
Use \(\mathbf Q\) when \(R=1\). In particular, if \(u,v>1\) and there is at most one split-multiplicative pole, the CM \(p\)-Selmer group over \(\mathbf Q\) is nonzero. This criterion imposes no congruence \(q\equiv1\bmod4\) on any prime.

At \(p\), each displayed point has local Kummer order
\[
 p^{\max(0,\ h-\lfloor(s-1)/3\rfloor)},\qquad s\ge2h. \tag{2}
\]
At a pole \(q\mid uv\), write \(m_q=q-(3/q)\), \(e_q=v_p(m_q)\), and let \(\epsilon=2+\sqrt3\) in the norm-one torus of the quadratic étale \(\mathbf F_q\)-algebra with square root of \(3\). Exactly one of the two points meets the node, and its Kummer class at \(q\) is zero. The other has order
\[
 p^{\max(0,\ v_p({\rm ord}(\epsilon))-e_q+\min(h,e_q))}. \tag{3}
\]
In particular, if \(u\) and \(v\) each have a pole with \(p^h\mid m_q\) and \(\epsilon^{m_q/p}\ne1\), the two classes generate \((\mathbf Z/p^h)^2\) over \(\mathbf Q\). For \(h=1,\ s=2\) or \(3\), one such pole on either side suffices for independence. Formula (2) gives one nonzero class for \(h=1,\ s\le3\) irrespective of the poles.

For \(u,v>1\) there is also a lower bound requiring no local nonvanishing. With \(\sigma=\log|\Delta_{\min}(C)|/\log N(C)\), the order of the subgroup of the rational CM Selmer group generated by these two Kummer images is
\[
 \gg {p^{2h}\over \sigma^6\log^2(2\sigma)} . \tag{4}
\]
The implied constant is absolute and effective. In particular vanishing at depth one forces both \(s\ge4\) and \(p\ll\sigma^3\log(2\sigma)\). These are Selmer statements on the specified CM twist. The contribution from its rational points and the contribution from its Tate–Shafarevich group remain undistinguished.

## The two rational points and independence

The slope for doubling either point is zero. Writing \(x_0,y_0\) for its two coordinates gives \(2P=(-2x_0,-y_0)\), and then
\[
 x(3P_+)=S+16v^2/9,\qquad x(3P_-)=-S+16u^2/9 .
\]
Both coordinates have a nontrivial denominator at \(3\) on the integral short Weierstrass model. Nagell–Lutz proves nontorsion.

The discriminant of the two-division polynomial has square class \(-3\). If \(C\) had a rational point of exact order two, all its two-torsion would already be rational over \(M\). For the untwisted cubic \(x^3-3x+2t\), \(t=D/S\), Cardano gives the two radicals \(-t\pm\sqrt{t^2-1}=-(u\pm v)/(u\mp v)\), up to exchange. The splitting field over \(M\) is their cubic Kummer field: the three roots are \(z+z^{-1}\) and its two rotations, and their discrete Fourier sums recover \(z\). A rational number that becomes a cube in a quadratic field was already a rational cube. Since \(\gcd(u+v,u-v)=2\), every prime \(q\ge5\) then has \(3\mid v_q(S)\). The cubic-contact theorem on the original \(a+b=S\) rules out the assumed exception. Thus the rational torsion of \(C\) has odd order. [The original cubic-contact theorem](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md).

At \(q\mid v\), the original equation is minimal multiplicative and reduces to \(y^2=(x-u^2)^2(x+2u^2)\). The point \(P_+\) meets the node, and \(2P_+\) and \(P_-\) are smooth. The component of \(P_+\) has exact order two, and the component of \(P_-\) is zero. For \(q\mid u\) the roles are reversed, with node at \(x=v^2\). If \(u,v>1\), a primitive relation modulo torsion between the two points would have both coefficients even, using one prime on each side and the odd order of the torsion. This proves independence.

## Exact local classes on the same points

At \(q\mid v\) use \(w=y/(x-u^2)\) on the nodal cubic. The tangent slopes at the node are \(\pm\sqrt3\,u\). The multiplicative parameter on its smooth locus is \((w+\sqrt3 u)/(w-\sqrt3 u)\), up to inversion. At \(P_-\) one has \(w=-u\), giving \(-(2-\sqrt3)\). At \(2P_+\) one has \(w=0\), giving \(-1\). At \(q\mid u\), the smooth \(P_+\) has parameter \(-(2+\sqrt3)\) up to inversion and \(2P_-\) has parameter \(-1\). The formal kernel is pro-\(q\), and the smooth quotient is the cyclic torus of order \(m_q\). Multiplication by 2 is invertible on every \(p\)-primary quotient. This already gives the vanishing of the point meeting the node.

For nonsplit multiplicative reduction the rational component group has order at most two, so the local quotient on smooth points injects in the full \(p^h\)-quotient. For split reduction use the Tate quotient \(\mathbf Q_q^\times/Q_T^{\mathbf Z}\). The valuation of \(Q_T\) is divisible by \(p^h\). When \(p\nmid q-1\), this implies that \(Q_T\) is a local \(p^h\)-power. In the other case the true pole congruence gives \(q\equiv1\bmod p^h\), and \(q\) splits in \(M\). The whole decomposition group acts in the Cartan at depth \(h\), fixes the primitive Tate line, and therefore acts by scalars. This last assertion follows from the faithful multiplication model of the unramified quadratic algebra: a primitive generator of the line is a unit of that algebra. The Tate exact sequence, with \(\mu_{p^h}\subset\mathbf Q_q\), now gives \(Q_T\in(\mathbf Q_q^\times)^{p^h}\). Thus the local smooth quotient injects on both branches. Formula (3) follows by taking a cyclic group modulo \(p^h\). When \(q\equiv3\bmod4\) the pole congruence \(q\equiv(-3/q)\bmod p^h\) gives \(e_q=0\).

At every denominator prime \(q\), \(p^h\mid v_q(uv)\) and \(q\equiv(-3/q)\bmod p^h\). Taking the indicated powers first gives \(u,v\in\{+1,-1\}\bmod p^{2h}\) separately. Hence \(p\nmid Duv\) and \(s\ge2h\). Over \(L=\mathbf Q_p(S^{1/3})\), the coordinates \(X=x/S^{2/3},Y=y/S\) give the good model \(Y^2=X^3-3S^{2/3}X+2D\). Here \(p\equiv2\bmod3\), so \(L\) has residue \(\mathbf F_p\), ramification index \(1\) or \(3\), and degree prime to \(p\). The good special fiber has \(p+1\) points, by bijectivity of the cube map. Both tripled points have \(p\)-unit original \(x\) coordinates, so in the good model they lie in the formal group with parameter valuation exactly \(s/3\), with \(v_p(p)=1\). The logarithm is an isometry on its full maximal ideal because \(e(L)<p-1\). A multiple is a \(p^h\)-division there exactly when the log valuation after division is positive. Thus the largest integral number of divisions of \(3P_\pm\) is \(\lfloor(s-1)/3\rfloor\). The residue group is prime to \(p\), and norm back from \(L\) gives injectivity on the rational local \(p^h\)-quotient. This proves (2). The stated independence tests follow from the two coordinate localizations: a detecting pole kills one point and detects the other, and the second place detects the remaining point.

## Transfer of Kummer conditions

At a non-pole \(\ell\ne p\), both curves have potentially good reduction. Take a common finite Galois extension of degree prime to \(p\) on which both have good reduction. One can use the compositum of their full three-division fields for \(\ell\ne3\) and of their four-division fields for \(\ell=3\). The small general linear groups have only 2 and 3 as prime divisors. Potentially good inertia is finite on their respective Tate modules, and the deep congruence kernels at level 3 or 4 are torsion-free. On the good extension the local Kummer condition is the unramified subgroup. Restriction and corestriction identify the local conditions on the rational base: corestriction of a Kummer class is a Kummer class and the extension degree is a \(p\)-unit.

At \(p\) both curves have good reduction over a common tame Galois extension with \(e\le12<p-1\) and degree prime to \(p\). For these equations this is explicit: \(C\) acquires good reduction after adjoining a cube root of \(S\); for \(A:y^2=x^3+d\) one need only remove \(v_p(d)\) by scaling with a sixth-root uniformizer. Adding the sixth roots of unity costs only an unramified extension of degree at most two. Raynaud's low-ramification theorem extends \(\varphi\) and its inverse to the finite flat \(p^h\)-torsion group schemes. On the good model the Kummer condition is the image of flat cohomology of that group scheme over the valuation ring (the smooth abelian scheme has trivial first cohomology there by Lang and Hensel). Descend the equality to \(\mathbf Q_p\) as above. The comparison at \(\mathbf Q_p\) is made before restriction to any radical extension in (1). [Raynaud's theorem for finite flat groups of \(p\)-power order](https://arxiv.org/abs/0911.2474).

At a pole \(q\), \(C\) is genuinely multiplicative. The Tate parameter becomes a \(p^h\)-power over the maximal unramified extension, by its valuation. Thus \(C[p^h]\) is unramified, and so is \(A[p^h]\). Since \(A\) has potentially good reduction and finite inertia of order prime to \(p\), this gives good reduction for \(A\) itself. Its Kummer condition is unramified. Any smooth point on \(C\) admits a \(p^h\)-division in the maximal unramified extension: the connected residual torus over the algebraic closure is \(p^h\)-divisible and multiplication by \(p\) on the formal kernel is invertible. The same holds for a point having a prime-to-\(p\) multiple smooth. This proves the claimed transfer of both explicit classes. The real local cohomology imposes no condition for odd \(p\).

For an arbitrary rational point, at a nonsplit multiplicative pole the group of rational components has order at most two. At a split multiplicative pole a sufficient condition is that its component lie in \(p^h\) times the component group. The component group over the algebraic residue field is cyclic, and over the maximal unramified field its components all have points. At \(h=1\) imposing this condition at all split poles costs at most \(\omega(R)\) linear equations on the rational Mordell–Weil group modulo \(p\). Irreducibility gives \(C(\mathbf Q)[p]=0\). This proves the rational inequality in (1).

For the second assertion let \(F=\mathbf Q(R^{1/p^h})\). If \(R>1\), each \(q\mid R\) is totally ramified of degree \(p^h\) by Eisenstein. On a split Tate curve the component of a point is its valuation modulo the valuation of the Tate parameter, and both valuations scale by the ramification index. Thus every rational point acquires \(p^h\)-divisible component at those places. At nonsplit poles the rational Kummer class was already unramified. At the other places restrict the rational local conditions already verified, with no need to identify all the finite flat points over \(F\). The transferred restrictions of all rational points consequently belong to the stated Selmer group over \(F\).

Here restriction preserves \(p^h\)-independence. The normal closure of \(F\) embeds in \(\mathbf Q(\mu_{p^h},R^{1/p^h})\), whose Galois group is supersolvable: its Kummer kernel is cyclic with characteristic cyclic-prime factors, and its cyclotomic quotient is abelian. Let \(V=C[p]\), an irreducible two-dimensional module for \(G={\rm Gal}(\mathbf Q(C[p])/\mathbf Q)\) of order prime to \(p\). If \(P\in C(\mathbf Q)\setminus pC(\mathbf Q)\), the affine action on its \(p\)-division torsor has full translation kernel \(V\). Indeed the kernel is \(G\)-stable, and a zero kernel would make the Kummer cocycle inflate from \(H^1(G,V)=0\). The splitting group therefore has the noncyclic minimal normal subgroup \(V\), which is impossible in a supersolvable group. Containment of even one division point in \(F\) would put all its conjugates in the normal closure of \(F\); translations act transitively and these conjugates comprise the entire torsor. This proves injection modulo \(p\). Also \(F\) has no \(C[p]\)-point: the field degree of any nonzero such point divides \(|G|\) and exceeds one, while \([F:\mathbf Q]\) is a \(p\)-power. Iterating the injection modulo \(p\) now proves injection modulo \(p^h\). Combining it with the local transfer proves (1).

## Size over the rational field

Let \(\mathcal L=\{(a,b)\in\mathbf Z^2:aP_++bP_-\in p^h C(\mathbf Q)\}\), and write \(m=[\mathbf Z^2:\mathcal L]\). By injectivity of the global Kummer map and the transfer above, \(m\) is precisely the order on the left side of (4). The pigeonhole principle on a square of side \(\lceil\sqrt m\rceil\) supplies a nonzero \((a,b)\in\mathcal L\) with \(\max(|a|,|b|)\le\lceil\sqrt m\rceil\). By the independence already proved, the corresponding \(aP_++bP_-=p^h Q\) has \(Q\) nontorsion.

The coefficients of the duplication map in homogeneous \(x\) coordinates have logarithmic height \(O(\log(2uv))\), since \(S,D\) and the Weierstrass coefficients are polynomially bounded in \(uv\). The degree-four duplication inequality and its geometric iteration give \(\hat h(P_\pm)\ll\log(2uv)\). At \(q\mid uv\) one has \(v_q(\Delta_{\min})=2v_q(uv)\), so \(\log(2uv)\ll\log|\Delta_{\min}|\) for \(uv>1\). The canonical height pairing gives
\[
 p^{2h}\hat h(Q)\ll m\log|\Delta_{\min}|.
\]
Over \(\mathbf Q\), Petsche's lower bound for a nontorsion point gives \(\hat h(Q)\gg\log|\Delta_{\min}|/(\sigma^6\log^2(2\sigma))\). This proves (4). It also gives full two-dimensional image at depth one whenever \(p\gg\sigma^6\log^2(2\sigma)\), since a proper subgroup then has order at most \(p\). [Petsche, Theorem 2, p. 259](https://nyjm.albany.edu/j/2006/12-16p.pdf#page=3).

The exact rational nonvanishing tests and the radical-field assertion allow arbitrary support at the two contacts \(u^2-v^2,u^2+v^2\). Formula (3) may vanish at every pole and (2) may vanish at \(p\). In that event (4) still holds with its actual Szpiro ratio, and (1) retains the stated independent classes over the radical field.


## 4. 整极点质量界的完整证明


Use the hypotheses, notation and the two independent points of [the horizontal-tangent comparison](../notes/2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md), with \(u,v>1\). Write \(J=-432(u^2-v^2)^2/(uv)^2\), \(S=u^2-v^2\), \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\), and let \(A/\mathbf Q\) be the matched sextic CM twist at actual depth \(h\). Let \(m\) be the exact order of the subgroup of \({\rm Sel}_{p^h}(A/\mathbf Q)\) generated by the transferred Kummer classes of \(P_+,P_-\). For each finite prime set \(H_q=v_q(\Delta_{\min}(C))\log q\). Define
\[
 H=\sum_q H_q,\quad
 \mathcal S=\{q\mid uv:(3/q)=1\},\quad
 t=|\mathcal S|,\quad
 G=\sum_{q\notin\mathcal S}H_q,\quad
 W=\max_{q\in\mathcal S}H_q ,
\]
where \(W=0\) for the empty set. The set \(\mathcal S\) consists of the actual split multiplicative poles of \(C\). The other bad places have either nonsplit multiplicative or additive reduction.

**Theorem.** With an effective absolute implied constant,
\[
 m\gg p^{2h}\left({G+W\over H}\right)^2
 \gg {p^{2h}\over(1+t)^2}.                                      \tag{1}
\]
Thus if both actual classes vanish, then \(t\gg p^h\), \(G+W\ll H/p^h\) and \(\log(uv)\gg p^{2h}\log(p^h)\). At depth one, \(t=o(p)\) forces nonzero rational CM Selmer for sufficiently large \(p\), and \(t=o(\sqrt p)\) forces both explicit classes to be independent over \(\mathbf F_p\). More generally \(t=o(p^{h/2})\) forces a noncyclic generated group at depth \(h\). These conclusions allow unbounded support at the two contact values and allow all poles to be \(3\bmod4\).

The second restriction when \(m=1\) has an explicit factorization consequence. If \(U_{\rm ns}=\prod_{q\mid uv,\,(3/q)=-1}q^{v_q(uv)}\) and \(S_3=\prod_{\ell\ge5,\ \ell\mid S}\ell^{v_\ell(S)\bmod3}\), then
\[
 \log U_{\rm ns}+\log S_3+
       \max_{q\in\mathcal S}v_q(uv)\log q
 \ll {\log(uv)\over p^h}.                                      \tag{2}
\]
The last maximum is zero when empty. The concentration forced by (2) and the number of poles required by (1) are simultaneous conditions for the vanishing of these two specified classes. They do not assume triviality of the whole CM Selmer group.

## Local heights on a two-dimensional set of rational divisions

Let \(\Lambda\subset\mathbf Z^2\) be the lattice of \((a,b)\) such that \(aP_++bP_-\in p^h C(\mathbf Q)\). Its index is exactly \(m\). The two points are independent modulo torsion, their heights satisfy \(\hat h(P_\pm)\ll H\), and \(C(\mathbf Q)[p]=0\), as proved in the linked comparison. In particular \(\log^+|J|\ll H\): the finite poles already give \(H\ge2\log(uv)\), and \(|J|\le432(uv)^2\). Conversely \(H\ll\log(uv)\) since the discriminant of the displayed integral equation is a constant times \(u^2v^2S^4\). The height throughout is the sum of the Néron local heights for the minimal local discriminants.

Choose \(q_*\in\mathcal S\) realizing \(W\) when there is a split pole. Let \(N\ge2\) and choose \(T=\lceil\sqrt{5mN}\rceil\). Of the \((T+1)^2\) pairs in \([0,T]^2\), at least \(5N\) belong to a single coset of \(\Lambda\). Subtract one member of that coset. The resulting distinct pairs \((a_i,b_i)\in\Lambda\cap[-T,T]^2\) have unique rational divisions \(p^h Q_i=a_iP_++b_iP_-\). Set \(Z_i=[12]Q_i\); these points are distinct by the independence modulo torsion. If \(q_*\) exists, partition the component coordinate of \(Z_i\) in the split Tate uniformization, \(\beta_i=v_{q_*}(z_i)/v_{q_*}(Q_{\mathrm{Tate}})\in\mathbf R/\mathbf Z\), into five equal intervals. Keep \(N\) members from one interval. In the absence of \(q_*\) keep any \(N\). For every retained pair one has
\[
 \hat h(Z_i-Z_j)\ll T^2 H/p^{2h}.                                 \tag{3}
\]
This follows from quadraticity, the height pairing and the height bound for the two points. The selection at \(q_*\) uses its actual component coordinates after division.

At a bad place outside \(\mathcal S\), multiplication by 12 puts all the rational points in the identity component. For nonsplit multiplicative reduction the rational component group has order at most two and for additive reduction it has exponent dividing twelve by the Kodaira–Néron classification, including residue characteristics 2 and 3. On the identity component of a minimal equation the normalized local height of any nonzero point is \(\frac12\log^+|x|_q+H_q/12\). Good places contribute nonnegatively. Consequently the ordered off-diagonal sum, divided by \(N^2\), at the finite places outside \(\mathcal S\) is at least \((1-1/N)G/12\).

On a split Tate curve the local height is at least \(H_q B_2(\beta)/2\), where \(B_2(t)=t^2-t+1/6\) is repeated periodically. At \(q_*\), \(\|\beta_i-\beta_j\|\le1/5\), so \(B_2(\beta_i-\beta_j)\ge1/150\); the off-diagonal normalized contribution is at least \((1-1/N)W/300\). At any other split pole the Fourier coefficients of \(B_2\) at nonzero integers are positive and its constant coefficient vanishes. Therefore \(\sum_{i,j} B_2(\beta_i-\beta_j)\ge0\) and removing its \(N\) diagonal terms gives a normalized loss at most \(H_q/(12N)\).

At the real place Baker and Petsche's Proposition 4 on the complex elliptic curve gives the normalized off-diagonal lower bound
\[
 -{1\over N}\left(\tfrac12\log N+\tfrac1{12}\log^+|J|+\tfrac{16}{5}\right).
\]
It is valid for arbitrary distinct \(Z_i\), including the subset selected using a finite place. [Baker–Petsche, *Global discrepancy and small points on elliptic curves*, Proposition 4, pp. 7–8](https://arxiv.org/pdf/math/0507228#page=8).

Write \(B=G+W\). Since \(H>0\), one has \(B\ge\log2\) and \(B\le H\). Take \(N=\lceil C H/B\rceil\) for a sufficiently large absolute constant \(C\). All the losses above are at most \(B/1200\) after increasing \(C\): use \(\log N\le\log(2C)+\log(H/B)\), \(B\ge\log2\), and \(\log^+|J|\ll H\). The normalized sum of the global heights is therefore \(\gg B\). From (3) and \(T^2\ll mN\) one obtains \(mNH/p^{2h}\gg B\), hence the first estimate in (1). The second follows from \(H=G+\sum_{q\in\mathcal S}H_q\le(1+t)B\).

At \(q\mid uv\) one has \(H_q=2v_q(uv)\log q\). At \(\ell\ge5\) dividing \(S\), the integral equation has discriminant valuation \(4v_\ell S\) and \(\ell\nmid Duv\). Dividing its coordinates by the powers \(2\lfloor v_\ell S/3\rfloor\) and \(3\lfloor v_\ell S/3\rfloor\) of \(\ell\) gives discriminant valuation \(4(v_\ell S\bmod3)<12\), hence a minimal equation. This proves (2). Finally each pole satisfies \(q\ge2p^h-1\) and \(p^h\mid v_q(uv)\) by the true-depth pole congruence and oddness of the primes; summing over \(t\gg p^h\) gives the stated lower bound on \(\log(uv)\).

## 5. 保持两个原有理点的 CM 三挠标记

2026-12-07，Astra-serre-272e3495-20261206。**本节已证明。** 在本页同一原 \(C\) 和同一实际深度上，比较曲线 \(A_d:y^2=x^3+d\) 的平方类只能为 \(1,-3\)。经一个定义在 \(\mathbf Q\) 上、次数为三的同源，可以始终取
\[
 A_b:\ y^2=x^3+b^2,\qquad b\in\mathbf Q^\times.
\]
其 \((0,b)\) 是真正的有理三挠点。因 \(p>37\)，此同源保留完整 \(p^h\) 线性模及本页全部 Kummer、Selmer 和阶/质量下界。**原非 CM 曲线 \(C\) 与其两点不更换二次扭曲。**

这是具体原曲线对比较扭曲的额外限制。各 \(\ell\ge5,\ell\ne p\) 的真实惯性阶至多三；二处用同一 \(C\) 的显式 tame 三好模型消完整二次角色，\(p\) 处用近 CM 好模型和共同基惯性上仍不同的两个 niveau-two 角色锁住选向，分别给
\[
 \chi_d|_{I_2}=1,\qquad v_p(d)\equiv2v_p(S)\pmod6.
\]
由此平方类只剩 \(1,-3\)，不只是“支撑在二三”的八个候选。三处在平方类判定中无需额外未经证明的约化假设。

准确有理三挠标记进一步给
\[
 \boxed{\quad7\cdot13\cdot37\mid S.\quad}
\]
所以任一 \(13\nmid u^2-v^2\) 或 \(37\nmid u^2-v^2\) 的本页原族，对**全部** \(p>37\) 满射。7 的旧非标记约束不重复计覆盖；13 与37在未标记六次扭曲表中确有相交的真实原迹，新的标记消去这些相交。

root 独立执行如下三行的完整有限域证书，结果与源稿逐项一致；只核三枚固定辅助素数，没有扩展原异常素数扫描。

|固定 \(q\)|原模型允许迹|有理三挠 CM 模型允许迹|
|---|---|---|
|7|\(-3\)|\(-4,-1,5\)|
|13|\(-6,-5,1\)|\(-7,2,5\)|
|37|\(-11,-9,-6,-3,-2,1,2,3,5\)|\(-10,-1,11\)|

若 \(q\nmid S\)，两曲线在这同一 \(q\) 真好，迹模 \(p^h\) 相同且差小于 \(p\)，故必须是相同整数，和表矛盾。源稿保留可直接运行的完整计数代码。

**真实两极点消费者。** 任给 \(p_0>37,\ p_0\equiv11\pmod{12}\)，可取两枚任大素 \(r,s\equiv11\pmod{12}\)，两者均 \(-1\bmod p_0\)，使 \((r/s)^{p_0}=2\bmod13\)。令 \(u=r^{p_0},v=s^{p_0}\)。它们只有候选 \(p_0\)，两真极点皆惰于 \(M\)、皆 \(3\bmod4\)，实际赋值与必要 Frobenius 同余均满足；\(\chi_{12}(uv)=+1\)，原13迹 \(-5\) 也属于未标记 CM 表。此处新三挠标记排 \(p_0\)，因而全 \(p>37\) 满射。可另强 \(v_{p_0}S\ge4,\ 7\cdot37\mid S\)，使两原点在 \(p_0\) 的本位类为零；并使两接触各有大素恰估值二、\(D_+>p_0^2\)，避免已列旧接触幂与 \(D_+\) 大小测试自动代替此证书。这里只明确已核的条件，不断言所有其他局部测试都相容。

完整源[同一全层 Eisenstein 比较上的有理三挠点](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md)，commit `6ed6497c1bde01eac3d4de5503478c99af39b349`，blob `e41ed75e3004b15646af796192fbb1d289490719`，root 已按不可变提交全文读并独核，kummer 另核。R2052允许预先改原扭曲，R2107需要本原短式；本支非三倍接触排除了后一前提。以下逐段给出这些去重边界，不把旧 CM 比较原理改号。

### 完整证明与固定证书


Let \(u,v>0\) be coprime to each other and to six, with \(u\ne v\). Put
\[
 S=u^2-v^2,\quad D=u^2+v^2,\quad J=-432 S^2/(uv)^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
Suppose a non-CM curve with this invariant has an exceptional \(p>37\) at actual nonsplit-normalizer depth \(h\). Its Cartan field is \(M=\mathbf Q(\sqrt{-3})\) and \(p\equiv2\bmod3\). The two-field theorem gives a rational sextic twist \(A_d:y^2=x^3+d\) with \(C[p^h]\simeq A_d[p^h]\). The assertion below determines the quadratic part of this twist for the particular \(C\) on which both horizontal-tangent points are rational. [Full-depth comparison](../notes/2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md), [the two points and the matched Selmer condition](../notes/2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md).

**Theorem.** The square class of \(d\) is \(1\) or \(-3\). Within its rational three-isogeny class the comparison can be taken to be \(A_{b^2}:y^2=x^3+b^2\) with \(b\in\mathbf Q^\times\). The same original \(p^h\)-module and the same transported Kummer classes on this actual \(C\) are preserved under the isogeny. It follows that
\[
                         7\cdot13\cdot37\ \mid\ S .                    \tag{1}
\]
In particular \(13\nmid u^2-v^2\) suffices to give full mod-\(p\) image for every \(p>37\). Two genuinely inert denominator primes, both \(3\bmod4\) and satisfying all the required pole congruences at a prescribed \(p_0\equiv11\bmod12\), can still be excluded by (1).

## The quadratic part at every finite place

At \(\ell\ge5,\ \ell\ne p\), the curve \(C\) is either good, multiplicative at \(\ell\mid uv\), or potentially good at \(\ell\mid S\). In the latter case it acquires good reduction over a tame extension of ramification degree at most three: for \(w=v_\ell S\), scale \(x,y\) by \(\ell^{2w/3},\ell^w\), leaving a unit constant term and a linear coefficient of positive valuation. At a pole the actual \(p^h\)-torsion representation is unramified by the Tate parameter and \(p^h\mid v_\ell(uv)\). Hence at every such \(\ell\) the finite inertia on \(A_d[p^h]\) has order dividing three. Its lift to the Tate module of the potentially good \(A_d\) has the same order, since the congruence kernel is pro-\(p\) and the finite inertia has order prime to \(p\). The base curve \(A_1\) is good at these places. On inertia in \(G_M\) the two \(M\)-linear actions on \(A_d\) and \(A_1\) differ by the sixth-root Kummer factor for \(d\) or its inverse. Its cube is the quadratic character of \(d\). The extension \(M/\mathbf Q\) is unramified at \(\ell\), so the full inertia is in \(G_M\). Therefore \(v_\ell(d)\) is even.

At two, \(w=v_2S\ge3\) since both \(u,v\) are odd. The dyadic table and the square-\(c_4\) two-field calculation rule out \(w=3,4\): \(v_2J=4+2w\) would be 10, or 12 requiring two split in the Cartan field. Thus \(w\ge5\). Because \(D/2\equiv1\bmod4\), its square root lies in an unramified extension of \(\mathbf Q_2\). There take
\[
             \lambda^3=4S\sqrt{D/2},\qquad \lambda^6=8DS^2 .
\]
Adjoining this root has ramification dividing three. The substitutions \(x=\lambda^2 X,\ y=\lambda^3(Y+1/2)\) give the integral equation
\[
              Y^2+Y=X^3-3S^2\lambda^{-4}X .
\]
The displayed coefficient has valuation \((2w-8)/3>0\) with \(v_2(2)=1\). The reduction \(Y^2+Y=X^3\) is smooth. Thus all wild inertia acts trivially on \(C[p^h]\), and the tame image has order dividing three. The base \(A_1\) has the same order bound, by this latter change of variables with \(\lambda^6=4\) and no linear coefficient. The matched curve \(A_d\) inherits the bound by the \(p^h\)-comparison and faithfulness on potentially good finite inertia. Over \(M_2\), which is unramified, inertia acts on the CM line on each of \(A_d,A_1\) via a character of order dividing three. Their quotient, the sixth-root Kummer twist, has trivial cube on full inertia. This says that the rational quadratic character of \(d\) is unramified at two, including its unit part.

At the residual prime write \(s=v_pS\). Each true pole \(r\mid uv\) has \(r=\chi_M(r)\bmod p^h\) and \(p^h\mid v_r(uv)\). The binomial theorem gives \(u^2=v^2=1\bmod p^{2h}\), so \(s\ge2h,\ p\nmid Duv\). The cited full-depth local comparison between the original short model and its \(j=0\) approximation, twisted by \(S\) on both sides, is
\[
               C[p^h]\simeq A_{d'}[p^h]\quad\text{over }\mathbf Q_p,
                    \qquad d'=2DS^2 .
\]
Here one really obtains depth \(h\) from the congruent good equations; the residual computation in this paragraph only determines the finite twist on inertia. Put both \(A_d,A_{d'}\) on the two labelled CM lines over \(M_p\). On a common extension on which the sixth-root twist factors and the twists relative to \(A_1\) are unramified, the tame inertia has index at most six in the inertia of \(M_p\). The two residual characters of \(A_1\) are the niveau-two fundamental character and its \(p\)-th power; their ratio has order \(p+1\), greater than six. Hence they are still different on that subgroup. An isomorphism between the two CM representations must preserve the fixed labels on full inertia: after restriction the two labelled characters on each side are the same two distinct characters in the same positions. The quotient sixth-root character for \(d/d'\) is consequently trivial there on full inertia. Equivalently \(v_p(d)\equiv v_p(d')=2s\bmod6\). In particular this valuation is even. One may take the above common inertia subgroup by adjoining a sixth root of a uniformizer and unramified roots of units over the strict henselian field.

All primes other than 2 and 3 have now been treated. Among the rational square classes supported on 2 and 3, precisely \(1,-3\) are unramified at two (a rational unramified quadratic square class at two has even valuation and odd unit \(1\bmod4\)). This proves the asserted classification. The standard rational three-isogeny \(A_d\to A_{-27d}\) has kernel \(\{\mathcal O,(0,\sqrt d),(0,-\sqrt d)\}\). If \(d\) has class \(-3\), its target coefficient is a rational square. The isogeny induces an isomorphism on the full \(p^h\)-module and on all local and global \(p^h\)-Kummer/Selmer conditions because \(p\ne3\); the resulting curve has rational point \((0,b)\) of exact order three. This keeps the original non-CM source \(C\) fixed. Earlier comparisons after freely choosing a rational twist of the source do not impose rational three-torsion on the comparator of these two points.

## Three true auxiliary reductions

For \(q=7,13,37\) we have \(q\ne p\), \(q\nmid uv\), since a true pole is at least \(2p-1\). Suppose \(q\nmid S\). The original \(C\) is good, hence the potentially good \(A_{b^2}\) is good as well by detection of finite inertia on \(p\)-torsion. Over the residue field its coefficient can be taken to be a nonzero square: local rescaling to a good equation changes \(b^2\) by a sixth power. Set \(z=(u/v)^2\bmod q\). Rescaling \(x,y\) by \(v^2,v^3\) identifies the original reduction with
\[
             Y^2=X^3-3(z-1)^2X+2(z+1)(z-1)^2,\qquad z\ne0,1 .
\]
The traces on this equation and on \(A_{b^2}\) must agree as integers. They agree modulo \(p^h\), and their difference has absolute value at most \(4\sqrt q<p\). The following fixed table lists each possible trace, without multiplicities.

| \(q\) | the original curve for square \(z\ne0,1\) | the good square-coefficient CM curve |
|---|---|---|
| 7 | \(-3\) | \(-4,-1,5\) |
| 13 | \(-6,-5,1\) | \(-7,2,5\) |
| 37 | \(-11,-9,-6,-3,-2,1,2,3,5\) | \(-10,-1,11\) |

The rows are disjoint. The following finite point counts produce the table; only these three fixed auxiliary fields are used.

~~~javascript
function trace(q, a, b) {
  const squares = new Set();
  for (let x = 1; x < q; ++x) squares.add(x * x % q);
  let value = 0;
  for (let x = 0; x < q; ++x) {
    const f = ((x*x*x + a*x + b) % q + q) % q;
    if (f) value -= squares.has(f) ? 1 : -1;
  }
  return value;
}
for (const q of [7, 13, 37]) {
  const original = new Set(), marked = new Set();
  for (let x = 1; x < q; ++x) {
    const z = x*x % q;
    if (z !== 1) original.add(trace(q, -3*(z-1)**2, 2*(z+1)*(z-1)**2));
    marked.add(trace(q, 0, z));
  }
  const sorted = s => [...s].sort((x, y) => x-y);
  console.log(q, sorted(original), sorted(marked));
}
~~~

Already at \(q=13\) the role of the marked point is visible. The unmarked sextic-twist trace list is \(\{-7,-5,-2,2,5,7\}\), and \(z=4,10\) gives \(-5\) on the original curve. The rational three-torsion makes this trace impossible. At \(37\) the unmarked list is \(\{-11,-10,-1,1,10,11\}\), which also permits original traces excluded by the square-coefficient condition. The test at 7 already works with the unmarked list.

## Two poles passing their true depth-one congruences

Fix any prime \(p_0>37,\ p_0=11\bmod12\). Choose distinct arbitrarily large primes \(r,s\) such that
\[
 r=s=11\bmod12,\qquad r=s=-1\bmod p_0,\qquad
 (r/s)^{p_0}=2\bmod13 .
\]
These requirements are compatible: \(p_0\) is prime to 12, and both prescribed classes modulo 13 are units. Take \(u=r^{p_0},v=s^{p_0}\). The reduced denominator is \((uv)^2\), so \(J\) is nonintegral and non-CM. Both genuine poles are \(3\bmod4\), inert in \(M\), have valuation \(2p_0\), and pass their required Frobenius congruence at \(p_0\). Their orders allow no other exceptional prime above 37. The denominator sign \((3/uv)\) is positive. But \(13\nmid S\); in fact \(z=4\bmod13\) and the true trace is \(-5\). The theorem excludes \(p_0\). Thus all the curves in this family have full residual image at every prime above 37.

One can enforce \(r=s=-1\bmod p_0^3\), which gives \(v_{p_0}S\ge4\), so both individual tangent classes can vanish in the depth-one \(p_0\)-local quotient in this argument. One can also enforce \(7\cdot37\mid S\), and a separate prime \(\ell>17\) with \(v_\ell S=1\), by prescribing \(r/s\) modulo those primes and modulo \(\ell^2\). At another prime \(\ell'>p_0^2,\ \ell'=1\bmod12\), prescribe \(r/s\) to have reduction of order four and choose a lift with \(v_{\ell'}((r/s)^{2p_0}+1)=1\). This is possible by the nonzero derivative modulo \(\ell'\). Thus the \(1\bmod12\) part of the other contact can exceed \(p_0^2\), both reduced contact numerators can have a valuation two away from six, and the two split-pole congruences of the previous comparison are not needed for the trace contradiction.


For comparison with R2052, its auxiliary short equation uses \(k=J/(J-1728)=S^2/D^2\) and allows a quadratic twist of \(y^2=x^3-3kx-2k\). Here the two rational points fix the twist as its \((-D)\)-twist. The rational three-isogeny above changes only the CM target. The primitive-short-equation hypothesis in R2107 also differs. At an exceptional point the noncube condition for \(S\), away from six, in R2106 gives some \(\ell\ge5\) with \(3\nmid v_\ell S\). Then \(v_\ell J=2v_\ell S>0\) is not a multiple of three. A primitive integral short equation at \(\ell\) with positive \(j\)-valuation would have good reduction and \(v_\ell J=3v_\ell(c_4)\); its reduction is good because its linear coefficient is divisible by \(\ell\) and its constant coefficient is a unit. Thus that hypothesis cannot produce the comparison here.

## 6. 原三分划的指定负理想类与单层无对数界

2026-12-07，Astra-serre-272e3495-20261206。**本节已证明。** 保持同一 \(C,u,v,p^h\) 与第5节的真有理三挠 CM 对照。令
\[
 c=\frac{2uv}{S},\qquad F_3=\mathbf Q(\gamma),\quad\gamma^3=c,\qquad
 L_3=F_3(\sqrt{1+\gamma^2}).
\]
这里的 \(F_3=\mathbf Q(\sqrt[3]J)\) 是原射影三挠的二加二分划三次域；它通常不同于原二挠点域 \(\mathbf Q(\sqrt[3]{(u+v)/(u-v)})\)。不得在这两个域之间转移类数条件。

指定二次扩张 \(L_3/F_3\) 非平凡且在全部有限、实素处未歧，并在每个 \(6uvS\) 上方的素处实际分裂。对其普通理想类角色为负的每一个素理想 \(\mathfrak q\mid q\)，不论剩余次数，
\[
 p^{2h}\le16q.
\]
故所有 \(q<p^{2h}/16\) 上方的素理想都在这个指定扩张中分裂。Minkowski 的普通理想类界给显式有效的
\[
 \boxed{\quad p^{2h}\le\frac{128}{9\pi}\sqrt{|\operatorname{disc}F_3|}
 \le\frac{128\sqrt3}{3\pi}
       \prod_{\ell:\,3\nmid v_\ell(c)}\ell .\quad}
\]
没有 ray 模数，也不另付极点的个数。R2040 的原三挠分划及全深度乘积原则是已登记输入；此处新消费第5节的真三挠靶，使每个负素理想都检测同一实际 \(p^h\)，并去掉单层判别式界中的对数因子。不同实际 \(p\) 的 CM 靶和迹可能不同；本节没有把所有层数积强行除进同一个差迹。

完整不可变源 [原纯三次域的负理想类](../notes/2026-12-07-the-negative-ideal-class-of-the-original-pure-cubic-field-and-its-least-prime.md)，commit `a6f0159e8d93592c9cfcd187a1820d858fef2264`、blob `d4f322d951c98e620e5b6ecb71a6949e58cadecc`。root 全文读并独立核了四次分划多项式、全处未歧、原曲线无有理三同源的二下降校验、负 Frobenius 在模三的真实差迹及 Minkowski 常数。以下保留完整证明；源稿末尾关于局部三次单位的附加计算不属于本节界所需输入。


Let \(u,v\) be relatively prime positive integers prime to six, with \(u\ne v\). Write \(S=u^2-v^2,\ D=u^2+v^2,\ c=2uv/S\), and put
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad J=-432S^2/(uv)^2 .
\]
Suppose a rational non-CM elliptic curve of invariant \(J\) has an exceptional \(p>37\) of attained nonsplit-normalizer depth \(h\). Put \(F=\mathbf Q(\gamma)\), where \(\gamma^3=c\) is real. The following statements hold for every such \(p^h\). The character and the integer on the right are fixed by the original \(u,v\).
\[
 \begin{gathered}
 F(\sqrt{1+\gamma^2})/F\text{ is a nontrivial everywhere unramified quadratic extension},\\
 \mathfrak q\text{ negative for this extension},\quad q\mathbf Z=\mathfrak q\cap\mathbf Z
       \quad\Longrightarrow\quad 16q\ge p^{2h},\\
                  p^{2h}\le {128\over9\pi}\sqrt{|\operatorname{disc}F|}.
                                                        \tag{1}
 \end{gathered}
\]
In particular every prime ideal over any \(q<p^{2h}/16\) splits in this *specified* quadratic extension. This statement also holds for a prime ideal of residue degree two or three over \(q\). In (1) one can also bound \(p^{2h}\) by \((128\sqrt3/(3\pi))\prod_{\ell:\,3\nmid v_\ell(c)}\ell\). The small-prime conclusion uses ordinary ideal classes without a ray modulus. The comparison involves a single actual prime power at a time. [R2040](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) gives an effective bound on the product of *all* original depths with an additional logarithmic factor on this family. The original square-coefficient twist supplies the single-depth bound and the condition on every negative prime ideal. [R2106 and the two-contact certificate](../notes/2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md), [the marked full-depth comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

### The two blocks

In a true exceptional case \(J\) is not a rational cube. Indeed R2106 requires some \(\ell\ge5\) with \(3\nmid v_\ell S\), and at that prime \(v_\ell J=2v_\ell S\). Since \(J=-1728/c^2\), the field \(F\) is a pure cubic field of signature \((1,1)\), equal to \(\mathbf Q(\sqrt[3]J)\). By R2040 §1, the projective three-torsion of \(C\) gives a full \(S_4\) extension. The four roots of its three-division polynomial correspond to the four lines in \(C[3]\). After division by the leading coefficient this polynomial is
\[
 x^4-6S^2x^2+8DS^2x-3S^4 .
\]
For the partition into two blocks \(\{x_1,x_2\},\{x_3,x_4\}\) the sums of the two blocks are opposites. The three different squared sums \(y\) solve
\[
 y(y-6S^2)^2+12S^4y-64D^2S^4=0,\qquad
              (y-4S^2)^3=64S^4(D^2-S^2).
\]
Their real value is \(4S^2(1+\gamma^2)\). The stabilizer of this partition is \(D_8\); its sign on the two blocks is the character of \(F(\sqrt{1+\gamma^2})/F\). This sign is nontrivial on \(D_8\), so the extension is quadratic.

There is also an unconditional elementary check on the rational three-lines on this parametrized source. Set \(x=SX\) in the quartic. A rational root would satisfy
\[
     (u/v)^2={(X+1)^3(X-3)\over (X-1)^3(X+3)}.
\]
Values \(X=\pm1,\pm3,0\) give no root for the coprime nonzero \(u,v\) under consideration. Otherwise the equation gives \(Y^2=(X^2-1)(X^2-9)\). Set \(Z=2+12/(X-3),\ W=6Y/(X-3)^2\); then
\[
                         W^2=Z(Z+1)(Z+4).
\]
The 2-isogenous curve is \(W^2=Z^3-10Z^2+9Z\). In ordinary rational two-isogeny descent the square-class image for the first curve has order four: the only candidates are \(\pm1,\pm2\), and \(-1\) and \(2\) occur. For the second curve all nonzero coordinates are positive, and the class \(3\) would give \(N^2=3U^4-10U^2V^2+3V^4\) with coprime \(U,V\). Modulo 3 at least one of them is divisible by 3, then the right side has 3-adic valuation one. Thus the second image is trivial, giving rank \(0\) by the two-isogeny formula. Reduction at the good prime 5 injects rational torsion and gives eight points. The eight rational points are infinity, the three roots, and the four points with \(Z=2,-2\). They give only \(X=\pm1,\pm3,0,\infty\) on the smooth projective quartic. In particular the rational three-torsion in the comparison theorem belongs to the CM target. The source \(C\) itself has no rational three-isogeny.

### The ideal character has no bad finite prime

The square classes of \(1+\gamma^2\) and \(1+\gamma^{-2}\) coincide. At any odd prime where \(v(\gamma)\ne0\) one class has a representative in \(1+\mathfrak m\) and is a square. This treats all primes over the odd factors of \(uvS\), including three, since \(3\mid S\) and \(3\nmid uv\). At two use the valuation extending \(v_2(2)=1\). The actual dyadic table on this negative-square branch gives \(w=v_2 S\ge5\). Thus \(v_2(\gamma^{-2})=2(w-1)/3>2\), and Hensel's lemma again gives a square. At the real place \(1+\gamma^2>0\).

At any other prime \(\gamma\) is a unit. The norm of \(1+\gamma^2\) is \(1+c^2=(D/S)^2\), so at odd primes not dividing \(D\) the extension is unramified. If \(q\mid D\), then \(q\nmid6uvS\) and \(c^2=-1\bmod q\). The cubic \(X^3-c\) is separable at \(q\) and its root order is maximal there by its unit discriminant. A root with \(1+X^2=0\) necessarily equals \(-c\). Conversely this root indeed works. There is exactly one prime over \(q\) at which \(1+\gamma^2\) vanishes, it has residue degree one, and its valuation is \(2v_qD\) by the norm formula. The other valuations are zero. Even valuation suffices for the quadratic extension to be unramified at every prime over this odd \(q\). This proves the class-field assertion, and also proves actual splitting at all primes over \(6uvS\).

### Frobenius and the comparison curve

Let the ideal character of the quadratic extension be negative at \(\mathfrak q\mid q\), of residue degree \(f\). The previous section shows \(q\nmid6uvS\). The denominator congruences give \(p\mid S\), so \(q\ne p\). Since the discriminant of \(C\) is supported on \(6uvS\), the curve is good at \(q\) and the projective three-division field is unramified there. Choose an arithmetic Frobenius \(g\) of \(q\) compatible with \(\mathfrak q\). Then \(g^f\) stabilizes the selected partition and exchanges its two blocks. It fixes none of the four lines of \(C[3]\), so \(g\) cannot fix one either. In particular the characteristic polynomial of \(g\) on \(C[3]\) does not have 1 as a root.

The previous marked comparison gives a rational \(A:y^2=x^3+b^2\), of varying \(b\), with \(A[p^h]\simeq C[p^h]\), and with rational point \((0,b)\) of order three. The finite potentially good inertia on \(A\) at \(q\ge5\) has order prime to \(p\); since its action on \(A[p^h]\) is trivial, \(A\) also has good reduction. Its characteristic polynomial at \(q\) has a root 1 modulo 3. Both curves have determinant \(q\) there. Consequently their integer traces differ modulo 3, while their difference is a multiple of \(p^h\). Hasse's bound gives \(p^h\le4\sqrt q\).

Take any ordinary ideal class on which the quadratic character is negative. Minkowski's ideal class bound gives an integral representative of norm \(\le (4/\pi)3!/3^3\sqrt{|\operatorname{disc}F|}\). It has a negative prime factor. Combining this with the preceding bound proves (1). For the stated radical version, write \(F=\mathbf Q(\sqrt[3]{m n^2})\) for coprime positive squarefree \(m,n\), absorbing signs and rational cubes and using all primes, including 2 and 3. The integral lattice with basis \(1,\sqrt[3]{mn^2},(\sqrt[3]{mn^2})^2/n\) has discriminant \(-27(mn)^2\); the field discriminant divides it. This proves the asserted upper bound without a discriminant congruence case distinction.




## 7. 应用补充：原曲线真逆 Selmer 类、全部端点与共用小次域

2026-12-07，Astra-serre-272e3495-20261206。**已证明。** 继续同一原模型、同一最高层 \(P=p^h\) 和同一实际 CM 比较；本节假定两条二分域匹配。写 \(W\in\{U,V\}\)、\(a=S/W^2\)、\(\sigma=-1,+1\) 分别对应 \(W=U,V\)，并置 \(d=\sigma uv\)。任意端点都有
\[
 B_d:y^2=x^3+d^3a^2,\qquad
 Q_d=(-d,2(uv)^2/W),\qquad B_d[P]\simeq C^{(d)}[P].
\]
这个非挠有理点的真实 Kummer 类反向进入 \(\operatorname{Sel}_P(C^{(d)}/\mathbf Q)\)。每个极点的局部像均为零：原奇赋值给 \(I_0^*\) 与全部 \(P\) 可除，偶赋值给好约化中的二挠点；其余位的好模型与 \(p\) 处小分歧有限平坦比较完整支付。

设 \(s=v_pS\)、\(D_{\rm odd}=\operatorname{sf}(uv)\)。全部原端点的真实极点同余给 \(s\ge2h\)。当 \(p\nmid W\) 时该类的局部阶精确为 \(p^{\max(0,h-\lfloor(s-1)/3\rfloor)}\)，在 \(2h\le s\le3h\) 恰非零；当 \(p\mid W\) 时其局部像恒零。全局阶仍有
\[
 \#\langle[Q_d]\rangle\gg
 P\sqrt{\log(2R D_{\rm odd})/\log(2H)}.
\]
这不把 \(p\) 处局部零误作全局零。平方端点时退成固定正/负号，且总有 \(p\mid V,p\nmid U\)；负号类在原曲线的 \(\mathbf Q(i)\) 上为负本征分量。

平方端点还给同一曲线 \(B:y^2=x^3+8UV^2\) 上两个实际独立点 \(Q_+=(-2V,4V\sqrt v)\)、\(Q_-=(2V,4V\sqrt u)\)。统一固定 Lattès 高度估计直接证明其 Gram 矩阵正定；它们生成的模 \(P\) 子群大小 \(\gg P^2\log(2R)/\log(2H)\)。在明确的全部极点非裂条件下反向进入 \(C^{(2U)}(\mathbf Q)\) 的 Selmer；一般情况则在一个依极点集合而变的循环 \(P\) 次域上消去所有极点局部类。另一选择是仅依 \(P\) 的固定除点域，次数至多 \(P^2\)。去掉二次/六次扭后，原 \(C\) 的总域次数分别至多 \(2P,6P\)，或 \(2P^2,6P^2\)。两种域的量词不同，均证明全局限制注入。每侧极点上固定点 \((2,4)\in(y^2=x^3+8)\) 的实际模 \(P\) 阶还给两个阶数之积的无高度下界。

这里是在同一原曲线的明确扭和扩域上的真 Selmer 类，不以非零 Selmer 直接推 Mordell–Weil 秩；仅辅助 \(B\) 的两个显点给其自身秩至少二和解析阶至少二。若要排原异常，仍须一个实际秩、\(\Sha\) 或局部值的反向限制。

两份完整冻结源：
[全端点单点逆向](../notes/2026-12-07-a-rational-point-and-the-inverse-selmer-map-on-the-matched-negative-square-line.md)，commit `8a9192524fddcd46f606f50406e162187741aaca`，blob `b21f1fa942926e4e4dbb7281032c3833cd9d109a`；
[两个 Mordell 点与共用除点域](../notes/2026-12-07-two-independent-mordell-sections-and-the-fixed-pole-division-point.md)，commit `3aee5298cb8e3310c701300aa2f27cb7cfa64ca6`，blob `df166412281a941172c6c21ae77c5590105a183d`。root 全文核两源，分别复核 \(I_0^*\)、小分歧有限平坦下降、形式对数实际深度、固定倍点映射的 gcd 和 Gram 常数、循环 \(P\) 次域的同一剩余次数、全局惯性无不变量与额外六次域的正确先后顺序。Bennett–Skinner Theorem 1.1 的 \(C=2\) 原刊用于 \(2U\) 非平方，见[原刊第 24 页](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EE8F7CB50159F52DE5CCA7350CD8936C/S0008414X0003162Xa.pdf/ternary-diophantine-equations-via-galois-representations-and-modular-forms.pdf#page=2)。没有重新扩扫原 \(p\)。

### 完整证明

Take the original non-CM negative-square family with coprime distinct positive \(u,v\) prime to \(6\), \(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2\), and \(J=-432S^2/(uv)^2\). Use the representative \(C:y^2=x^3-3S^2x+2DS^2\). Suppose \(P=p^h,\ p>37\), is a genuine original exceptional level in the nonsplit normalizer. Thus \(p\equiv2\bmod3,\ p\nmid uv,\ s=v_p S\ge2h\); \(u\) and \(v\) are \(P\)th powers. Write \(A_b:y^2=x^3+b^2\) for the rational cubic twist with the actual \(\mathbf Q\)-isomorphism \(C[P]\simeq A_b[P]\), choosing \(b>0\) cube-free. We use that very isomorphism and its quadratic twists. For a different initial quadratic form of \(C\), transport the final Selmer assertions by the corresponding quadratic twist.

We first give the fixed-sign form when \(uv\) is a square, so both \(u,v\) are squares. The last section gives the rational point and its exact local order for arbitrary endpoints, together with the additional square-free contribution to the height bound. Assume also that the two actual two-division splitting fields of \(C\) and \(A_b\) coincide. Let \(t=U/V,\ z^3=t,\ F=\mathbf Q(z)\). The two matched alternatives give a single \(W\in\{U,V\}\) with
\[
 [b]=[a],\qquad a=S/W^2,\qquad d^3=b/a\quad(d\in\mathbf Q^\times).
\]
Here and below brackets in this displayed formula mean modulo rational cubes. The [matched-line analysis](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) gives \(3\mid v_p W,\ v_2W\equiv1\bmod3\). In particular \(W=U\) if \(w=v_2S\not\equiv2\bmod3\), since \(v_2U=1,\ v_2V=w-1\). The [two linear contacts](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) each have a prime \(q\ge5\) with \(3\nmid v_q S\); equivalently one may use the two-factor result at commit 02cbe19ac158d1162899297a3d8303fe39972c8a. In particular \(a\) is not a rational cube. Put
\[
 R=\prod_{q\ge5,\ 3\nmid v_qS}q,\qquad H=\max(u,v),\qquad
 \sigma=\begin{cases}+1&W=V,\\-1&W=U.\end{cases}
\]

### The original two-descent class is a Mordell–Weil class on a specified sign

On \(E_{\sigma,a}:y^2=x^3+\sigma a^2\) take the **rational** point
\[
  Q=(-\sigma,\;2\sqrt{uv}/W).
\]
Indeed \(\sigma(a^2-1)=4uv/W^2\). Multiplication of coordinates by \(d^2,d^3\) identifies this curve with \(A_b^{(\sigma)}\). Thus the point for \(W=U\) lives on the negative quadratic twist. In the same cubic field \(F\) the real two-root of \(E_{\sigma,a}\) is \(-z^2\) for \(W=V\) and \(z^{-2}\) for \(W=U\). Under the usual two-descent the true class of \(Q\), in both cases, is
\[
 [z^2-1]=[\xi_+\xi_-]\quad\hbox{in }F^\times/F^{\times2},
 \qquad \xi_\pm=z^2\pm z+1.
\]
The identity follows from \((z^2-1)\xi_+\xi_-=t^2-1=4uv/V^2\), a rational square. The rational change of coordinates multiplies the descent value by a square. The [first escaping two-adic quotient, §§5–7](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) proves that \(\xi_+\xi_-\) is nontrivial and is the class of \(P_++P_-\) for \(P_+=(S,2vS),P_-=(-S,2uS)\) on \(C\). This also proves \(Q\) is nontorsion: \(E_{\sigma,a}\) has no rational two-torsion because \(a\) is not a cube, so all rational torsion is divisible by two. In the negative sign case the class previously put in \(\mathrm{Sel}_2(A_b)\) is consequently realized by a rational point on the negative twist, and by a point of \(A_b(\mathbf Q(i))\). If its image in \(\Sha(A_b)[2]\) is nonzero, restriction to \(\mathbf Q(i)\) kills it. This uses the natural two-torsion identification of the two quadratic twists (over \(\mathbf Q(i)\) the descent coordinates differ by squares).

### Inverse transport on the original rational curve

The global Kummer image of \(d^2,d^3\) times \(Q\) under the comparison
\[
 A_b^{(\sigma)}[P]\ \simeq\ C^{(\sigma)}[P]
\]
belongs to the actual group \(\mathrm{Sel}_P(C^{(\sigma)}/\mathbf Q)\). The order of the resulting class is exactly the order of the residue of \(Q\) in \(E_{\sigma,a}(\mathbf Q)/P\). The global cohomology isomorphism is invertible. Its preservation of this point's local conditions needs the following checks.

* At every pole \(q\mid uv\) we have \(q\ge5,\ q\ne p\), and \(W,a\) are \(q\)-units. In the good model \(E_{\sigma,a}\) the displayed point has reduction \((-\sigma,0)\), a two-torsion point. Since \(P\) is odd, that reduction is \(P\)-divisible; the smooth formal kernel is \(P\)-divisible as well. The entire Kummer class is therefore zero at \(q\), independent of the split sign of the original multiplicative curve.
* At all other finite \(q\ne p\), the two curves are potentially good. After a common extension of degree prime to \(p\) giving good reduction, both Kummer conditions are the unramified condition. Restriction and corestriction descend the assertion, since the Kummer subgroup is stable under corestriction. One may use the finite inertia extensions in the original two-point proof; equivalently the full three-torsion fields give good reduction at \(q\ne3,p\), and the four-torsion fields at \(3\), all of degrees prime to \(p>37\). The quadratic sign changes no such comparison.
* At \(p\) use the original small-ramification good models and the given \(P\)-torsion isomorphism. Over the common good field of ramification index \(e\le12<p-1\), full faithfulness of the finite-flat generic fiber gives the isomorphism of the finite-flat kernels. The local finite-flat Kummer conditions coincide, and descend through an extension of degree prime to \(p\). The sign quadratic character is unramified at the odd prime \(p\). These are the local conditions of [R2112's two-point comparison](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md), including the finite-flat argument. At the real place odd-order cohomology is zero.

When \(\sigma=-1\), restriction to \(\mathbf Q(i)\) identifies this class with a class in the **minus** eigenspace of \(\mathrm{Sel}_P(C/\mathbf Q(i))\). Restriction, corestriction and the idempotents \((1\pm\tau)/2\) give the usual eigenspace identifications since \(p\) is odd, including at the local Kummer images. Every class obtained by restricting the original rational classes of \(C\) is in the plus eigenspace.

### Its exact local order and a global lower bound with no bound on the pole set

If \(p\nmid W\), the order of the **local** Kummer class at \(p\) is
\[
                 p^{\max(0,h-\lfloor(s-1)/3\rfloor)}.
\]
If \(p\mid W\), it is \(p^{\max(0,h-(2s/3-1))}\), with \(3\mid s\). To see both statements, choose \(c^3=a\) and use \(X=x/c^2,\ Y=y/a\) on \(Y^2=X^3+\sigma\). Over \(\mathbf Q_p(c,\mu_3)\) the residual degree is at most two and \(e\le3\). The fixed \(j=0\) model has supersingular reduction, with numbers of points over \(\mathbf F_p,\mathbf F_{p^2}\) prime to \(p\). Every division of a formal point by \(p^k\) is therefore formal. Its formal logarithm and exponential are inverse isometries on the maximal ideal since \(e<p-1\). For a descended rational point the logarithm divided by \(c\) is rational; this follows from the differential under \((c^2X,c^3Y)\) and the identical formal descent action. Division of this logarithm by \(p^k\) therefore descends exactly when its valuation after division is positive.

If \(p\nmid W\) then \(v_p(a)=s,\ v_p(y(Q))=0\), and the good formal parameter \(-X/Y=-cx/y\) has depth \(s/3\). If \(p\mid W\), rescale already over \(\mathbf Q_p\), since \(3\mid s\) and its units are cubes. The reduced point is \((0,\pm\sqrt{\sigma})\); in the negative case \(p\mid u+v\) with \(u,v\) squares forces \(-1\) a local square. Lift this point by its exact rational three-torsion representative. At that section \(X\) is a uniformizer since \(2Y\) is a unit, so translation by the section gives exact depth \(v_p(X)=2s/3\). The torsion part is \(p^k\)-divisible for all \(k\). This proves the local formulas. In particular \(s\le3h,\ p\nmid W\) gives a nonzero original Selmer class, irrespective of the number of split multiplicative primes. In fact \(p\mid V\) and \(p\nmid U\) for **every** original \(p\) here. Write \(u=x^{2P}, v=y^{2P}\) with positive coprime integers \(x,y\). Each \(q\mid xy\) satisfies the original pole congruence \(q\equiv\chi_M(q)\bmod P\); multiplication gives \(x\equiv\pm1,\ y\equiv\pm1\bmod P\), and so \(u\equiv v\equiv1\bmod P\). Since \(p\mid x^2-y^2\), lifting the exponent gives \(s=v_p(V)=h+v_p(x^2-y^2)\ge2h\). For \(W=U\) the local class is therefore nonzero throughout \(2h\le s\le3h\), in all residue classes of \(p\); this is the only matched direction if \(w\not\equiv2\bmod3\). For \(W=V\) one has \(3\mid s\) as well. If \(h=1,2\), then \(s\ge3,6\) respectively; if \(h\ge3\), then \(2s/3-1\ge4h/3-1\ge h\). The local image in this second direction is always zero. Independently, \(3\mid V,\ 3\nmid U\) since the parameters are squares prime to three. The identity \(2D=U^2+V^2\) gives \([\sqrt{2D}]_3=[U]_3\) by \(1+(V/U)^2\in1+9\mathbf Z_3\); the matched choice \(W=V\) requires \([U/V]_3=1\) by the original three-adic comparison.

There are absolute effective constants in the global bound
\[
 \#\langle[Q]\rangle_{\mathrm{Sel}_P(C^{(\sigma)}/\mathbf Q)}
   \ \gg\ P\sqrt{\frac{\log(2R)}{\log(2H)}} .
\]
After the cubic scaling, any rational point of \(A_b^{(\sigma)}\) becomes a point on the fixed curve \(Y^2=X^3+\sigma\) with \(X^3=x^3/b^2\) rational. For each \(q\mid R\) its valuation is nonzero, since \(v_q b\not\equiv0\bmod3\). A nontorsion point has \(x\ne0\), and the height of this rational number is at least \(\tfrac12\log R\), by multiplying numerator and denominator in lowest terms. The canonical-height comparison on the two fixed curves gives \(\hat h\ge\tfrac1{12}\log R-O(1)\). There is an absolute effective positive gap for the remaining nontorsion points: the good-model coordinates have degree at most three; in bounded height enumerate the finitely many rational \(X^3\), and use duplication on the fixed curves. Thus every nontorsion rational preimage of \(Q\) has height \(\gg\log(2R)\). For \(Q\) itself, \(X^3=(-\sigma)^3/a^2\), so \(6\hat h(Q)=2h(a)+O(1)\ll\log(2H)\). Rational \(p\)-torsion is absent, for example by good inert reduction at a prime \(q\equiv2\bmod3\) with \(q+1\) prime to \(p\). If \(p^j\) divides \(Q\) in the rational Mordell–Weil lattice, comparison with the height of its preimage gives \(p^{2j}\ll\log(2H)/\log(2R)\). This proves the bound.

The new classes are on the stated sign of the actual comparison. Algebraic rank and the \(p\)-primary part of \(\Sha\) are alternative sources of a nonzero Selmer class. The support bound here concerns its order and imposes no finiteness assumption on \(\Sha\).

### A rational inverse class for arbitrary endpoints, with the odd pole valuations included

Return to arbitrary coprime positive \(u,v\) prime to six under the same attained level and matched-field hypotheses. Retain \(W,W',a,\sigma\), where \(W'\) denotes the other of \(U,V\); thus \(a=W'/W\), and set \(d=\sigma uv\). The actual quadratic twist to use is
\[
 B_d:\ y^2=x^3+d^3 a^2,\qquad
       Q_d=(-d,\,2(uv)^2/W),\qquad B_d[P]\simeq C^{(d)}[P].                  \tag{8}
\]
The last arrow uses \([a]=[b]\) and the original global isomorphism, twisted by the same rational quadratic character. Indeed \(d^3(a^2-1)=4(uv)^4/W^2\) in both choices of \(W\). When \(u,v\) are squares, dividing the two coordinates by \(uv\) and \((uv)^{3/2}\), respectively, recovers the previous fixed-sign point.

The two-descent value of \(Q_d\) in the matched field \(F=\mathbf Q(z),z^3=U/V\) is exactly \([\xi_+\xi_-]\). For \(W=V\), the real two-root of \(B_d\) is \(-d z^2\), giving \([uv(z^2-1)]\). For \(W=U\) the root is \(uv z^{-2}\), giving the same class after multiplication by \(z^2\). In both cases \((z^2-1)\xi_+\xi_-=4uv/V^2\). The [tangent proof for the original sum, §§5–7](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) applies to arbitrary endpoints prime to six and makes this class nontrivial. The curve has no rational point of order two, since \([a]\ne1\); hence its rational torsion is of odd order and divisible by two. This proves that \(Q_d\) is nontorsion.

The entire rational Kummer class of \(Q_d\) modulo \(P\) belongs under (8) to \(\mathrm{Sel}_P(C^{(d)}/\mathbf Q)\). At a pole \(q\mid uv\) put \(v_q(uv)=k\); then \(q\ge5,\ q\ne p\) and \(v_q(a)=v_q(W)=0\). If \(k=2m+1\), divide the coordinates by \(q^{2m},q^{3m}\) on \(B_d\). The resulting equation has constant term of valuation three, and is a ramified quadratic twist of a \(q\)-adically good curve of \(j=0\). It has type \(I_0^*\) in residue characteristic at least five. The rational component group has order at most four, the smooth connected special group is additive, and the formal kernel is pro-\(q\). Thus all of \(B_d(\mathbf Q_q)\) is \(P\)-divisible. If \(k=2m>0\), the same scaling yields good reduction. The two coordinates of \(Q_d\) then have valuations \(0,m>0\). Its reduction is a nonzero two-torsion point, which is \(P\)-divisible; the formal kernel is also \(P\)-divisible. This proves zero on the original side at every pole. Elsewhere away from \(p\) the common potentially good comparison and prime-to-\(p\) descent of the earlier proof apply, including \(2,3\). At \(p\), \(d\) is a unit, so its quadratic character is unramified. The same common good field of absolute ramification index at most \(12<p-1\) and degree prime to \(p\) gives the finite-flat comparison over \(\mathbf Q_p\). At the real place the local cohomology vanishes. If \(d\) is nonsquare, restriction further identifies the resulting class with a class in the minus part over the actual \(\mathbf Q(\sqrt d)\); it is independent of every plus class coming from \(\mathbf Q\) whenever it is nonzero.

The local order at \(p\) is
\[
 \begin{cases}
 p^{\max(0,h-\lfloor(s-1)/3\rfloor)}, &p\nmid W,\\
 1, &p\mid W .
 \end{cases}                                                               \tag{9}
\]
To verify the exact division indices, choose \(c^3=a\) and use \(X=x/c^2,Y=y/a\) on the good curve \(Y^2=X^3+d^3\). The previous formal logarithm argument holds since \(d\) is a unit, the good model is a unit twist with trace zero over \(\mathbf F_p\), and the common residue degree is at most two. When \(p\nmid W\), the formal parameter \(-X/Y=-cx/y\) of \(Q_d\) has depth \(s/3\), giving exactly \(\lfloor(s-1)/3\rfloor\) possible rational \(p\)-divisions. When \(p\mid W\), \(v_p(a)=-s\) and \(3\mid s\); the cube-root scaling is rational. Moreover \(d\) is a square in \(\mathbf Q_p\): for \(W=V\) we have \(u\equiv v\), and for \(W=U\) we have \(u\equiv-v\). The image of \(Q_d\) reduces to a nonzero rational three-point with \(X=0\). Its difference from the lift \((0,\pm\sqrt{d^3})\) has exact depth \(2s/3\) since \(X\) is a local parameter with unit derivative there. Hence the maximal rational \(p\)-division exponent is \(2s/3-1\).

For the last step in (9), write \(u=x^P,v=y^P\). The Tate congruences of the individual pole primes give \(x\equiv\chi_M(x)\), \(y\equiv\chi_M(y)\pmod P\). Thus \(p\mid x^2-y^2\) and \(s=h+v_p(x^2-y^2)\ge2h\) by lifting the exponent. If \(p\mid W\), for \(h=1,2\) we have \(s\ge3,6\); for \(h\ge3\), \(2s/3-1\ge4h/3-1\ge h\). In fact the same signs are \(x,y\bmod3\), so \(3\) and \(p\) divide the same one of \(U,V\) at all endpoints. At \(p\nmid W\) the rational inverse class is detected locally precisely in the range \(2h\le s\le3h\). Formula (9) describes the local image and makes no assertion that a globally nontrivial class stays nontrivial at \(p\).

Finally let \(D_{\mathrm{odd}}=\prod_{q\mid uv,\ v_q(uv)\ {\rm odd}}q\), the positive square-free kernel of \(uv\). At all endpoints there is an absolute effective lower bound
\[
 \#\langle[Q_d]\rangle_{\mathrm{Sel}_P(C^{(d)}/\mathbf Q)}
       \gg P\sqrt{\frac{\log(2R D_{\mathrm{odd}})}{\log(2H)}} .              \tag{10}
\]
For any rational nontorsion point \((x_0,y_0)\in B_d(\mathbf Q)\), put \(t_0=x_0^3/(d^3a^2)=m/n\) in lowest terms. Each \(q\mid R\) gives \(v_q(t_0)\ne0\) by the noncube valuation of \(a\). Each \(q\mid D_{\mathrm{odd}}\) gives \(v_q(1+t_0)\) odd since \(y_0^2=d^3a^2(1+t_0)\). These two lists are disjoint. Thus \(R D_{\mathrm{odd}}\mid\operatorname{rad}(|mn(m+n)|)\le2e^{3h(t_0)}\). The three integers in that product are nonzero for a nontorsion point: \(x_0=0\) gives a three-point and \(y_0=0\) a two-point. Pass to \(Y^2=X^3+1\) by a rational quadratic and a cubic scaling over a field of degree at most six, with \(X^3=t_0\). The fixed height comparison gives \(6\hat h=h(t_0)+O(1)\); the bounded-degree effective height gap supplies \(\hat h\gg\log(2R D_{\mathrm{odd}})\) also at small heights. At the displayed point \(t_0=-1/a^2\) so \(\hat h(Q_d)\ll\log(2H)\). If \(Q_d\) is \(p^j\)-divisible, its rational preimage has height \(p^{-2j}\hat h(Q_d)\). Rational torsion has no \(p\)-part, either by irreducibility of the original representation or by good inert reduction away from \(p\) of order prime to \(p\). The lower bound on any such preimage proves (10). This sharpens the order estimate using the original poles of odd valuation, including in the case that the local class at \(p\) vanishes.


### 两个独立点与共用域的完整证明

### 完整证明

Use the coprime distinct positive square parameters \(u=a^2,v=b^2\) prime to six, \(U=u+v,\ V=u-v,\ S=UV\). Let \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\), with the genuine exceptional nonsplit level \(P=p^h,\ p>37\), \(J=-432S^2/(uv)^2\). The denominator forces \(u,v\) to be \(P\)th powers, and therefore \(a,b\) are \(P\)th powers too. Assume that the two-division fields of \(C\) and the actual rational CM comparator \(A_{b_0}:y^2=x^3+b_0^2\) agree; \(b_0>0\) is cube-free. Thus, with \(t=U/V\) and \(z^3=t\), one of \([b_0]=[U/V]\), \([b_0]=[V/U]\) holds in \(\mathbf Q^\times/\mathbf Q^{\times3}\). Let \(W=V,U\) respectively. As in the [two linear factors result](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md), each of \(U,V\) has a prime \(q\ge5\) of nonzero exponent modulo three. Set
\[
 R=\prod_{q\ge5,\ 3\nmid v_q S}q,\qquad H=\max(u,v),\qquad
 L=\log\max(a,b)=\tfrac12\log H.
\]
Neither the argument for the two sections nor their independence requires the field matching. The match is needed to use the stated original comparison \(C[P]\simeq A_{b_0}[P]\).

### Two rational points give the individual two-division classes

Take the single rational curve and two rational points
\[
 B:y^2=x^3+8UV^2,\qquad Q_+=(-2V,4Vb),\quad Q_-=(2V,4Va).
\]
Indeed \(8V^2(U-V)=16vV^2\) and \(8V^2(U+V)=16uV^2\). In \(F=\mathbf Q(z)\) its real two-root is \(-2Vz\). The two descents of \(Q_+,Q_-\) are \(2V(z-1),2V(z+1)\). Their products with \(z^2+z+1,z^2-z+1\), respectively, are \(4v,4u\), both nonzero rational squares. Thus the [two individual classes](../notes/2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md) of the two points on \(C\) are now both actual Mordell–Weil classes of the same \(B\). The [single signed section](../notes/2026-12-07-a-rational-point-and-the-inverse-selmer-map-on-the-matched-negative-square-line.md) on \(A_{b_0}\) or its negative twist realizes their product. The independence of the two points on \(B\) proved next concerns the rational Mordell–Weil group; independence of their classes modulo two has the separate tests in the individual-classes note.

### An absolute lower bound for the height pairing

Scale over \(\overline{\mathbf Q}\) from \(B\) to \(E_1:Y^2=X^3+1\). In terms of the rational function \(\mathcal Z=X^3\), the duplication map is
\[
 F(a_0/b_0')=\frac{a_0(a_0-8b_0')^3}{64 b_0'(a_0+b_0')^3}.
\]
For a coprime pair, the gcd of the two entries divides \(2^6 3^6\). At 2 the numerator is odd unless \(a_0\) is even, in which case the denominator has valuation at most six. At 3 one has \((a_0-8b_0')-(a_0+b_0')=-9b_0'\); if the two factors are divisible by 3, the minimum of their valuations is at most two. There is no other common prime. Normalize \(b_0'\ge0\), and set \(H_0=\max(|a_0|,b_0')\). The larger raw entry lies in \([H_0^4/128,729 H_0^4]\). For the lower end, \(b_0'<H_0/16\) gives \(|a_0-8b_0'|\ge H_0/2\). If \(b_0'\ge H_0/16\) and \(|a_0+b_0'|\ge H_0/8\), use the denominator. Otherwise the two opposite-sign entries \(a_0,b_0'\) have magnitudes at least \(7H_0/8\) and the numerator suffices. The points at poles are interpreted projectively. Iteration gives
\[
 h(\mathcal Z)-5.21\ \le 6\widehat h\ \le h(\mathcal Z)+2.20 .
\]
Indeed \(-\log(128\cdot2^6 3^6)\le h(F)-4h\le\log729\), one sums the geometric tail \(1/3\), and \(h(X^3)=3h(X)\). The Néron–Tate normalization is \(2\widehat h=\lim 4^{-j}h(x(2^jQ))\).

The two individual values \(\mathcal Z=\pm V/U\) have height in \([2L-\log 2,2L]\) since \((U,V)=2\). The chord slope of \(Q_+,Q_-\) is \(a-b\), so the sum has \(x=(a-b)^2\) and
\[
 \mathcal Z(Q_++Q_-)=\frac{(a-b)^4}{8(a+b)^2(a^2+b^2)}.
\]
The gcd is a two-power at most 64: if \(4\mid a-b\) the denominator has valuation six, otherwise the numerator has valuation four. Thus its height lies in \([4L-\log8,4L+\log64]\). Consequently the two diagonal entries of six times the Néron–Tate pairing are at least \(2L-5.91\), and the absolute off-diagonal entry is less than \(9.2\). The actual \(P\)th powers \(a,b\) have \(L\ge41\log5\). This proves positive definiteness and **rank at least two** for every stated original input. In particular the Hasse–Weil function of \(B/\mathbf Q\) has vanishing order at least two at its center, by the analytic-rank-at-most-one theorem of Gross–Zagier and Kolyvagin for modular elliptic curves. For \(W=U\) this is a necessary double zero of the actual \(A_{b_0}^{(2U)}\).

Every nontorsion rational \(T\in B(\mathbf Q)\) has \(\widehat h(T)\gg\log(2R)\), with an absolute effective constant. Indeed \(\mathcal Z(T)=x(T)^3/(8UV^2)\) has nonzero valuation at each \(q\mid R\), hence \(h(\mathcal Z)\ge\tfrac12\log R\). For bounded \(R\) use the explicit displayed comparison and a uniform positive gap: for bounded rational \(\mathcal Z\) height there are only finitely many possible values, and all are on the same fixed rational Lattès map. The gap can be computed by enumerating values of bounded height and iterating until they either repeat or leave the height bound. The product of successive minima in the saturated rank-two Mordell–Weil lattice is therefore \(\gg\log(2R)\), whereas the two displayed vectors have covolume \(O(\log(2H))\) by their diagonal heights. There is no rational \(p\)-torsion, for instance by good reduction at a prime \(q\equiv2\bmod3\) with \(p\nmid q+1\). Thus their subgroup in \(B(\mathbf Q)/P\) has order
\[
                  \gg P^2\,\frac{\log(2R)}{\log(2H)}.                 \tag{1}
\]
This expresses the saturation loss even when the right hand side is less than two.

### Two pole specializations and transport to the original curve

For \(W=U\), write \(b_0=(V/U)d^3\). Since \((2U)^3 b_0^2=8UV^2 d^6\), one has \(B\simeq A_{b_0}^{(2U)}\) over \(\mathbf Q\). Twisting the **same** original isomorphism gives \(B[P]\simeq C^{(2U)}[P]\). In the other case, if \(b_0=(U/V)d^3\), adjoin a sixth root of \(8UV^2/b_0^2\); the resulting field of degree at most six gives \(B\simeq A_{b_0}\).

At \(q\mid u\), \(q\ge5\) and \(U=v,\ V=-v\) in the residue field. The unit change \(x=vX,\ y=vbY\) identifies the good reduction of \(B\) with \(E_8:Y^2=X^3+8\); \(Q_+,Q_-\) specialize to \((2,-4),(-2,0)\). At \(q\mid v\), use \(x=uX,\ y=uaY\), and the two specialize to \((-2,0),(2,4)\). In particular the same single point \(R_8=(2,4)\in E_8(\mathbf Q)\) serves at every pole.

* **A rational conclusion when \(W=U\).** If every \(q\mid uv\) has \((6/q)=-1\), the two global classes of \(B\) belong, after comparison, to \(\mathrm{Sel}_P(C^{(2U)}/\mathbf Q)\), with the bound (1). Indeed the reduced cubic for \(C\) has its double root at the nonvanishing square among \(u^2,v^2\); the original split sign is \((3/q)\). The twist \(2U\) has local sign \((2/q)\) since \(u,v\) are squares. Thus the twisted multiplicative curve is nonsplit at all poles and its rational component group has order at most two. Its unramified \(P\)-torsion module has unramified Kummer condition, as does the good \(B\). Explicitly, the identity torus over the unramified integers is smooth, multiplication by \(P\) is étale, and its rational component index is prime to \(p\); counting the unramified condition by \(\#C^{(2U)}(\mathbf Q_q)[P]\) proves equality. At the other places use the potential-good and finite-flat arguments below. The field \(\mathbf Q(\sqrt{2U})\) is genuinely quadratic here. Otherwise \(U=2c^2\), whereas \(u=x^p,v=y^p\) are distinct coprime odd positive powers, contrary to [Bennett–Skinner, Theorem 1.1, \(C=2\)](https://doi.org/10.4153/CJM-2004-002-2). Restriction therefore realizes this subgroup in the minus eigenspace on the original \(C\) over that quadratic field, independent of its rational plus eigenspace.
* **Arbitrary pole signs.** Fix one geometric division point \(R'\) with \([P]R'=R_8\) on \(E_8\), and its coordinate field \(H_P=\mathbf Q(R')\). The finite fiber has \(P^2\) geometric points, hence \([H_P:\mathbf Q]\le P^2\). It depends only on \(P\) and the one fixed choice. At every place above every \(q\mid uv\), reduction of this very same \(R'\) divides \(R_8\); the two-torsion specialization is also \(P\)-divisible. Lifting through the formal kernel, both \(Q_+,Q_-\) are in \(P B((H_P)_w)\). The classes vanish there. There is no need to choose different division fields for different poles.

To check global injectivity in the second assertion, let \(H_P'\) be the normal closure. It is contained in the splitting field of \([P]^{-1}R_8\), unramified outside \(6p\) by finite étaleness over the good integral model with its section. Choose an active \(q\ge5,\ q\ne p\), possible since there are at least two, on opposite linear factors. The valuation of \(8UV^2\) there is nonzero modulo three. The tame automorphism of order three on the \(j=0\) good reduction acts without fixed vectors on \(B[p]\) (its eigenvalues are primitive cube roots). All inertia there fixes \(H_P'\), whence \(B[P](H_P')=0\). Inflation–restriction makes \(H^1(\mathbf Q,B[P])\to H^1(H_P',B[P])\) injective, and also its factor through \(H_P\). Any extension of \(H_P\) of degree at most six preserves injectivity by corestriction.

For \(W=U\) the images now belong to \(\mathrm{Sel}_P(C^{(2U)}/H_P)\), or to \(\mathrm{Sel}_P(C/H_P(\sqrt{2U}))\); the latter has degree at most \(2P^2\) over \(\mathbf Q\). For \(W=V\), take the sixth-root field just specified and its compositum with \(H_P\). Its degree over \(\mathbf Q\) is at most \(6P^2\); both classes then belong to \(\mathrm{Sel}_P(C)\) over that field, with the same bound (1). To verify the nonpole local conditions in this last assertion, first compare over the sixth-root field **before** adjoining \(H_P\). At \(q\ne p\), common potential good reduction is obtained in degree prime to \(p\) and the comparison on the unramified Kummer images descends. At \(p\) the comparator \(C,A_{b_0}\) already has the finite-flat comparison over the original small-ramification good field in [R2112](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md). Over the sixth-root field one must still check that ramification is small. Its local extension at \(p\) is tame with index dividing six. The original good fields can be taken tamely ramified of index dividing twelve, so the composite still has index dividing twelve (the residue extension can first be made unramified). This is less than \(p-1\), and its degree can be taken prime to \(p\). The point of \(B\) there gives an actual point of \(A_{b_0}\); the prolonged full level \(P\) comparison carries the local finite-flat condition to that of \(C\). Only **after this step** restrict that Kummer image to the further field \(H_P\), where the ramification at \(p\) could be large. For \(W=U\) the same argument uses the quadratic twist \(2U\) of the original pair; its extra ramification index is at most two. Upon any subsequent extension of fields local Kummer images restrict to local Kummer images.

These are two distinguished Selmer classes and a lower bound for the order of their subgroup. The rational-point proof on \(B\) precedes the comparison, so it does not assert ranks of the original curve from its Selmer groups.

### A cyclic field of degree \(P\) if dependence on the pole support is allowed

There is also a cyclic degree-\(P\) field \(K/\mathbf Q\), depending on \(P\) and the set of poles, over which all rational points of \(B\) have the required pole condition simultaneously. The field \(H_P\) above retains the distinct advantage of being fixed by \(P\) alone.

For each \(q\mid uv\), the classes of these different \(q\) in \(\mathbf Q(\mu_P)^\times/\mathbf Q(\mu_P)^{\times P}\) are independent over \(\mathbf Z/P\): the valuation at a prime over each \(q\) detects its exponent since \(q\ne p\). In their common Kummer extension take an element over \(\mathbf Q(\mu_P)\) multiplying each \(P\)-root by the same primitive \(\zeta_P\). Chebotarev gives a rational prime \(\ell\) outside \(6pSUV\) in this conjugacy class. Then \(\ell\equiv1\bmod P\) and the \(P\)th power residue symbol of each \(q\) at any chosen prime over \(\ell\) is primitive. The property of having order \(P\) survives every conjugation. The unique degree-\(P\) subfield \(K\) of \(\mathbf Q(\mu_\ell)\) is therefore unramified and has residue degree \(P\) at **every** \(q\mid uv\).

At such a pole \(a_0=U/V\) is a local cube since \(a_0\equiv\pm1\bmod q,\ q\ge5\). The match gives \(A_{b_0}\simeq A_1\) there, and the reductions performed above identify \(B\) locally with \(E_8=A_1^{(2)}\) (the required unit sixth power lifts by Hensel). The Frobenius on \(B[P]\) squares to one: in the original outer case \(q\equiv-1\bmod P\), its trace is zero and its determinant \(q\); in the inner case \(q\equiv1\bmod P\), the nonsplit Cartan element preserves the actual primitive Tate line with eigenvalue \(\pm1\), hence is scalar \(\pm1\). For the latter assertion represent \(C[P]\) as the unramified quadratic ring modulo \(P\); a primitive vector is a unit, so any Cartan scalar having this eigenvalue on that vector equals it in the ring. The quadratic twist leaves the square of Frobenius unchanged. On the unramified local cohomology \(B[P]/(\mathrm{Fr}-1)\), restriction to the degree-\(P\) residue extension is the sum \(1+\mathrm{Fr}+\cdots+\mathrm{Fr}^{P-1}\). Its source is the plus eigenspace (as \(2\) is invertible), and the sum is zero on that eigenspace. This kills **every** local rational Kummer class of the good \(B\) at every pole. At an auxiliary sixth-root field above \(q\), its residue degree is prime to \(p\), and the degree-\(P\) unramified extension still kills the restricted class. The extension \(K\) ramifies only at \(\ell\), where the original curves are good. At \(p\) the small-ramification comparison precedes restriction, as above.

The previously chosen active prime \(q\ge5,\ q\ne p,\ell\) shows \(B[P](K)=0\) by its order-three inertia, so restriction on global \(H^1\) is injective. Thus one obtains the order bound (1) on \(C^{(2U)}\) over a cyclic degree-\(P\) field when \(W=U\), and on \(C\) over fields of degree at most \(2P\) and \(6P\) in the two directions respectively. In fact these maps preserve the orders of the full subgroup \(B(\mathbf Q)/P\).

The two specializations also give an independent lower bound free of heights. Let \(m_u\) be the maximum, over \(q\mid u\), of the order of \(R_8\) in \(E_8(\mathbf F_q)/P E_8(\mathbf F_q)\), with maximum one for an empty set; define \(m_v\) in the same way. Reduction gives \(\#\langle Q_+,Q_-\rangle\ge m_u m_v\) modulo \(P\): the two selected primes see opposite coordinates, and each remaining coordinate specializes to a two-torsion point. Thus if both maxima are \(P\), the two sections retain the entire group \((\mathbf Z/P)^2\) under each applicable inverse transport above. This assertion uses their reductions before passing to the extension and the already established injectivity on the rational Kummer classes.


## 应用补充：同一严格极点的基本 Heegner 点与全层正交

完整证明见同母附页[严格Heegner与固定CM消费者](R2112-heegner-strict-pole-consumers.md)。上述真实逆类的全局阶直接强迫原扭上基本Heegner点的全局反不变部分与各严格极点的可除性；固定四CM靶的基本点指数给真实Sha消杀及全P局部正交消费者。最后的奇偶计算还给临界r+t=2/3时原曲线的Selmer corank与Sha有限商；不以corank三冒充真秩三。原正文全部点、饱和秩与二/三下降证明保留。


## Further full-depth test at the other original contact

See [the fixed Gaussian point supplement](R2112-fixed-gaussian-point-at-the-other-contact.md) for the complete proof at every q≥5 dividing D. It uses the two actual marked points on this same C, retains the complete original P=p^h, and compares them with the p-local row. Inert Gaussian p gives two equal local elementary divisors; split p uses the two true idempotents. The fixed point is p-primitive for all p>37 and its Kummer translations remain available after any prescribed finite abelian CM splitting conditions. These are necessary tests on the original divisor D; they do not assert a chosen Chebotarev prime belongs to it. The old single-pole 2+sqrt(3) row is only combined at full depth, not recounted.


## 应用补充：同一水平弦的两满阶类与第三严格方向

完整证明见[双弦附页](R2112-two-sides-of-one-horizontal-chord.md)。原d=2D+S(l³+l⁻³)的两相反M角色通过有理CM三同源进入同一靶；任指定真pole可令两类均满P并独立。负根号纤维有第三满P类，可在原q（惰M时并在p）严格局部零。generic曲线rank0及全部几何Sha不变量恰两槽，但有理特化可能高corank或Sha非零，须另付反向输入。两个固定弦给6/2实单位局部测试；原所有先前正文与附页保持。


## 应用补充：算术Brauer代表、局部评价与水平Sha

完整证明见[算术Brauer与水平Sha附页](R2112-arithmetic-brauer-evaluation-and-horizontal-sha.md)。两同余槽都提升为算术Brauer类，原各极点评价及其余处零已完整计算；同一局部扭有Selmer满/零定位的两种无穷纤维族。该等平凡函数域族的水平Sha在全部素数ℓ>37均零，即使不先假定原标记。几何Sha不变量与实际曲面Brauer类不因此消失；逆推原异常点仍须补同一全球d的真实点或Selmer非零定位。
