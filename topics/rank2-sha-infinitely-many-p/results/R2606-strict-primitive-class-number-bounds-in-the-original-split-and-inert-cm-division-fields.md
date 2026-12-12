# R2606 — Strict primitive class-number bounds in the original split and inert CM division fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md)。以下保留全部证明正文。

# Strict primitive class-number bounds in the original split and inert CM division fields

For either $E:y^2=x^3+39x$, $K=\mathbf Q(i)$, or $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, consider sufficiently large rational primes $p$ of good reduction. The assertions below hold outside a single set of prime density zero. At a split prime, choose either $\pi\mid p$, set $F=K(E[\pi])$, and write $b=1$. At an inert prime set $F=K(E[p])$ and $b=2$. Thus $F/K$ is cyclic of order $p^b-1$, totally ramified at the chosen place, whose absolute norm is $p^b$. For $d\mid p^b-1$ let $F(d)$ be its unique degree-$d$ subfield over $K$, and let $A(d)$ be the sum of the exact-order-$d$ character components of $\operatorname{Cl}(F(d))[p^\infty]$. Equivalently take the primitive rational cyclic idempotent over $\mathbf Z_p$, without adjoining any character values.

Uniformly for
$$
               2\le d\le\log p/(\log\log p)^5
$$
one has the **strict inequality**
$$
                       \log_p |A(d)|<b\,\varphi(d)/2.                            \tag{1}
$$
Here $\log_p|A|$ denotes the integer length over $\mathbf Z_p$. In particular:

* At split $p$, the whole $p$-ideal class group of each of the original one-sided subfields of degrees $2,3,4,6$ that exist is zero, for either choice of $\pi$.
* At inert $p$, the same holds for the degree-two subfield and for each $d=3,4,6$ with $p\equiv-1\bmod d$. The nontrivial isotypic components of those degrees remain zero on every higher supersingular division layer.
* For the Gaussian curve at $p\equiv1\bmod16$, the complete two-axis quartic quotient $K(\sqrt[4]\pi,\sqrt[4]{\bar\pi})$ of the original division field has its entire $p$-class group of exponent dividing $p$ and rank at most three. Subject to an additional fixed Chebotarev condition of relative density $1/2$, at least ten of the fifteen nontrivial characters vanish integrally on every wild division layer. Each surviving nontrivial character needs at most one generator over the wild group ring.

[R2143](R2143-a-primitive-relative-class-number-bound-for-the-entire-original-primary-corank.md) already gives the strong ambiguous integer, exact Euclidean regulator cancellation, and a $(1/2+o(1))\varphi(p-1)$ bound in the highest split packet of the Eisenstein curve. We use that calculation. New here are the ramification lower bound on every primitive unit, the simultaneous strict threshold at all these smaller actual degrees, the inert case using residue degree two, and the two-axis quartic consequences. [R2602](R2602-the-whole-study-primary-ideal-class-group-vanishes-in-a-growing-quartic-radical-field-for-density-one-primes.md) treats the anticyclotomic radical slots. A single original one-sided slot has different ramification, and need not be an anticyclotomic character.

## The ramification bound inside the primitive unit lattice

The CM action is defined over $K$. The local good reduction formal module at the chosen place has full tame inertia $(\mathcal O_K/\pi)^\times$ in the split case and $(\mathcal O_K/p)^\times$ in the inert case, by the local CM/Lubin–Tate character (equivalently the local reciprocity description of the CM character on units). At the conjugate split place $E[\pi]$ is unramified. Conductor factors away from the study prime are bounded by an ideal depending only on $E$, by potential good reduction with fixed local extension realizing it. In particular for any primitive character $\xi$ of $F(d)/K$ the norm of its Hecke conductor is $\asymp_E p^b$.

Write $L=F(d)$, $G=\operatorname{Gal}(L/K)$, $t=\varphi(d)$, and $\Lambda$ for the log-unit lattice with coordinates $2\log|\sigma u|$ at the $d$ complex places. Its primitive sublattice is $\Lambda_*=\Lambda\cap\bigcap_{\ell\mid d}\ker N_{C_\ell}$, where $\ell$ ranges over rational prime divisors and $C_\ell$ has order $\ell$. Every nonzero vector of $\Lambda_*$ has trivial stabilizer in $G$: its complex character constituents are faithful. For a nontrivial inertia element $\tau$ at the chosen prime, a unit representative $u$ thus has $\alpha=\tau u/u\ne1$. The algebraic integer $\alpha-1$ vanishes at every prime over the chosen place because the extension is abelian. In general, if its inertia order is $e>1$, the product of these prime norms is $(p^b)^{d/e}$. Since $[L:\mathbf Q]=2d$ and $\alpha$ is a unit,
$$
 \frac{b\log p}{2e}
   \le h(\alpha-1)\le h(\alpha)+\log2
   \le 2h(u)+\log2 .                                                             \tag{2}
$$
For the first inequality take the absolute norm and bound it above by the product of the archimedean maxima, then use the absolute logarithmic height. In our actual subextensions $e=d$. For the indicated range, (2) gives $h(u)\gg\log p/d$ uniformly. The log vector has $\ell^1$-norm $4d h(u)$, so its Euclidean length is at least $4\sqrt d\, h(u)$. Packing a ball of half this minimum radius in the primitive subspace of dimension $t$, and taking an inscribed cube, yields
$$
    D_*=\operatorname{covol}(\Lambda_*)\ge
                    \left(c_0\sqrt{d/t}\,\frac{\log p}{d}\right)^t               \tag{3}
$$
for an absolute $c_0>0$.

## The strong ambiguous integer and simultaneous analytic bound

For squarefree $j\mid d$ let $H_j$ be the classes of $L$ represented by ideals fixed by $C_j$. The integer $H_*=\prod_{j\mid\operatorname{rad}(d)} |H_j|^{\mu(j)}$ has $p$-valuation $\log_p|A(d)|$. This is the strong-ambiguity identity of R2143: at each prime dividing $d$ one takes the prime-to-that-prime cyclic projectors first and then a submodule index. At $p$ all projectors are integral. The regulator denominators of the strong ambiguous formulas cancel to exactly the primitive covolume $D_*$. More precisely, the formula and projection identity (2)–(4) of R2143 hold over either of these imaginary quadratic fields for any cyclic degree, since they use the regular logarithmic unit module minus the trivial character and commuting orthogonal subgroup averages. For clarity their resulting upper bound here is
$$
    H_*\le
      \frac{C_E^t\,p^{bt/2}}{D_*}
      \left(\prod_{\ell\mid d}\ell^{1/(2(\ell-1))}\right)^t
                      \prod_{\xi\ \mathrm{faithful}} |L_K(1,\xi)| .              \tag{4}
$$
The conductor-discriminant factor is at most $C_E^t p^{bt/2}$ by the primitive conductor above. The Euler product differentiation that produces the displayed prime product is unchanged. If $d$ is a prime power, the separate factor from $\prod j^{-\mu(j)}$ is the underlying prime, absorbed by $C_E^t$. At every ramified place the strong-ambiguity ramification product is at most one by formula (6) of R2143, including when the inertia is supported on only one prime. Roots of unity at all the old places are uniformly bounded by their fixed ramification bounds. At split $p$ there are no $p$th roots since the other place is unramified. At inert $p$ the field $F(d)$ also cannot contain $\mu_p$ in the displayed range, as its degree $2d$ is less than $p-1$. Hence all the root-of-unity Möbius factors are uniformly $\exp(O_E(2^{\omega(d)}))\le C_E^t$. These observations justify (4) for prime powers, split twins, and the inert case without assuming that $6\mid d$.

By the fixed-base zero-density estimate and logarithmic Euler product argument in R2602, for $X/2<p\le X$, simultaneous for every $d$ and each of these primitive characters,
$$
                            |L_K(1,\xi)|\ll_E(\log\log X)^2                     \tag{5}
$$
apart from $O_E(\sqrt X)$ choices of $p$. Indeed their analytic conductors are at most $C_E p^2<X^3$. In [Thorner–Zaman, Theorem 1.2](https://arxiv.org/pdf/1906.07717) a fixed thin zero-free rectangle fails for $O(\sqrt X)$ characters in the entire conductor family. Each failing character identifies its large rational study prime from its conductor, since the other ramified places divide a fixed ideal. The estimates apply for both fixed base fields simultaneously.

Now $\sum_{\ell\mid d}\log\ell/(\ell-1)\ll1+\log\log(3d)$; more precisely it is at most $\log\log(3d)+O(1)$ by splitting at $\log(3d)$, the prime logarithmic harmonic estimate up to that point, and $\sum_{\ell\mid d}\log\ell\le\log d$ beyond it. Hence (3)–(5) yield
$$
       H_*\le p^{bt/2}
          \left(C_E(\log\log p)^2\sqrt{\log(3d)}
                       \sqrt{t/d}\,d/\log p\right)^t .                           \tag{6}
$$
The parenthesis tends to zero uniformly for the stated range. Since $H_*$ is a positive integer, (1) follows. The same proof gives the bound at any smaller actual degree with the explicit factor (6).

For $b=1$, $\varphi(2)=1$ and $\varphi(3)=\varphi(4)=\varphi(6)=2$, so (1) excludes every primitive component for these $d$. Descending through divisors of $d$ handles the imprimitive components and gives the complete class group assertion. For $b=2$ the degree-two primitive bound is strictly less than one. If $p\equiv-1\bmod d$ with $d=3,4,6$, the two primitive characters form one orbit under coefficient Frobenius over $\mathbf F_p$. Every nonzero mod-$p$ quotient of their primitive packet consequently has $\mathbf F_p$-dimension at least two, while (1) says the entire packet length is less than two. All proper divisors are handled by these same cases.

## Passing to higher division fields

We record the local descent used on both types of prime. Let $L_m=K(E[p^m])$, let $V=\mathbf F_p(\xi)$ after extending the constant field if required, and let $L_0\subset L_1$ be any tame field cutting out the nontrivial character $\xi$. Write $P_m$ for the wild subgroup of $\operatorname{Gal}(L_m/K)$. An everywhere-unramified equivariant residual quotient on $L_m$ descends to a class in $H^1(K,V)$ by inflation–restriction, since the abelian quotient has an element of tame order acting nontrivially on $V$. At a study place where $\xi$ is nontrivial on the decomposition group, its restriction to $L_m$ factors through the unramified local quotient with trivial conjugation action and so is zero. The downstairs class there is likewise zero by local inflation–restriction. Away from the study prime all inertia degrees in $L_m/K$ are prime to $p$, so the class restricts unramified to $L_0$ away from $p$. Consequently, when $\xi$ is nontrivial on every study decomposition group, the dimension of the residual quotient space is at most the dimension of the $\xi$-quotients of $\operatorname{Cl}(L_0)/p$ by restriction of prime-to-$p$ degree. If the latter is zero, Nakayama gives integral vanishing at every $m$ on the tame component. For one-dimensional characters over $\mathbf F_{p^2}$ this argument is carried out after the unramified coefficient extension and then descended.

At an inert prime every nontrivial character of the tame division group is ramified at the unique study place, giving the stated propagation. At split primes, when there is just one study place at which the character is trivial on the decomposition group, localization modulo the unramified condition can add at most one residual generator: $H^1(\mathbf Q_p,\mathbf F_p)/H^1_{\rm ur}$ has dimension one there, and the kernel again restricts to the class group of $L_0$. We use this exception for the two quadratic axes below.

## The complete original two-axis quartic quotient at split Gaussian primes

Assume $K=\mathbf Q(i)$ and $p\equiv1\bmod16$. Pick primary generators $\pi,\bar\pi$ with product $p$, write $h=(p-1)/4$, and let $\lambda,\bar\lambda$ be the two Teichmüller characters of $E[p]$. Then $\lambda^h,\bar\lambda^h$ cut out the fourth-root fields of $\pi,\bar\pi$ respectively (possibly inverting a fourth-root character with the CM embedding). Indeed for primary Gaussian $\alpha$ prime to the fixed conductors and to $p$ the CM Frobenius is a Gaussian unit times $\alpha$. Raising to $h$ kills that unit. The fourth-power residue symbol $(\alpha/\pi)_4=(\pi/\alpha)_4$ by quartic reciprocity since $h$ is even. This is the Frobenius action on $\sqrt[4]\pi$. Conjugation gives the other field. Independence follows from the two valuation coordinates, so the two-axis quotient is
$$
           J=K(\sqrt[4]\pi,\sqrt[4]{\bar\pi}),\qquad
           \operatorname{Gal}(J/K)\simeq(\mathbf Z/4)^2 .
$$
Label its sixteen characters $(a,b)$ by $\lambda^{ah}\bar\lambda^{bh}$. The trivial component descends from $K$, and the six nontrivial characters supported on one axis have zero entire $p$-class component by (1) for degrees two and four. The three nontrivial angular characters $(1,3),(2,2),(3,1)$ cut out subfields of $K(\sqrt[4]p)$ by R2594 or by the same reciprocity calculation for the product $\pi\bar\pi$. Their whole class components vanish by (1) of R2602.

Each of the other six characters has order four, ramifies at both primes above $p$, and has conductor norm $O_E(p^2)$. Its cyclic quartic field $L\subset J$ contains both a character $\xi$ and its inverse. Apply (2) at one prime above $p$ (inertia of order two or four) and repeat (3)–(5) with $d=4$ and the complete two-sided conductor norm $O_E(p^2)$. The primitive units have height $\gg\log p$ and primitive rank two. The resulting integer satisfies
$$
            H_*\ll_E \frac{p^2(\log\log p)^4}{(\log p)^2}<p^2.
$$
These two primitive $p$-class components have **total length at most one**. All involved characters still satisfy the simultaneous estimate (5), since their conductors identify $p$ and have norm less than $X^3$. The six characters constitute three inverse pairs, namely $(1,1),(3,3)$; $(1,2),(3,2)$; and $(2,1),(2,3)$. Each therefore contributes at most one $\mathbf Z/p$ downstairs. This proves the bound on the whole class group of $J$ at $p$. It also shows that in each pair at least one component vanishes throughout the wild tower, and the other has at most one wild generator, because both coordinates ramify.

For the pure quartic axes one can force nontrivial action also at the opposite place by a fixed Chebotarev condition. Write $\pi=a+bi$ with $a$ odd and $b$ even. Since $p\equiv1\bmod16$, one has $4\mid b$ and $a\equiv\pm1\bmod8$. Then
$$
                       (\bar\pi/\pi)_4=(2/\pi)_4 .                              \tag{7}
$$
Indeed $\bar\pi\equiv2a\bmod\pi$. Up to a harmless sign in the denominator make the rational integer $a$ primary. Its sign in the numerator does not affect the symbol at $\pi$. Reciprocity gives $(a/\pi)_4=(\pi/a)_4=(bi/a)_4$. The rational-on-rational Gaussian Jacobi symbol $(b/a)_4$ is one: conjugate split factors cancel, and an element of $\mathbf F_\ell^\times$ is a fourth power in $\mathbf F_{\ell^2}^\times$ at inert $\ell\equiv3\bmod4$. Also $(i/a)_4=i^{(a^2-1)/4}=1$ since $a\equiv\pm1\bmod8$. The unit denominator case gives the same identity. This proves (7).

The condition $(2/\pi)_4=-1$ cuts out half of the primes $p\equiv1\bmod16$. The dihedral field $K(\sqrt[4]2)$ has maximal abelian subfield $K(\sqrt2)$; the latter is already in $\mathbf Q(\zeta_{16})$, and the remaining extension is quadratic. Thus either possible central Frobenius above the given split cyclotomic condition has equal density. The same halving holds after imposing the independent old congruences $(p/3)=(p/13)=-1$ in R2594, since the extra cyclotomic field is abelian. Under this condition (7) shows that the formal quartic character and its inverse are nontrivial at the opposite decomposition group, and likewise for the conjugate axis. The four pure quartic axes therefore vanish integrally on every wild division layer. The two pure quadratic axes have zero bottom $p$-class group and at most one wild generator, by the one-locally-trivial-place bound above. The three nontrivial angular characters ramify at both places and likewise vanish throughout. Taken together, among the fifteen nontrivial characters at least $4+3+3=10$ vanish on the whole tower, and the remaining ones have at most one generator each. On the intersection with R2594 the study primes have density $1/64$.

The primitive character of the original rank-two curve has order $p-1$ in the split case and $p^2-1$ in the inert case. Bound (1) and the low-order wild vanishing do not estimate that distinguished character at infinitely many study primes.
