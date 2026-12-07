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
