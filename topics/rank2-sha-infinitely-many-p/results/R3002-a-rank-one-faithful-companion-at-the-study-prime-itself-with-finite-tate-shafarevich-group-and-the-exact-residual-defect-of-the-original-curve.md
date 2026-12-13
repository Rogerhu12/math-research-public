# R3002 — A rank-one faithful companion at the study prime itself with finite Tate–Shafarevich group and the exact residual defect of the original curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-rank-one-faithful-companion-at-the-study-prime-itself-with-finite-tate-shafarevich-group-and-the-exact-residual-defect-of-the-original-curve.md)。以下保留全部证明正文。

# A rank-one faithful companion at the study prime itself with finite Tate–Shafarevich group and the exact residual defect of the original curve

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $\Phi$ be its weight-one arithmetic Hecke character of $K$ with conductor $\mathfrak f=(90)$. The elliptic curve has rational rank two and root number $+1$. Let $p$ be sufficiently large and split, fix $\mathfrak p\mid p$, and choose the CM axis for which $\Phi_p$ has Hodge–Tate weight $-1$ at $\mathfrak p$. Put $\psi=\Phi_p\bmod p$, $\bar\psi=\bar\Phi_p\bmod p$, and let $\theta$ be the **actual** finite Teichmüller lift of $\psi/\bar\psi$, viewed also as a complex finite-order character under compatible embeddings. It has order $n=p-1$ by the principal-ideal CM formula and the Chinese remainder theorem. Write
$$
 U=\{u\in(\mathbf Z/n)^\times:u\equiv1\bmod6\},\qquad
 \lambda_u=\bar\Phi\,\theta^u,\qquad f_u=\operatorname{AI}_{K/\mathbf Q}\lambda_u .
$$
The conjugate inducing character for the same form is $\Phi\theta^{-u}$. Each $f_u$ has weight two, trivial nebentype, level $3N(\mathfrak f)p^2$, and root number $-1$. The $f_u$ form a single orbit of size $|U|=\varphi(n)/2$ and have coefficient field $F=\mathbf Q(\mu_n)^+$.

There is a fixed relative-natural-density-one set of these split primes on which the following hold.

1. There is a rational abelian variety $A_p$ of dimension $h=\varphi(p-1)/2$, cut out up to prime-to-$p$ isogeny from the Weil restriction of $E$ from the degree-$p-1$ reflection field of the actual projective division field. It has rank $h$ over $\mathbf Q$ and finite entire $\Sha(A_p/\mathbf Q)$. Its rational Tate representation is the sum of the representations of this single newform orbit. Every one of its $h$ components at $p$ has Mordell–Weil rank one over $\mathbf Z_p$.
2. Index the $p$-components by $u\in U$ using the $\lambda_u$ line at the marked place. Write $B_{p,u}$ for the component of the usual $\Sha(A_p/\mathbf Q)[p^\infty]$ and $t_p=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. Then
$$
              \dim_{\mathbf F_p} B_{p,1}[p]\ \in\ \{t_p,t_p+2\}.       \tag{1}
$$
The distinguished character satisfies $\lambda_{1,p}\equiv\psi\bmod p$. Its two local conditions at $p$ are interchanged with those of the original CM axis.
3. For every fixed $\delta>0$, on intersecting with a further relative-density-one set, at least
$$
                  \gg_\delta \frac{p}{(\log p)^{1+\delta}\log\log p} \tag{2}
$$
distinct primes of $F$ above this *same* $p$ have $B_{p,u}=0$. One of these suffices for a whole primary at that coefficient place, independently of how many other embeddings give positive derivatives. The distinguished prime $u=1$ is outside the count (2).

The numerical rank two is used in (1). A positive original divisible corank $b_p$ forces at least $b_p$ independent elements of order $p$ inside the distinguished **finite** group. Conversely $\dim B_{p,1}[p]\le1$ implies $\Sha(E/\mathbf Q)[p^\infty]=0$, by the finite companion pairing below.

## The original angle, its conductor and its sign

Write $\Phi((\alpha))=\epsilon(\alpha)\alpha$ for elements prime to the old conductor, with $\epsilon$ valued in $\mu_6$. On such ideals prime also to $p$,
$$
          \theta((\alpha))
           =\epsilon(\alpha)^2 [\alpha/\bar\alpha]_{\mathfrak p},
$$
where brackets denote Teichmüller lift. This includes the old finite inertia. The restriction to positive rational principal ideals is trivial, and the idelic restriction of $\theta$ to $\mathbf A_{\mathbf Q}^\times$ is trivial: the two CM axes agree there, equivalently the ratio is trivial on rational ideles before reduction. Thus the induction has trivial nebentype. For $u\in U$, the old finite character of $\Phi\theta^{-u}$ agrees with that of $\bar\Phi$, by $1-2u\equiv-1\bmod6$. The two primes over $p$ are both tamely ramified with exponent one. At the complex place the two unitary characters have exponents $1,-1$, with equal epsilon factors.

For completeness compare the finite epsilon factors to $\bar\Phi$, in unitary normalization throughout. The quotient $\delta_u=(\Phi/\bar\Phi)\theta^{-u}$ is unramified away from $p$ and on ideals prime to $p$ it is
$$
             \delta_u((\alpha))
                   =(\alpha/\bar\alpha)[\alpha/\bar\alpha]_{\mathfrak p}^{-u}.
$$
The expression is unchanged by units and extends the formula away from the old conductor, hence gives the values also at its old prime ideals. The unramified-twist change of the product of old local epsilon factors is its evaluation on $\mathfrak f\mathfrak d_K$, or the inverse with reciprocal reciprocity, since the standard additive character has different $\mathfrak d_K$. This value is one: $\mathfrak f$ has rational generator and the generator $\sqrt{-3}$ of the different has ratio $-1$, with $u$ odd. At the two split study places the pair of unitary characters is inverse after identification with $\mathbf Q_p^\times$. The product of their epsilon factors for the standard additive characters equals the value at $-1$ of one of them, by the local functional equation. On units at $p$ its tame character has exponent $\pm u$ on the faithful residue character; the value is $-1$. The untwisted pair there has product $+1$. This proves the sign assertion.

Because $6\mid n$, $K\subset\mathbf Q(\mu_n)$ and $\operatorname{Gal}(\mathbf Q(\mu_n)/K)=U$. This group gives all the listed conjugates. Two of the inductions can agree only if the inducing characters agree or are interchanged by complex conjugation. Their infinity types exclude interchange when the same orientation is compared. Their distinct finite powers then separate them. Their eigenvalues are real and in $\mathbf Q(\mu_n)$, proving the coefficient-field assertion by degree.

## A first derivative in the faithful orbit

The derivative retains a logarithmic diagonal, and its off-diagonal is small for a density-one set of split study primes. With $\kappa=\sqrt{3N(\mathfrak f)}/(2\pi)$, $\Phi_0(\mathfrak a)=\Phi(\mathfrak a)/\sqrt{N\mathfrak a}$ and $W(x)=\int_x^\infty e^{-t}dt/t$, one has
$$
 L'(1,f_u)=2\sum_{(\mathfrak a,\mathfrak f p)=1}
  \frac{\Phi_0(\mathfrak a)\theta^{-u}(\mathfrak a)}{\sqrt{N\mathfrak a}}\,
            W\!\left(\frac{N\mathfrak a}{\kappa p}\right).            \tag{3}
$$
Indeed splitting the Mellin integral at the functional-equation center and using sign $-1$ gives two equal integrals with a logarithm; integration by parts gives $\int_x^\infty e^{-t}\log(t/x)\,dt=W(x)$. The central value is zero, so the derivative of the completing factor contributes nothing.

The rational ideals $(a)$, $a>0$, give
$$
            2 L^{(90)}(1,\chi_K)\log p+O(1),                          \tag{4}
$$
where $L^{(90)}$ omits Euler factors at divisors of $90$. Indeed $\Phi_0((a))=\chi_K(a)$ for $(a,90)=1$. The coefficients $b(a)=\chi_K(a)1_{(a,90)=1}$ have bounded partial sums by periodicity and oddness. For $a\le\sqrt p$, expand $W(a^2/(\kappa p))=\log(\kappa p)-2\log a-\gamma+O_E(a^2/p)$. The tails of the convergent series with coefficients $b(a)/a$ and $b(a)\log(a)/a$ are $O(1/\sqrt p)$ and $O(\log p/\sqrt p)$, and the sum of the absolute weighted tail for $a>\sqrt p$ is $O(1)$ by exponential decay. The deleted multiples of $p$ in the weight contribute exponentially little. The constant in (4) is positive.

Here are details of the error, including the restriction on the faithful orbit. Write a generator as $az$, with $a$ a positive rational integer and $z$ primitive on the lattice $\mathcal O_K$ up to units. For an admissible $z$ the sum over $a$ of the rational factor $b(a)1_{p\nmid a}W(a^2x)/a$ is $O_E(W(x))$ by summation by parts. Its partial sums before the monotone weight are bounded uniformly even after deleting the multiples of $p$. With $t(z)=[z/\bar z]_{\mathfrak p}$, the finite old factor of $\theta^{-u}$ is frozen since $u\equiv1\bmod6$. Möbius inversion on the units away from $6$ gives
$$
 \left|\frac1{|U|}\sum_{u\in U}t(z)^{-u}\right|
 \ \ll\ \frac{n}{\varphi(n)}
       \sum_{\substack{d\mid n,\ (d,6)=1\\ t(z)^{6d}=1}}\frac1d .    \tag{5}
$$
Indeed for fixed $d$, write $u=dv$ and $v\equiv d^{-1}\bmod6$; summation in that progression vanishes unless $t(z)^{6d}=1$.

For such a $d$ there are at most $6d$ admissible projective slopes modulo $p$: the two split embeddings of $z$ give independent coordinates in $\mathbf F_p^2$, and their nonzero ratio parametrizes these slopes. Each slope defines a lattice of index $p$. The number of primitive vectors in a ball of radius $R$ in any such lattice is $O(1+R^2/p)$. To see this, for a shortest vector of length $l$, the occupied parallel lines are spaced $\asymp p/l$ apart. The central line contains at most two primitive vectors, and once an off-center line enters, counting along the lines gives $O(R^2/p)$ because $l\le R$. Let $\ell$ denote the shortest length of an admissible nonrational primitive vector on this slope, omitting empty slopes. The excluded vectors with $z/\bar z$ an actual root of unity are the unit multiples of a rational generator or of a rational multiple of $\sqrt{-3}$, as seen from the six symmetry axes of the Eisenstein lattice. The former have already been counted in (4), and the latter are excluded at $3$. For all remaining $z$ on these slopes,
$$
     0\ne(z^{6d}-\bar z^{6d})/\sqrt{-3}\in p\mathbf Z,\qquad
                   |z|\gg p^{1/(6d)}.                                \tag{6}
$$
The divisibility follows by reduction at the chosen prime and rational integrality; the implied lower-bound constant is absolute. For these slopes $\sum1/\ell\ll\sqrt d$ as well, by choosing one representative per slope and counting $O(R^2)$ points in the entire plane.

Now sum $W(|z|^2/(\kappa p))/|z|$ over dyadic radii, using the primitive-vector count. On one slope the bound is $\ll(1+\log p)(1/\ell+1/\sqrt p)$; the exponential tail gives the same estimate for radii exceeding $\sqrt p$. From (5) and (6), the absolute off-diagonal in the faithful average, divided by $\log p$, is at most a constant times
$$
 \frac n{\varphi(n)}
       \sum_{d\mid n}\left[p^{-1/2}+
                  \min\{d^{-1/2},C p^{-1/(6d)}\}\right].              \tag{7}
$$
On $X<p\le2X$ the $p^{-1/2}$ term is $o(1)$ uniformly by the divisor bound and $n/\varphi(n)\ll\log\log X$. For $d\le\sqrt{\log X}$ the exponential bound gives $o(1)$ uniformly. For $\sqrt{\log X}<d\le\sqrt X$ the Brun–Titchmarsh inequality bounds the relative frequency of $d\mid p-1$ by $O(1/\varphi(d))$, using the prime number theorem in the fixed split progression for the denominator. The resulting tail $\sum_{d>\sqrt{\log X}}d^{-1/2}/\varphi(d)$ decays by a power of $\log X$. For $d>\sqrt X$, count integer multiples, giving a mean contribution before the $\log\log X$ factor of
$$
 O\!\left(\log X\sum_{d>\sqrt X}^{2X}d^{-3/2}
              +\frac{\log X}{X}\sum_{d\le2X}d^{-1/2}\right)=o(1/\log\log X).
$$
Thus (7) tends to zero in relative mean. Choosing a threshold tending sufficiently slowly to zero and deleting a density-zero set gives
$$
            \frac1{|U|}\sum_{u\in U} L'(1,f_u)
                    =(2L^{(90)}(1,\chi_K)+o(1))\log p .             \tag{8}
$$
In particular at least one member has a simple central zero. This proof is an adaptation of the primitive-slope and Brun–Titchmarsh estimate of R1164. Here the averaging orbit fixes the old CM field, the twisting character is the projective character of $E[p]$ itself, and the derivative and its logarithmic diagonal are essential.

## The rational abelian variety and its integral lattice at the study prime

Let $L/K$ be cut out by $\theta$, $G=\operatorname{Gal}(L/K)\simeq C_n$, and use a complex conjugation $c$ to define $L^+=L^{\langle c\rangle}$. Then $L/\mathbf Q$ is dihedral and $(\operatorname{Res}_{L^+/\mathbf Q}E)_K=\operatorname{Res}_{L/K}E$. On the latter there is the deck-group action and the $K$-defined CM action. The algebra $K[G]$ acts, and rational descent by $c$ sends coefficients to their conjugates and group elements to their inverses.

Choose the primitive factor of $K[G]$ which on the $\bar\Phi$ CM slot selects the characters $\theta^u$ for $u\in U$. Equivalently use the Shapiro regular action labeled so that the twist in this CM slot is $\bar\Phi\theta^u$; taking the opposite convention for translation inverts all deck labels. The projector is the sum of the usual primitive character idempotents for that orbit. The sum of their roots in each coefficient is integral in $K$, so $n$ clears the projector denominator. Complex conjugation on coefficients and inversion on deck elements together fix this projector. On the conjugate CM slot its labels are $\theta^{-u}$. It thus gives a rational abelian image $A_p$ inside the Weil restriction over $\mathbf Q$; the sum with its complementary image is an isogeny with kernel killed by $n$. In particular the projector splits the integral lattice at $p$ and the usual primary groups. On rational Tate modules the summands are exactly $\operatorname{Ind}_{K}^{\mathbf Q}\lambda_u$ once each, by the regular representation just described. This gives the stated dimension and good Euler factors.

The primitive $K$-algebra in question is $\mathbf Q(\mu_n)$. Descent acts on it as complex conjugation (evaluate a deck element at the chosen character and use the actions on both coefficients and that element). Its fixed field $F$ acts on $A_p$ and its integral order at $p$ is the whole $\mathcal O_F\otimes\mathbf Z_p$: the group order $n$ is a unit and the characters of $C_n$ all take values in $\mathbf Z_p$. Equivalently apply the integral character idempotents on both CM slots and descend each conjugate pair. The product principal polarization on the Weil restriction has Rosati action on $K[G]$ given by coefficient conjugation and inversion of the group elements. The rational projector and the descended $F$ are therefore self-adjoint. Since the projector is integral at $p$ and self-adjoint, the induced pairing on its $p$-adic lattice, and on each self-adjoint coefficient summand, is unimodular up to a $p$-adic unit. This last assertion follows also by splitting the original perfect pairing orthogonally with the two idempotents; the denominator $n$ introduces only a $p$-unit.

Apply Shouwu Zhang, *Heights of Heegner points on Shimura curves*, Theorem A, to the variety $A_p$ with these good Euler factors. The base is $\mathbf Q$ of odd degree, and (8) supplies one conjugate newform of order one. The theorem gives $\operatorname{rank}A_p(\mathbf Q)=h$ and finiteness of its entire Tate–Shafarevich group. In particular $A_p(\mathbf Q)\otimes\mathbf Q$ has rank one over $F$. Each of the split $p$-components has one full Mordell–Weil line. Only the simple zero of one conjugate is needed; no use is made of an algebraicity assertion for derivatives. See [Zhang, Theorem A](https://arxiv.org/pdf/math/0101269).

## Comparing the two ordinary local conditions on the same residual representation

Use $\lambda_{1,p}$ on the chosen place. Its residual line is exactly $\psi$, with its original Galois action, since $\theta\bmod p=\psi/\bar\psi$. All sufficiently large split $p$ here are nonanomalous: $E$ has the rational point $(0,15)$ of order three, so $a_p(E)\equiv2\bmod3$ for $p\equiv1\bmod3$, and Hasse's bound excludes any other integer congruent to $1\bmod p$ for large $p$. Consequently $E(\mathbf F_p)[p]=0$. At both places over $p$ neither $\psi$ nor its Tate dual $\bar\psi$ has invariants; the unramified CM line has unit-root Frobenius reducing to $a_p(E)$, and the other is nontrivial on inertia. Local Euler characteristic now gives one dimension of residual $H^1$ at each place.

The two characters $\Phi_p$ and $\lambda_{1,p}$ are de Rham. Their Hodge–Tate weights are respectively $(-1,0)$ and $(0,-1)$ at $(\mathfrak p,\bar{\mathfrak p})$, since the finite-order twist has weight zero. Both characters and their Tate duals have vanishing invariants at these places by the residual assertion. The Bloch–Kato finite local dimension is $\dim t_V+\dim H^0(V)$, while rational local $H^1$ has dimension one. Thus the rational conditions are the whole cohomology and zero in opposite orders. The integral propagation of the full condition is full because local $H^2$ of the lattice vanishes by residual dual invariants; the zero condition propagates as zero by vanishing of invariants of the divisible module. Away from $p$, inertia acts through bounded finite prime-to-$p$ groups, all unramified conditions propagate to the same finite condition. More explicitly, at a good place the rational unramified local cohomology maps onto the discrete unramified cohomology (Frobenius minus one on the divisible unramified module is surjective when it has no eigenvalue one rationally); the inverse image in residual cohomology is exactly the finite unramified condition. At a bad place exactness of inertia invariants gives the same assertion. Global torsion invariants vanish, so these comparisons identify the residual Selmer spaces with the $p$-torsion in the corresponding discrete Selmer groups. For the original curve and the chosen companion the discrete groups are the ordinary abelian-variety Selmer groups by Kummer and the Bloch–Kato local identification for the Tate module of an abelian variety, followed by Shapiro and the integral idempotents above.

Here is the dimension step. Over $K$ consider $H^1(K,\mathbf F_p(\psi))$, unramified away from $p$, with both study places first relaxed, and write $I$ for its image in their two local lines. Conjugation identifies the Tate dual with the conjugate coefficient. Away from $p$ the unramified conditions are exact annihilators of their conjugate duals. Poitou–Tate gives $I=I^\perp$ for the pairing on these two lines obtained by conjugating the dual, hence $\dim I=1$. In the ordered coordinates its form is split symmetric with both coordinate axes isotropic. Indeed local Tate duality pairs the first coordinate with the second under conjugation. Interchanging factors introduces the cohomological sign and interchanging the two CM lines in the alternating Weil pairing introduces the second minus sign, so the two cross terms have the same coefficient. The coefficient is nonzero by local duality. Equivalently induce the line to the symplectic $E[p]$ over $\mathbf Q$ and use the symmetric local $H^1$-pairing there. The only isotropic lines are the two axes in odd characteristic. This is the argument of R2998, now including the end label $j=0$ by nonanomalousness. If $d$ is the dimension with both places strict, the two one-place dimensions $r,s$ consequently satisfy $\{r,s\}=\{d,d+1\}$.

In the original direction $r=2+t_p$ by the rank-two Kummer sequence. In the opposite direction $s=1+\dim B_{p,1}[p]$ by the rank-one coefficient line and the same sequence. Thus (1) follows with equality to $t_p$ when the localization image uses the original ordinary axis, and equality to $t_p+2$ when it uses the other. Since the whole companion $\Sha$ is finite, the usual Cassels–Tate pairing on each self-adjoint $p$-primary component $B_{p,u}$ is alternating and nondegenerate: use the prime-to-$p$ polarization above and $p$ odd. In particular $\dim B_{p,1}[p]$ is even, so the same holds for $t_p$. A bound by one on the former indeed suffices to kill the original primary.

Finally use $u=j+1$, with positive $6\mid j$, $j<p-2$ and $(j+1,n)=1$. Modulo $p$ one then has $\lambda_{u,p}\equiv\psi(\psi/\bar\psi)^j$. Both residual lines now have nontrivial inertia at both study places. The comparison with rational finite conditions is the same as above, giving the opposite one-place residual Selmer of R2998. When its original Néron derivative $u_j$ is a $p$-unit, this opposite space has dimension one. The existing rank-one Mordell–Weil line exhausts that dimension, giving $B_{p,u}[p]=0$ and so $B_{p,u}=0$. For $H=p/(\log p)^{1+\delta}$ the number of $j\le H$, $6\mid j$, $(j+1,n)=1$ is
$$
  \frac H6\prod_{\substack{\ell\mid n\\\ell>3}}(1-\ell^{-1})
       +O(2^{\omega(n)})\gg H/\log\log p.
$$
R2998 excludes at most $O_\delta(H/(\log p)^{\delta/2})$ among all these $j$ on a relative-density-one set. This proves (2).

Earlier R1696 gives rank-one ring-class characters at auxiliary inert conductors. R2025 uses rank-zero trace kernels at auxiliary conductors to represent finite original Selmer exponents. R2017 and R2676 use other fixed CM curves and point systems. The level here is supported on the **study prime itself** and the fixed old primes, the faithful orbit has negative sign, the opposite ordinary comparison uses its actual elliptic weight-one lattice, and many other coefficient primes of that same variety have zero entire primary part. Neither the first moment nor the vanishing in those other coefficient primes gives an upper bound for $B_{p,1}$ at infinitely many $p$. This leaves the infinitude conclusion for the fixed rank-two curve open.


**Priority and range.** The interchange in (1), including the sign distinguishing its two possibilities, is [R3127](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md) at wild character one, after conjugating the oriented CM axis. Indeed its character has ratio $\langle\alpha/\bar\alpha\rangle$ to $\bar\Phi$ in the conjugate orientation, precisely the quotient formula above for $u=1$. That work gives the result throughout the wild tower on its strong old ray. The exact kernel of $\tau-(1+p)$ on the finite-layer usual group and the resulting infinite-layer identity are [R3139](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md) and [R3143](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md). Furthermore, the minimal analytic order follows already from [R2104](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) for **every sufficiently large split $p$**: in its angular residue quotient the finite angular factor is a faithful character, the old inertia belongs to the fixed list, and the compatible old orbit fixes $K$. The nonanomaly argument using rational $3$-torsion works throughout that larger range as well. Hence assertions 1 and 2 actually hold on all sufficiently large split primes. The unmollified faithful derivative asymptotic (8) on a density-one set and the simultaneous count (2) of vanishing coefficient primes inside the same geometric factor refine these prior results. We make no priority claim for minimal order alone or for interchange on the strong ray.
