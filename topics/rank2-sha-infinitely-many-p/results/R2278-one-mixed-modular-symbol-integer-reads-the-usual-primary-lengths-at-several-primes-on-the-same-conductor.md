# R2278 — One mixed modular-symbol integer reads the usual primary lengths at several primes on the same conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md)。以下保留全部证明正文。

# One mixed modular-symbol integer reads the usual primary lengths at several primes on the same conductor

Let $E$ be the rank-two elliptic curve $389\mathrm a1$, with equation $y^2+y=x^3+x^2-2x$ and Mordell–Weil basis $P=(0,0)$ and $Q=(1,0)$. Put $h_p=\log_p\#\Sha(E/\mathbf Q)[p^\infty]$ when this group is finite and $h_p=\infty$ otherwise. An integer formed from the real modular symbols at a single conductor $qr$ determines the truncated $h_p$ simultaneously at any finite set of sufficiently large good ordinary non-anomalous primes. One can require $\gcd(q-1,r-1)=20m$ exactly, where $m$ is the product of the chosen prime powers, and that the same integer be nonzero modulo $5$. These ordered prime pairs have positive density. A weighted mean of the actual integers counts the ordinary study primes with finite whole primary group, including the possibility that the count is infinite.

The [single-prime-conductor result](../notes/2026-12-12-two-rank-two-twists-cover-every-primary-divisor-of-the-auxiliary-conductor-and-their-two-moments-come-from-level-24.md) uses Ota's order of vanishing and a pure quadratic coefficient. Here the two auxiliary primes satisfy stronger conditions. Their mixed coefficient generates a specific Fitting ideal at each prescribed precision, so its truncated valuation is determined in both directions. The input at $5$ is Chan-Ho Kim, Section 8, Example (1). [Curve and generators](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · [Kim, American Journal of Mathematics 148 (2026)](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kim.pdf)

## The integer and the two local conditions

For different good primes $q,r$ choose primitive roots $g_q,g_r$. For a unit $a\bmod qr$ let $i_\ell(a)\in[0,\ell-2]$ be its discrete logarithm to base $g_\ell$. Write $[a/(qr)]^+_E$ for the real part of $2\pi i\int_{i\infty}^{a/(qr)} f_E(z)\,dz$ divided by the real Néron period. Fix an integer $D_E>0$, prime to $5$, clearing the denominators at these cusps. Define
$$
 M(q,r)=D_E\sum_{a\in(\mathbf Z/qr)^\times}
             [a/(qr)]^+_E i_q(a)i_r(a)\in\mathbf Z.                 \tag{1}
$$
A common denominator exists by finite generation of relative modular homology and rationality of the normalized symbols. For clarity about $5$, all these cusps have denominators coprime to $389$ and belong to the cusp $0$ on $X_0(389)$. Their differences from $0$ give absolute cycles. The symbol at $0$ vanishes since $L(E,1)=0$ (a nonzero value would give rank zero). A real part of an integral period becomes a plus period after multiplication by two. The Manin constant of the optimal semistable curve is prime to $5$ as in Kim, Section 1.4.1. This gives $5$-integrality, also stated under residual surjectivity in Sakamoto, Section 1.1. A change of primitive root multiplies (1) by a unit modulo $\gcd(q-1,r-1)$ because the two logarithms are homomorphisms into cyclic groups.

Let $p>3$ have good ordinary reduction, full $p$-adic image, and $p\nmid D_E\#E(\mathbf F_p)\prod_{\ell\mid389}c_\ell$. For $e\ge1$ put $R=\mathbf Z/p^e$. Write $\mathcal C_{p,e}(q,r)$ for the following conditions, excluding $p=q,r$.

1. Both arithmetic Frobenius matrices on $E[p^e]$ are conjugate to $J=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ over $R$.
2. Reduction of $P,Q$ induces an isomorphism
$$
  E(\mathbf Q)/p^e\longrightarrow
           E(\mathbf F_q)/p^e\ \oplus\ E(\mathbf F_r)/p^e.            \tag{2}
$$

The first condition gives $\ell\equiv1\bmod p^e$ and $E(\mathbf F_\ell)[p^e]\simeq R$ for both auxiliaries. Thus both lie in Sakamoto's set $\mathcal P_{e,0}$, where the congruence is modulo $p^{\max(e,0+1)}$. Conversely, these two conditions on $\ell$ give the single Jordan class. The residual matrix is nontrivial unipotent, $\det(F-1)=0$ in $R$ since $p^e\mid\#E(\mathbf F_\ell)$, and $\det F=1$, so $(F-1)^2=0$. Choosing $v$ with $(F-1)v$ primitive gives the basis $((F-1)v,v)$. The two targets in (2) are free of rank one, so (2) can be checked modulo $p$.

## The modified Selmer group is the usual primary truncation

Let $S$ be the classical $p^e$-Selmer group. Write $S^{\rm rel}$ for the Selmer group allowing arbitrary local classes at $q,r$ and $S_0$ for the group imposing zero at both, keeping the classical conditions elsewhere. The Weil pairing identifies the classical structure with its dual. At the two good primes the finite local group is the unramified group $H^1_f=E(\mathbf F_\ell)/p^e$. Poitou–Tate for the inclusion of the strict structure into the classical structure gives
$$
 0\longrightarrow S_0\longrightarrow S
   \longrightarrow H^1_f(\mathbf Q_q,E[p^e])\oplus H^1_f(\mathbf Q_r,E[p^e])
   \longrightarrow (S^{\rm rel})^\vee
   \longrightarrow S^\vee\longrightarrow0.                          \tag{3}
$$
The rational points alone surject by (2), so $S^{\rm rel}=S$. Changing the local conditions at both primes to Sakamoto's transverse conditions gives a subgroup of $S^{\rm rel}$. The unramified and transverse local summands intersect in zero at both primes (Sakamoto, Section 2.3). Hence the twice-transverse group equals $S_0$. By (2) one can subtract a unique rational Kummer class to make both reductions of any $s\in S$ vanish. The usual Kummer quotient therefore identifies
$$
   H^1_{\mathcal F_{\rm cl}(qr)}(\mathbf Q,E[p^e])
           = S_0 \ \simeq\ S/(E(\mathbf Q)/p^e)
           \ \simeq\ \Sha(E/\mathbf Q)[p^e].                         \tag{4}
$$

## The integral Fitting comparison and its normalization

Use Sakamoto, [*p-Selmer group and modular symbols*, Documenta Mathematica 27 (2022), 1891–1922](https://ems.press/content/serial-article-files/29299), with $m=e,n=0,T=E[p^e]$ and base ring $R$. His assumptions (a)–(c) are good ordinarity, residual surjectivity, and $p\nmid\#E(\mathbf F_p)\prod c_\ell$. Theorem 3.17 constructs the rank-zero Kolyvagin system $\kappa_{\xi,e,0}$. Proposition 3.19 says that it is a **basis at every depth** under the integral cyclotomic main conjecture. The latter follows here from Skinner–Urban with the multiplicative ramification hypothesis of Sakamoto's Remark 1.3. Indeed $389$ divides the conductor exactly once and the minimal discriminant has valuation one there. Over the unramified splitting extension the Tate parameter has valuation one. Its $p$-th root gives nontrivial tame inertia on $E[p]$ for $p\ne389$. The ordinary filtration is distinguished for $p>3$ and the full-image hypothesis supplies the large-image condition. [Skinner–Urban, *The Iwasawa main conjectures for* $\mathrm{GL}_2$](https://www.math.columbia.edu/~urban/eurp/MC.pdf)

Theorem 2.20(2) of Sakamoto consequently gives
$$
 R\,\delta(\kappa_{\xi,e,0})_{qr}
  =\mathrm{Fitt}_{0,R}\big(H^1_{\mathcal F_{\rm cl}(qr)}
                        (\mathbf Q,E[p^e])^\vee\big).               \tag{5}
$$
Choose generators of the free local rank-one modules and of $R\otimes G_{qr}$. Changing them acts by units. We check that the genuine mixed coefficient of (1) generates (5) for $e>1$ as well as $e=1$.

Project the conductor-$qr$ group ring onto the two local $p$-Sylow factors and send their generators to $1+X,1+Y$ in $R[X,Y]/(X^2,Y^2)$. The map is well defined since $p^e\mid q-1,r-1$. On the full cyclotomic group it sends $a$ to $(1+X)^{i_q(a)}(1+Y)^{i_r(a)}$ up to a unit change in each exponent. The $XY$ coefficient in the unmodified Mazur–Tate element is (1) up to an $R$-unit. Its coefficients of $1,X,Y$ vanish: on these cyclic auxiliary torsion groups Ota's integral bound gives augmentation order at least two, since $E(\mathbf Q)$ has rank two. Complex conjugation dies in the $p$-Sylow quotient, leaving the real symbols. [Ota, Theorem 5.17](https://arxiv.org/pdf/1509.00682)

The ordinary stabilization of Sakamoto, Remark 3.1, multiplies the unmodified element by $(1-\alpha^{-1}\sigma_p)(1-\alpha^{-1}\sigma_p^{-1})$ with $\alpha$ the ordinary unit root. On the $XY$ coefficient it acts by $(1-\alpha^{-1})^2\in R^\times$ since the lower terms vanish and $p\nmid\#E(\mathbf F_p)$. In the passage from $\vartheta$ to $\widetilde\xi$ in Section 3.1, every proper-divisor transfer contains the norm of an omitted local factor. In its square-zero variable the norm is $k+\binom{k}2X$, or the expression in $Y$, where $k$ is the order of the cyclic factor. This vanishes over $R$ since $p$ is odd and $p^e\mid k$. Projection of a prime-to-$p$ norm only introduces its prime-to-$p$ multiplicity. The remaining factors $-\ell^{-1}\sigma_\ell$ have unit augmentations. Finally Theorem 3.17 and Lemmas 3.12–3.14 identify the $XY$ coefficient at depth $e$ with $\delta(\kappa_{\xi,e,0})_{qr}$ up to invertible tensor generators and the two derivative signs. These identifications require no division by an auxiliary group order.

For a finite $R$-module of $\mathbf Z_p$-length $a$, its zeroth Fitting ideal in $R$ is $p^{\min(a,e)}R$, by elementary divisors, with $p^e R=0$. Its dual has the same length. For the cofinitely generated primary group $\Sha[p^\infty]$ one has $\min(e,\log_p\#\Sha[p^e])=\min(e,h_p)$. A cyclic factor longer than $e$ already contributes length $e$ at depth $e$, as does a divisible summand. If neither occurs, truncation preserves the whole finite group. Combining (4) and (5) proves the pointwise equality
$$
 \boxed{\quad\mathcal C_{p,e}(q,r)\quad\Longrightarrow\quad
              \min(e,v_p(M(q,r)))=\min(e,h_p).\quad}                \tag{6}
$$
Here $v_p(0)=\infty$. This applies to every pair satisfying (2) and the specified Frobenius conditions.

## Simultaneous marked Frobenius classes and their densities

Outside a fixed finite set, the affine Galois images of the two rational points are the independent full products $((\mathbf Z_p^2)^2)\rtimes\mathrm{GL}_2(\mathbf Z_p)$. We include the argument also over a fixed finite Galois extension $H/\mathbf Q$. By [Serre's open-image theorem](https://doi.org/10.1007/BF01405086) the linear image over $H$ is open and contains the full product away from finitely many primes. The two points are independent modulo $p$ in $E(H)/p$ for all but finitely many $p$ by finite generation. Put $F=H(E_{\rm tors})$. For each remaining $p$, the linear image contains the central element $-1$ at $p$ and identity elsewhere. Sah's identity gives $H^1(\operatorname{Gal}(F/H),E[p])=0$ since this central element minus one acts invertibly. Thus every nonzero mod-$p$ linear combination of the two Kummer classes remains nonzero on $G_F$. The image of the two Kummer maps on $G_F$ is a $\mathrm{GL}_2(\mathbf F_p)$-submodule of $E[p]^2$. A proper submodule is killed by some nonzero scalar linear combination of the two projections: the natural module is simple with endomorphism ring $\mathbf F_p$, and its direct square is semisimple. The image therefore fills $E[p]^2$. At infinite depth its translation projection to $(T_pE)^2$ is a closed $\mathbf Z_p$-submodule, hence is full by Nakayama. A closed subgroup of the product of these abelian pro-$p$ translation modules is the product of its projections, by Chinese remaindering at every finite quotient. Full independent translations together with the independent linear quotient prove the assertion. In particular the affine product outside this finite set is independent of the prescribed action on $H$.

Fix finitely many remaining primes and their positive depths. For each $p$, the conjugacy class of $J$ at depth $e$ occupies proportion $1/[p^{2e-1}(p-1)]$ of $\mathrm{GL}_2(R)$. Indeed an invertible matrix commuting with $J$ has equal diagonal entries in $R^\times$, arbitrary upper right and zero lower left. Conditional on any such linear matrix $g$, the two affine translations are independent uniform vectors. Their values in $E[p^e]/(g-1)E[p^e]$ are the unramified localizations of $P,Q$, by taking Frobenius differences of division points. They give independent uniform coordinates of one row of (2). The probability that two rows form an invertible matrix is $(1-p^{-2})(1-p^{-1})$. The first row must be nonzero modulo $p$ and the second must avoid its span. This property is invariant under changing each local generator. The exact ordered-prime-pair density of the specified conditions is therefore
$$
 d_{p,e}=\frac{(1-p^{-2})(1-p^{-1})}{[p^{2e-1}(p-1)]^2}.          \tag{7}
$$
The density for simultaneous conditions is the product of (7). They are invariant under separate conjugation of the two Frobenius elements, so ordinary Chebotarev on each coordinate counts ordered $q,r\le X$ with the negligible diagonal removed. Fixed Frobenius conditions in $H$ can be imposed independently.

For $m=\prod p^{e_p}$ supported on these ordinary non-anomalous primes, (6) yields
$$
 \gcd\big(m,M(q,r)\big)=\prod_{p^{e_p}\parallel m}p^{\min(e_p,h_p)}. \tag{8}
$$
One uses the same $g_q,g_r$, the same modular symbols and the very same integer for every factor of $m$.

## A nonzero integer and exact common conductor part

At $p=5$ Kim, Section 8, Example (1), proves $\widetilde\delta_{41\cdot61}^{(1)}\ne0$, $\Sha(E/\mathbf Q)[5^\infty]=0$, and that the two ordinary localizations give an isomorphism from the $5$-Selmer group. Both local groups have dimension one: the two primes are in Kim's $\mathcal P_1$ so each contributes at least one to a target of dimension two. Thus their linear Frobenius elements are single Jordan blocks. The two rational points generate the $5$-Selmer group by Kummer. The curve at $5$ is ordinary non-anomalous ($a_5=-3$, also obtained immediately from its model). Its mod-$5$ image is full: tame inertia at $389$ supplies a transvection, Frobenius at $3$ has discriminant $a_3^2-12=-8$, nonsquare modulo $5$, and the determinant is cyclotomic. Irreducibility gives a conjugate transvection with a different fixed line; their powers give the two elementary unipotent subgroups in a basis on these lines, generating $\mathrm{SL}_2(\mathbf F_5)$. For use specifically at depth one, the published nonzero moment and Sakamoto's Proposition 3.19 already give primitivity independently of any lift of this image. Consequently the mod-$5$ version of (6) gives $5\nmid M(q,r)$ on every pair with the two indicated affine Frobenius classes. Equivalently this last step uses Sakamoto's Lemma 4.4 and (4), entirely at depth one.

Take $H$ to be the compositum of the field of $E[5]$ and the fifth-division points of $P,Q$ with $\mathbf Q(\mu_{16\cdot25\cdot389})$. It is Galois and unramified away from $2,5,389$: outside that set the curve has good reduction and taking fifth roots of sections is finite étale. Fix the conjugacy classes of Frobenius of $41$ and $61$ in $H$ for the first and second auxiliary respectively. At $5$ they preserve the already invertible point matrix, because each row changes only by a local unit under conjugation. They also impose
$$
                       q\equiv41,\qquad r\equiv61
                          \pmod{16\cdot25\cdot389}.
$$
Thus the common valuations of $q-1,r-1$ at $2,5$ are $2,1$ respectively, and $389$ does not divide their gcd. Exclude once the finite set needed for the affine open-image argument over this $H$. For every $m$ as in (8) supported away from it there is a **positive density** of pairs satisfying simultaneously
$$
  \gcd(q-1,r-1)=20m,\qquad 5\nmid M(q,r),\qquad\text{and (8)}.     \tag{9}
$$

Here are the full sieve and the density. Let $c_H$ be the product of the two relative sizes of the chosen conjugacy classes in $\operatorname{Gal}(H/\mathbf Q)$. At each $p^e\parallel m$ impose $\mathcal C_{p,e}$ and remove simultaneous congruence to one modulo $p^{e+1}$. For any fixed matrix modulo $p^e$, its lifts to level $e+1$ have determinants equidistributed among the $p$ possible lifts, by multiplying by matrices of determinant $1+tp^e$. The affine marks in (2) at depth $e$ do not constrain these lifts. The extra factor is $1-p^{-2}$. For any finite set of other primes $\ell\nmid 2\cdot5\cdot389m$ the cyclotomic fields $\mathbf Q(\mu_\ell)$ are independent of the affine division fields and $H$: both sides are Galois and their ramification sets at finite places are disjoint, and $\mathbf Q$ has no nontrivial extension unramified at all finite places. The finite collection of cyclotomic fields forms the usual full product. The local condition that not both primes be $1\bmod\ell$ has factor $1-(\ell-1)^{-2}$. Therefore the density of pairs satisfying these specified Frobenius conditions and the exact gcd is
$$
 c_H\prod_{p^e\parallel m}d_{p,e}(1-p^{-2})
       \prod_{\ell\nmid 2\cdot5\cdot389m}
                    \big(1-(\ell-1)^{-2}\big)>0.                    \tag{10}
$$
To pass from finite sieving to this product, the proportion of pairs sharing some $\ell>Y$ is bounded by $\sum_{\ell>Y}\pi(X;\ell,1)^2/\pi(X)^2$. Up to $\sqrt X$ Brun–Titchmarsh bounds this by a constant times $\sum_{\ell>Y}(\ell-1)^{-2}$. Above $\sqrt X$ the integer bound $\pi(X;\ell,1)\le X/\ell$ gives contribution $O(X^{-1/2}(\log X)^2)$. Take $X\to\infty$ and then $Y\to\infty$. This also proves (9) without a uniform Chebotarev error in $m$. [Montgomery–Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

The additive order of $M(q,r)$ modulo $m$ on (9) is exactly $\prod_{p^e\parallel m}p^{(e-h_p)_+}$, with the exponent zero if $h_p=\infty$. On adjoining the full common modulus $20m$, the order has $5$-part precisely $5$ and $2$-part dividing $4$. In particular, under the negation of the research target, there is a fixed finite exceptional set such that for every $m$ as above supported outside it, every pair in this construction satisfies
$$
             \frac{M(q,r)}{\gcd(q-1,r-1)}\bmod\mathbf Z
                       \ \in\ \tfrac1{20}\mathbf Z/\mathbf Z
                 \quad\text{with order divisible by }5.             \tag{11}
$$
This is a restriction on the actual nonzero integer of an entire positive-density set of pairs for each prescribed $m$. Both the classical points and the computations at $5$ enter on the very same conductor.

## An untruncated arithmetic mean counting finite whole primary groups

Let $\mathcal P$ be the good ordinary non-anomalous primes outside the fixed finite exceptions for (6)–(10). For ordered pairs of distinct good primes put
$$
 W(q,r)=
  \sum_{\substack{p\in\mathcal P,\ e\ge1\\\mathcal C_{p,e}(q,r)}}
        \frac{\mathbf1_{v_p(M(q,r))=e-1}}{d_{p,e}}.
$$
This is a finite calculation for each pair since $p^e\mid\gcd(q-1,r-1)$. An equality $v_p(M)=e-1$ depends only on its reduction modulo $p^e$ and is therefore independent of the primitive roots. The exact arithmetic mean in the extended nonnegative reals is
$$
 \lim_{X\to\infty}\frac1{\pi(X)^2}
       \sum_{\substack{q,r\le X\\q,r\ \mathrm{good\ primes},\ q\ne r}} W(q,r)
        =\#\{p\in\mathcal P:\#\Sha(E/\mathbf Q)[p^\infty]<\infty\}.   \tag{12}
$$
By (6), a prime with infinite primary group contributes for no depth. A finite prime contributes precisely on $\mathcal C_{p,h_p+1}$ at the single depth $h_p+1$. Its mean contribution tends to one by (7). If the set on the right is finite, this accounts for every summand without any truncation error. If it is infinite, restricting to any fixed finite number of such primes gives the corresponding lower bound on the lower limit; the weights are positive. This proves (12) even for a sparse infinite set with unbounded finite primary lengths.

There is a version in which an individual pair is assigned **at most one** prime power. Require the fixed Frobenius classes at $5$ and the other fixed places used in (9), let $m=\gcd(q-1,r-1)/20$, and keep only $m=p^e$ with $p\in\mathcal P$. Keep the two local conditions $\mathcal C_{p,e}$ as before. For this set of pairs let $b_{p,e}$ be (10) with $m=p^e$. Assign weight $1/b_{p,e}$ if $v_p(M)=e-1$, and weight zero otherwise and on all discarded pairs. By (9) the integer being tested is always nonzero on the retained pairs, quite independently of success at $p$. Repeating the preceding finite-set argument with (10) gives exactly the same limit (12). Thus studying shared conductor divisors and the same two-dimensional integral period suffices for this criterion.

The unboundedness of either arithmetic mean would prove the original problem for $389\mathrm a1$. No lower bound tending to infinity for the means, or assertion that the true residues leave (11) along arbitrarily many distinct primes, is established here. The formulas rely on the published integral main conjecture in its indicated range, the rank-zero system, and the fixed finite example at $5$; they use no proposed unreviewed criterion for a rank-two curve.
