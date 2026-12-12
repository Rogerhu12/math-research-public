# R2402 — The optimal simultaneous unramified local degree of one small point representing classes at many study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-optimal-simultaneous-unramified-local-degree-of-one-small-point-representing-classes-at-many-study-primes.md)。以下保留全部证明正文。

# The optimal simultaneous unramified local degree of one small point representing classes at many study primes

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. For a product $n$ of powers of sufficiently large good split study primes, a single usual lift $y\in\operatorname{Sel}_n(E/\mathbf Q)$ specifies its entire finite list of primary lifts by Chinese remaindering. Use any one of the following actual coverings $\pi:C\to E$ and degrees $d$.

| $k$ | covering degree $a$ | degree $d$ of one point field | represented lift |
| --- | --- | --- | --- |
| $\mathbf Q$ | $n^2$ | $n$ | full multiplication lift $y$ |
| $\mathbf Q$ | $n^2$ | $n^2$ | full multiplication lift $y$ |
| $K$ | $n$ | $n$ | the projected one-sided CM isogeny lift |

In the last row write $\alpha\bar\alpha=n$ and take the $[\bar\alpha]$-cover with class $[\alpha]\operatorname{pr}_{\bar\alpha}(y|_K)$. There is a nontorsion point $Q$ representing the indicated lift over its own field $D=k(Q)$, with $[D:k]=d$, normal closure $M/k$ of group $S_d$, and
$$
             \frac{\widehat h(Q)}a\ll_E\frac{\log(2d)}d,\qquad
                       \log\operatorname{rd}(D)\ll_E\log(2d).
                                                               \tag{1}
$$
The following simultaneous local information can be imposed on this **same** point.

* For arbitrary $n$, the normal closure $M$ is unramified at all $v\mid n$. Its residue degree there can be taken to be the least power of two $F_v$ with $q_v^{F_v}\ge 8d$, where $q_v$ is the residue cardinality. In particular it has order prime to every study prime and is $O(1+\log d/\log q_v)$.
* For $t$ distinct study primes in $[X,(1+1/t)X]$, take $n$ to be their squarefree product. Write $d=n^j$, $j=1$ or $2$. If $X/t$ is sufficiently large, at **every** $v\mid n$ the same local normal residue degree can be taken to be exactly $jt$. All the constants in (1) remain independent of $t,X,y$. Conversely, for any point field on the indicated covering with $k(P)=D$, $\pi(P)=Q$, degree $d=n^j$ and $\widehat h(Q)/a\le C\log(2d)/d$, if its normal closure is unramified at one of those places, its residue degree there must be at least $jt$, for $X/t$ sufficiently large in terms of $C$. Thus the same point achieves the least possible unramified local degree at every marked place.

For each $t$ such packets exist with $X$ arbitrarily large by the prime number theorem for split primes in a fixed relative-length interval. Allowing $X$ to depend on $t$ gives packets of unbounded cardinality. Both assertions include any choice of actual usual classes, with no primitivity condition. One may independently add the [sharp cubic inertia condition at five](../notes/2026-12-12-sharp-cubic-inertia-at-five-for-small-point-fields-on-the-actual-selmer-coverings.md).

## A sum of local height requirements for a single point

Suppose $C$ is any locally soluble isogeny covering in the table and $P$ has degree $d$, not necessarily with symmetric normal closure. Let $\mathcal S$ be a finite set of unramified good places of $k/\mathbf Q$ with residue characteristics $\ell_v$, such that the normal closure of $k(P)/k$ is locally contained in the unramified extension of degree $f_v$ at $v$. Put $N_v=\#E(\mathbf F_{q_v^{f_v}})$ and $\omega_v=[k_v:\mathbf Q_{\ell_v}]/[k:\mathbf Q]$. Then
$$
 \sum_{v\in\mathcal S}\omega_v\log\ell_v
       \sum_{h\ge0}
        \left(\frac1{N_v q_v^{f_vh}}-\frac1d\right)_+
 \ \le\ 4\frac{\widehat h(\pi P)}a+
                  \frac{\tfrac12\log d+16/5}{d}.                   \tag{2}
$$
Here $(b)_+=\max(b,0)$. To prove it, use an origin above $O$ over $\bar k$. All $d$ conjugates of $P$ give distinct geometric points of $E$ of height $\widehat h(\pi P)/a$. Their ordered multiset of differences is invariant under the ground Galois group, because changing the origin translates the whole set. As in [the twisted discrepancy argument](../notes/2026-12-12-sharp-cubic-inertia-at-five-for-small-point-fields-on-the-actual-selmer-coverings.md), all places above a given $v$ give the same normalized local pair energy, and Baker–Petsche Theorem 8 bounds their global weighted sum by the right side. At $v$ use any local rational origin of $C$. Each point is then over the indicated unramified field. Its reduction modulo $\ell_v^{h+1}$ has at most $N_v q_v^{f_v h}$ possible values by smoothness. Cauchy–Schwarz gives at least $(d^2/(N_vq_v^{f_vh})-d)_+$ ordered off-diagonal pairs agreeing at that level. Summing over levels counts their formal intersection valuations, hence proves (2).

[M. Baker and C. Petsche, *Global discrepancy and small points on elliptic curves*, §§3–4, Theorem 8.](https://arxiv.org/pdf/math/0507228)

In the interval assertion $q_v=p$ for both ground fields. If $f_v\le jt-1$, then the Weil bound gives
$$
 \frac d{N_v}\ge\frac{X^{jt}}{4((1+1/t)X)^{jt-1}}
                    \ge\frac X{4e^j}.
$$
The $h=0$ term of (2), after multiplication by $d$, is at least $\frac12\log X\,(X/(4e^j)-1)$. The upper bound is $O_C(t\log(2X))$. This proves the claimed obstruction at each marked place. Formula (2) retains the sum when the places are unbalanced or their local degrees are specified separately.

## Covering lattices and reduction at the study primes

[The symmetric point field construction](../notes/2026-12-12-full-symmetric-point-fields-of-prescribed-degree-and-polynomial-root-discriminant-for-every-usual-selmer-lift.md) supplies a degree-$d$ line $\mathcal L$ on the actual covering and an integral section lattice $V$ over the original ground field. Its generic fiber is the full space of sections. After a fixed everywhere-good extension its integral lattice is contained between the base-changed $V$ and a fixed integer denominator times that lattice. Away from that fixed integer and the discriminant of the auxiliary extension, ordinary finite étale descent identifies the localized lattice with the full smooth-model section lattice, also at study primes dividing $n$. The integral torsor is smooth: at a good place the usual class extends by the flat Kummer construction, and the resulting torsor under the good elliptic scheme is smooth. Alternatively local solubility and properness give an integral local origin. These facts do not require $\pi$ to be étale on the special fiber.

For any prescribed coset of $bV$ there is a section of archimedean $L^2$ norm at most $C_E b d^{3/4}$. Surjectivity onto special-fiber sections and into finite thickenings follows from vanishing of $H^1$ for positive degree on the genus-one fibers. Include the three fixed auxiliary local conditions of the cited construction, taking the study primes outside their finite support. They force an irreducible zero divisor of degree $d$, the group $S_d$, distinct $\pi$-images and $k(P)=k(\pi P)$. Its nontorsion point $Q=\pi P$ represents the specified actual lift. Their height and relative different estimates give
$$
  \frac{\widehat h(Q)}a\ll_E\frac{\log(2d)+\log b}{d},
       \qquad \log\operatorname{rd}(D)\ll_E\log(2d)+\log b.         \tag{3}
$$
It is enough to arrange all new prescriptions using a fixed power of $\prod_{p\mid n}p$. An integer modulus works at both places over a split prime of $K$, and the two local prescriptions can be chosen independently.

## Reduced divisors with a prescribed power-of-two residue degree

Use an origin on the residual elliptic curve over $\mathbf F_q$, and write $S$ for the required sum of the geometric zeros, that is, the degree-$d$ line class relative to $d[O]$. Put $f=F_v$, so $q^f\ge8d$. For sufficiently large study primes and $d$ in the table we have $f\le d$. In fact $q=p\mid n$ and $d\ge n\ge p$, hence $f\ge2$. Write $d=Hf+r$, $0\le r<f$. For each binary digit of $r$ that occurs choose one closed point of degree equal to its power of two. All these degrees divide $f$ and are strictly smaller than $f$. Such points exist over sufficiently large $\mathbf F_q$: the Weil estimate for the specified extension dominates the sum of counts over the proper divisor subfields, already for degree two. Let the total Frobenius trace of this part be $S_0$.

Reserve one degree-$f$ orbit of trace $S-S_0$ when $H$ is odd. For even $H$ reserve two distinct orbits with traces summing to $S-S_0$. The trace $E(\mathbf F_{q^f})\to E(\mathbf F_q)$ is surjective, by $\operatorname{Fr}^f-1=(\operatorname{Fr}-1)\operatorname{Tr}_f$ and the surjectivity of a nonzero isogeny on geometric points. Every trace fiber has $\gg q^{f-1}$ elements. For $f\ge3$ the count over proper divisor subfields is $O(fq^{f/2})$, smaller uniformly for large $q$. For $f=2$ each fiber contains at most four points of degree one, by $2x=S'$. Hence there are many exact-degree choices even after one orbit has been used.

Choose the remaining orbits in distinct pairs $\mathcal O,-\mathcal O$, avoiding the reserved ones and their negatives. The self-negative exact-degree points number $O(1+q^{f/2})$: apart from two-torsion, Frobenius carrying a point to its negative must have index $f/2$ in its degree-$f$ orbit, and the kernel of $\operatorname{Fr}^{f/2}+1$ has size at most $(q^{f/4}+1)^2$. The supply of all exact-degree points is $q^f-O(fq^{f/2})$, more than enough for the requested $d$ for all sufficiently large $q$. The resulting divisor is reduced, in the right line class, and has at least one degree-$f$ component, with every degree dividing $f$. Its section may be prescribed modulo $p$; Hensel lifting gives precisely the asserted unramified local normal degree. Thus (3) proves the general power-of-two assertion.

## Bounded local multiplicity reaches the optimal integer

In the interval case put $f=jt$, also when $f$ is not a power of two. For $X/t$ sufficiently large one has $f<q/2$, $d\ge f$, and
$$
                            d\le e^j q^f\le e^2 q^f.
$$
Write again $d=Hf+r$. This time choose $r$ distinct rational residual points for the remainder, possible since $r<f$ and $\#E(\mathbf F_q)\ge(\sqrt q-1)^2$. Lift them to $k_v$ immediately. Choose the one or two reserved degree-$f$ orbits to give the required remaining trace modulo $p$, as before. For $f=1$ there is no remainder and a final rational point or two distinct rational points with prescribed sum suffice; in the two-point case avoid the at most four coincident choices. Select only paired orbits disjoint from the reserved orbits and their negatives. When choosing degree-one orbits also omit the fixed two-torsion points. For all large $q$ there are enough pairs if each orbit may be used with multiplicity at most $B_0=32$: after discarding lower-degree, self-negative and reserved points there remain at least $q^f/2$ geometric points for the paired part, and $32q^f/2>d$. Assign the same multiplicity to a pair and its negative. This realizes the required even number $H-1$ or $H-2$ of remaining orbits, with each residual point used at most $32$ times.

For precision, this residual divisor lifts to a reduced generic divisor over the unramified extension $L/k_v$ of degree $f$, with all geometric points rational over $L$. Choose a $k_v$-origin of the good torsor and identify the section line with its degree and a sum $S'\in E(k_v)$. In each chosen positive orbit lift one point in $E(L)$. For its repetitions choose distinct tangent parameters modulo $p^2$ in its residue disk. Extend by Frobenius and use the negatives of these lifts for the paired negative orbit. The total paired trace is zero. Lift the one or two reserved orbits; if needed correct one of them in the formal group so that the total trace equals $S'$ exactly. The correction belongs to $E_1(k_v)$, and since $f<q=p$ it is the $[f]$-multiple of a point in $E_1(k_v)$. Adding that point to a reserved lift adds the required trace, leaving its residue untouched. This also covers $f=1$. The resulting divisor is $k_v$-rational with the exact line class, thus is the zero divisor of a $k_v$-section. Normalize the section to have minimum vertical valuation zero on the smooth model. All sections involved here are on the original smooth model at $p$.

In each geometric residue disk with $b'\le B_0$ roots, each pair of distinct roots has parameter difference of valuation exactly one if $b'>1$. For a local frame and a smooth integral parameter, Weierstrass preparation gives derivative valuation $b'-1$ at each root. A change by $p^{2B_0+1}$ times an integral section therefore preserves the full unramified splitting by Hensel's lemma, with one root in a disjoint smaller ball about each old root. Frobenius on the new roots has exactly the same orbits: the balls are Frobenius-equivariant, the roots lie in $L$, and their distinct residual or first-order labels distinguish them. At least one original orbit has degree $f$; for $f=1$ all roots are already rational. This gives local normal residue degree exactly $f$.

At all the marked places these prescriptions together cost only $(\prod_{p\mid n}p)^{65}$ in the modulus. Formula (3) gives (1) with absolute uniformity in $t$ and in the chosen lifts. The sharp bound in (2) depends on the local degree of a common point field. The construction attains that degree for arbitrary input classes, so the local height budget alone does not bound how many of the marked classes extend indefinitely in usual Selmer groups.