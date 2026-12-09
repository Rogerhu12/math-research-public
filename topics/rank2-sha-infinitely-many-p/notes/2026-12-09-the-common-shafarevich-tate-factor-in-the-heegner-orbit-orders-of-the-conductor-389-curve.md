# The common Shafarevich–Tate factor in the Heegner orbit orders of the conductor-389 curve

Let $E/\mathbf Q$ be $y^2+y=x^3+x^2-2x$, the curve $389\mathrm a1$, and fix the modular parametrization normalized at infinity. It has conductor $389$, root number $+1$, and analytic and rational rank two. Let $F$ range over any fixed finite list of imaginary quadratic fields of odd discriminant prime to $389$, with units $\{\pm1\}$, for which $389$ splits and the quadratic twist $E^F$ has analytic rank one. Such fields were constructed in [the fixed-field Heegner comparison](2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). Choose a free rational basis $P,Q$ and a nontorsion point $S_F\in E(F)^-$ for each field. For an auxiliary prime $q$ inert in $F$ of good reduction, write
$$
 d_q=(q+1,a_q),\qquad
 L_{q,F}=\operatorname{ord}\big(D_q\sum_{\delta}\widetilde\delta P[q]\bmod d_q\big),\qquad
 J_{q,F}=\frac{U_{q,F}V_q}{(d_q,U_{q,F}V_q)}.
$$
The first order is in the free Mordell–Weil quotient over the ring class field $F[q]$. The orders $U_{q,F}$ and $V_q$ are respectively the order of $S_F$ and the exponent of $\langle P,Q\rangle$ after reduction into $E(\mathbf F_{q^2})/d_q$. All lift choices and the generators of the cyclic conductor kernels give the same orders, as shown in [the saturation theorem](2026-12-09-the-saturation-of-the-cyclic-heegner-orbit-and-simultaneous-exchange-at-auxiliary-primes.md).

For a study prime $p$ put
$$
 H_p=
 \begin{cases}
 \tfrac12 v_p\#\Sha(E/\mathbf Q)[p^\infty],&
           \Sha(E/\mathbf Q)[p^\infty]\text{ finite},\\
 \infty,&\text{otherwise}.
 \end{cases}
$$
Outside a fixed finite set, **every good ordinary $p$**, with either splitting behavior in each $F$, satisfies simultaneously for the whole list and every eligible $q$
$$
                   v_p L_{q,F}=\max(0,v_p J_{q,F}-H_p).                  \tag{1}
$$
The convention at $H_p=\infty$ gives zero. Thus all the actual lattices have the same loss at $p$. The offset in the unsigned orbit orders is independent even of the chosen negative rank-one twist. This gives a density-one range of study primes on the fixed non-CM curve. It gives a comparison with the usual primary order and leaves its finiteness as an arithmetic question.

## Ordinary primes on both sides of the auxiliary field

We apply Wei Zhang's [Theorems 1.1, 1.2 and Remark 18 of §10](https://math.mit.edu/~wz2113/math/online/Kconj.pdf). Here $N^+=389$, $N^-=1$, and the conductor is squarefree. For sufficiently large $p$ the residual representation is surjective by the open image theorem. At $389$ multiplicative reduction becomes split over an unramified extension of degree at most two. In its Tate parametrization the inertia extension on $E[p]$ is nontrivial provided $p$ does not divide the positive, fixed valuation of the Tate parameter. This supplies Zhang's ramification hypothesis at the unique prime exactly dividing $N^+$. Remove also $2,3,389$, primes in the fixed discriminants, and primes affecting the fixed parametrization or the indices of the chosen points. The twist primary groups can be excluded simultaneously at finitely many primes: Gross–Zagier and Kolyvagin give finiteness of the **whole** Shafarevich–Tate group of each analytic rank-one twist.

Zhang's ordinary theorem allows $p$ inert in $F$. It provides an original Kolyvagin class of index of some squarefree conductor which is already nonzero modulo $p$. For the integral Heegner system this gives $\mathcal M_\infty=0$, where $\mathcal M_r$ is the minimum divisibility among nonzero classes with exactly $r$ prime factors, or infinity if they all vanish. Indeed the individual index-zero class gives $\mathcal M_r=0$ at its number of factors, and the finite tail is nonincreasing. The primitive root number hypotheses and modular-parametrization choices in Zhang agree with the $X_0(389)$ Heegner construction up to fixed isogenies, translations by cusp torsion and fixed indices. All these changes have order prime to the retained $p$.

Let $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The plus and minus Selmer coranks over $F$ are $2+s_p$ and $1$. Zhang's Theorem 1.2 gives the minimal number of conductor prime factors supporting a nonzero original class as $\nu=1+s_p$. In particular the one-prime classes detect $s_p=0$. Their restriction, the original Kummer class of $D_q\sum\widetilde\delta P[q]$, is injective. Indeed $F$ and the sufficiently large torsion fields are disjoint, and their residual commutator fixes no nonzero $p$-torsion. The abelian field $F[q]/F$ therefore has no $p$-torsion. In the newly included case $q=p$ cannot have $e_q=v_p d_q>0$ since $d_q\mid q+1$.

The proof of [the alternating formula](2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) now applies at every retained ordinary prime. To check the point where the original splitting range entered, one replaces the split-study-prime corank theorem there by Zhang's Theorem 1.2 above. The ordinary local condition at places over $p$ for the raw classes is the usual propagated Kummer condition away from the auxiliary conductors, as in Zhang's construction in §3. The pairings there with a rational point vanish by local duality. At $q\ne p$ the finite–singular comparison concerns only the unramified quadratic completion at $q$. The two independent deep tests use the torsion image, opposite conjugation signs and the fixed prime of $\operatorname{disc}F$ away from $389p$. These inputs apply unchanged. We obtain $v_pL_{q,F}=(v_pJ_{q,F}-h_{p,F})_+$ with $h_{p,F}=\infty$ exactly when $s_p>0$.

## Exact integral loss

Suppose $s_p=0$. Then $\nu=1=r^-$. For a nonzero one-prime class let $e=e_q$ and $r=v_p L_{q,F}$. Its divisibility in the full cohomology group $H^1(F,E[p^e])$ is exactly $e-r$. To see both directions, the alternating formula writes the class as the Kummer image of a vector in the free group $E(\mathbf Q)/p^e$. A vector of exact order $p^r$ in that free module is a $p^{e-r}$ multiple. No class of order $p^r$ can be a larger multiple in a group killed by $p^e$. Taking the minimum over nonzero one-prime classes thus gives $\mathcal M_1=h_{p,F}$. Attainment of the minimum follows from the two-sided Kummer prescription giving primitive reduction rows at arbitrarily large $e_q$.

Kolyvagin's integral structure theorem, in the explicit version in Zhang's Remark 18, has an equality when $\nu=r^{-\epsilon_\nu}$. In the present case $\epsilon_\nu=+$, so this equality applies. More explicitly, the paired elementary exponents in signs $+$ and $-$ are the successive differences $\mathcal M_{\nu+2i-1}-\mathcal M_{\nu+2i}$ and $\mathcal M_{\nu+2i-2}-\mathcal M_{\nu+2i-1}$, respectively, for $i\ge1$. There is no missing initial exponent on the smaller side since $\nu-r^-=0$. Their sum telescopes, and there is no divisible subgroup of $\Sha(E/F)[p^\infty]$. Therefore
$$
 \frac12v_p\#\Sha(E/F)[p^\infty]
       =\mathcal M_1-\mathcal M_\infty=h_{p,F}.
$$
For odd $p$, restriction and the two conjugation projectors identify this Shafarevich–Tate group with the product of the primary groups of $E$ and $E^F$ over $\mathbf Q$. The second group is zero at all retained primes. This proves (1). Finally the ordinary primes of this fixed non-CM curve have density one: at good $p>3$ supersingularity forces $a_p=0$, and the surjective images at arbitrarily large auxiliary primes give density zero to exact trace zero by Chebotarev.

In particular the finite-set joint prime-divisor densities of [the three-point calculation](2026-12-09-joint-prime-divisor-densities-for-the-three-fixed-points-in-the-heegner-orbit-formula.md) now involve the same $H_p$ for any of these fixed fields, at every sufficiently large ordinary $p$. Equality of the valuations does not prescribe the unit ratio of oriented systems in different fields.
