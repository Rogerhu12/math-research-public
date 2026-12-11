# R1917 — One motivic symbol at composite level and its two finite-field points for the full horizontal modulus

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-motivic-symbol-at-composite-level-and-its-two-finite-field-points-for-the-full-horizontal-modulus.md)。以下保留全部证明正文。

# One motivic symbol at composite level and its two finite-field points for the full horizontal modulus

Let $E:y^2=x^3+225$ and use the two fixed twists $E_i=E\otimes\chi_i$ and their integral, smoothed, weight-two Kato classes $z_{i,p}$ from [the one-place construction](../notes/2026-12-11-two-imaginary-quadratic-rank-zero-columns-and-genuine-one-place-reflection-rays-for-the-entire-horizontal-modulus.md). Choose the smoothing integers $c,d$ simultaneously for the two fixed conductors, with the same congruences as there. Each old modular symbol is fixed once, with nonzero plus period. It can be taken to be a Manin symbol represented by $\xi_i\in{\rm SL}_2(\mathbf Z)$, since these symbols span and the period functional is nonzero. Fixed integral linear combinations work by linearity.

There is a fixed $W$ and there are $\gg_W X/(\log X)^2$ primes $X<q\le 2X$ for which, with $q+1=Wn$, one element of $K_2(Y(L_0 n^2))$ gives two points
$$
                 R_{i,q}\in E_i(\mathbf F_q)[n]\qquad(i=1,2).
$$
For every $p^a\Vert n$ these points give the original two Kato readings at $q$, with their simultaneous Frobenius scale specified below. All cross Euler factors used to recover the original readings are units. One may require $n$ to be squarefree with all factors $>X^{1/10}$. The cohomological construction itself works without squarefreeness at every $n$ on which those factors are units. The curves, old projections, modular symbols, smoothing and old integer $L_0$ are fixed. Both the full-level curve and the two points can vary with $q$.

## Finite level before taking any study component

Take a common finite set $S_0$ containing the primes of both conductors $N_i$, disjoint from the primes of $cd$. Let $L_0$ be divisible by both $N_i$, with prime support $S_0$. Use this same old depletion in the native $z_{i,p}$. All fixed isogeny and lattice indices, as well as all primes of $L_0cd$, are included in $W$. If a previous normalization used a smaller fixed $S_0$, the additional fixed Euler factors at good primes are nonzero rationals and can be included explicitly or inverted after enlarging $W$. In weight two the maps to $E_i$ are the fixed newform quotients in Kato §8.11, with the modular isogenies used in defining the integral columns. They can equivalently be taken on the cuspidal cohomology of the old curve after a fixed Hecke operator removing its boundary.

Put $D=L_0 n^2$. On the full modular curve $Y(D)=Y(D,D)$ over $\mathbf Q$, with all determinant components, take the genuine element
$$
                         {}_{c,d}z_{D,D}\ \in K_2(Y(D))
$$
of Kato §2.2, the symbol of the two smoothed Siegel units at its two marked coordinates. On this same curve let $\zeta_n$ be the canonical determinant root from the Weil pairing on its marked $n$-level basis, using Kato's ordering. Take the mod-$n$ Chern symbol, multiply by the dual trivialization $\zeta_n^{\otimes(-1)}$, and obtain
$$
                        B_n\in H^2(Y(D),\mu_n).
$$
Here the dual trivialization takes the chosen primitive root to $1\in\mathbf Z/n$; it is not the inverse element of the root group regarded as a twist of weight $+1$. For each $i$ apply $\xi_i^*$, trace to $Y_1(N_i)$, take the Hochschild–Serre edge and use the old elliptic quotient. Call the resulting class $Z_{i,n}\in H^1(\mathbf Q,E_i[n])$. More explicitly the trace is along the natural forgetful map after changing the full basis. The geometric affine curve has vanishing $H^2$ for finite coefficients of invertible order, and the edge in this construction is exactly Kato's. Fixed denominators of the elliptic projections are inverted in $\mathbf Z/n$.

Fix $b=p^a\Vert n$ and put $L=D/b$. This choice makes $\operatorname{prime}(L)=S_0\cup\operatorname{prime}(n)$, including $p$, also when $n=b$. At level $D=Lb$ the $b$-basis is $[D/b]$ times the full basis. Compatibility of the Weil pairings gives $\zeta_b=\zeta_n^{n/b}$, so the coefficient projection of the inverse determinant trivialization is exactly the one in Kato's $b$-th finite coordinate. For instance restriction of its dual map to $\mu_b\subset\mu_n$ takes $\zeta_b$ to $n/b$ in $\mathbf Z/n$, identified with $1$ in $\mathbf Z/b$ via multiplication by $n/b$. The determinant-one change of basis preserves the root, and the two traces through $Y(L)$ compose to the trace from $Y(D)$.

In [Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, §§8.4, 8.7–8.12](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf), formula (8.4.3) at $(k,r,r')=(2,1,1)$ has no powers of the universal elliptic basis left. Its only multiplier is this dual root. Proposition 8.7(1) and the determinant-one case of §8.9 give the $b$-coordinate at arbitrary permissible $L$. Proposition 8.12 applied at $m'=m=1$ then gives exactly
$$
       Z_{i,n}\bmod b=e_{i,p}(n)(z_{i,p}\bmod b),\qquad
       e_{i,p}(n)=\prod_{\substack{\ell\mid n\\\ell\ne p}}
             \frac{\# E_i(\mathbf F_\ell)}{\ell}\pmod b.                    \tag{1}
$$
Indeed the new good-prime polynomial evaluated at the trivial Galois character is $1-a_\ell(E_i)/\ell+1/\ell$. There is no new factor at $p$, which already belongs to the set used for the original $p$-adic class. These are equalities of the actual integral classes. The CRT over the $b$'s gives $e_i(n)\in\mathbf Z/n$. When it is invertible, $\widetilde Z_{i,n}=e_i(n)^{-1}Z_{i,n}$ has all the original components. The partial product at each $p$ is necessary: dividing by the full product of the $\ell\mid n$ is undefined in $\mathbf Z/n$.

## Horizontal primes retaining every cross Euler factor

Take $W$ as in the one-place construction, also divisible by all fixed exceptional primes in the choices above and below. Impose $q\equiv W-1\bmod W^2$, so $n\equiv1\bmod W$, and $q$ is inert in $K$ and both twisting fields. On this progression the dimension-one lower linear sieve gives $\gg_W X/(\log X)^2$ primes with every factor of $n$ exceeding $Y=X^{1/10}$. For clarity the local sieving density at $\ell\nmid W$ is $1/(\ell-1)$ on the primes of the original progression. The level $X^{1/2}/(\log X)^B$ follows from Bombieri–Vinogradov applied to the coprime residue class $q=-1\bmod d$ with the fixed progression imposed by CRT. The lower sieve parameter tends to $5>2$, the dimension-one positivity threshold. This is also the one-form rough prime supply used in [the simultaneous-tuple argument](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md). Squares of primes $>Y$ in $n$ cost $O_W(X/Y+\sqrt X)$ by counting multiples, if one wants the squarefree assertion.

The potentially anomalous primes for the three curves satisfy $4p=1+3v^2$ for an integer $v$, outside the fixed small set. Their counting function is $O(\sqrt X)$ and their reciprocal tail beyond $Y$ is $O(Y^{-1/2})$. Hence removing all $q$ whose $n$ contains such a divisor costs $O_W(XY^{-1/2}+\sqrt X)$.

A failure of one of (1)'s unit conditions gives distinct primes $p,\ell>Y$ with $p\ell\mid n$ and $p\mid\#E_i(\mathbf F_\ell)$. In particular $\ell\ll_W X/Y$. For fixed $\ell$ there are $O(1)$ possibilities for $p>Y$ by Hasse's bound and the fixed choice of the exponent $1/10$. Counting *integers* $q\le 2X$ in the progression $q=-1\bmod p\ell$, and summing over $\ell$, costs
$$
                 O_W\big((X/Y)\log\log X+X/Y\big).
$$
Each error is $o(X/(\log X)^2)$. This proves the simultaneous unit claim without assuming independence of varying division fields. It does not impose a lower bound on the order of either finite-field Kato point.

## The finite-field point and its Frobenius sign

At each such $q$, the modular curves and correspondences have good reduction and the smoothed units extend as units on the open modular curve. This follows also from the integral Siegel units of Kato §1 and their construction on the universal elliptic scheme away from the smoothing and level primes. Apply the same Kummer cup, root, trace, edge, old quotient and $e_i(n)^{-1}$ over $\mathbf F_q$. Compatibility with the unramified restriction of the characteristic-zero construction follows by functoriality of the Kummer sequence, trace and the smooth proper base change for the elliptic quotient. For the open modular cohomology this comparison follows by the localization sequence for the proper good compactification and its finite étale cusp divisor. The finite field has cohomological dimension one, and the open geometric modular curve has no $H^2$. Lang's theorem and Kummer therefore identify the output unambiguously with
$$
                   P_{i,q}\in E_i(\mathbf F_q)/n.
$$

There is also a description on the fixed old compact curve, if one wishes to evaluate in divisor classes. Fix a prime $h\equiv1\bmod\operatorname{lcm}(N_1,N_2)$ away from all old data. On the geometric cusp divisor the two degeneracy correspondences in $T_h$ induce the usual two permutations, with weights $1$ and $h$; both fix every cusp at this congruence. Equivalently, in the Tate-curve description the split cyclic subgroup and the $h$ other subgroups leave the prime-to-$h$ cusp label fixed. Thus $T_h-(h+1)$ kills the boundary, with the same assertion for its transpose. This holds on the Galois module of geometric cusp labels and hence on its $H^1$ over $\mathbf F_q$. Its eigenvalue $a_h(E_i)-h-1$ on either elliptic quotient is a nonzero fixed integer by Hasse. Include its prime factors in $W$. Apply this operator *after* tracing to the old open level. The localization sequence gives a lift to $H^2(X_1(N_i)_{\mathbf F_q},\mu_n)$, which equals $\operatorname{Pic}(X_1(N_i)_{\mathbf F_q})/n$ since a smooth proper geometrically connected curve over a finite field has zero Brauer group. Use a rational cusp to remove degree, then project to the elliptic quotient and divide by the fixed eigenvalue. Changing the lift adds a sum of cusp divisors. Differences of the characteristic-zero cusps are torsion by Manin–Drinfeld, with a fixed exponent; specialization preserves this annihilator. Enlarge $W$ by that exponent, so their images are zero modulo $n$. All these operations recover the same $P_{i,q}$, with the same normalization (1). This argument on the proper curve does not set the Brauer group of the *open* curve equal to zero.

Use arithmetic Frobenius $\phi_q$ and Kummer cocycle $\phi Q-Q$ when $[n]Q=P$. On each $E_i$, inertness of $q$ in $K$ gives trace zero and $\phi_q^2=[-q]$. Since $\#E_i(\mathbf F_q)=q+1=Wn$ and $(n,W)=1$, the map
$$
        R_{i,q}=[-W]P_{i,q}\in E_i(\mathbf F_q)[n]                       \tag{2}
$$
is defined on the quotient and is an isomorphism from that quotient onto the indicated group. Indeed $[-W]$ is invertible on the $n$-primary part and kills its complement. At every $b=p^a\Vert n$, Frobenius has two distinct roots $+1,-1$ modulo $b$ with rank-one eigensummands. Thus the target of (2) is cyclic of order $n$. For an actual representative of $P_{i,q}$ and an $n$-division $Q$,
$$
       (1+\phi_q)(\phi_q Q-Q)=\phi_q^2Q-Q
                        =-(q+1)Q=[-W]P_{i,q}.                            \tag{3}
$$
In particular the plus projection of the Kummer value on $E_i[n]$ is exactly $R_{i,q}/2$. The reads $s_i$ of the one-place construction are these unramified projections after its choices of tame generators and a common line basis. Twist each point into $E(\mathbf F_{q^2})$ using the fixed quadratic identification. As both characters are negative on $\phi_q$, both images lie in the *same* minus line over the original curve. Formula (3) fixes the common Frobenius factor without any conjectural period or independent choice of lifts for the different study primes. The crossed classes with the undepleted raw symbols acquire the product $e_1(n)e_2(n)$ relative to the native crossed class, which is a unit on the horizontal set just proved.

The theorem produces the two actual local readings by finite-field operations on one symbol. The globally locally-zero crossed cup still involves its secondary pairing with the strict Selmer dual, as in [the distribution formula](../notes/2026-12-11-the-unconditioned-distribution-of-the-two-quadratic-kato-cups-on-the-original-strict-selmer-dual.md). Formula (3) by itself does not determine that secondary pairing or prove finiteness of the usual primary group for infinitely many study primes.
